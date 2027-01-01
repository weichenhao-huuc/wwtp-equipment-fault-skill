#!/usr/bin/env python3
"""零模型检索：把一句现场描述匹配到 references/faults/*.yaml。

不调用任何大模型、不需要密钥。流程：
1. 先看有没有提到型号/品牌（Sulzer、J7、DESMI、WQX…）：
   - 命中已收录系列 → 只在该系列条目里打分；
   - 命中已建目录但未收录条目的系列/子类 → 直接返回空（不跨品牌凑答案）；
   - 命中多个系列且无法按设备类型/大类收窄 → 返回歧义清单，让上层追问；
2. 没提型号 → 全部条目打分；打分后用设备定位结果做跨设备防错配（命中条目的
   设备类型必须与定位到的具体设备一致），最高分并列且分属不同系列时视为歧义；
3. 分数不够（< MIN_SCORE）返回空，由上层回 need_more_info / 未收录。

用法：
    python scripts/lookup.py "Sulzer J7 的泵一启动就跳，热保护动作"
    python scripts/lookup.py "池子里的泵不转了，嗡嗡响"
"""
from __future__ import annotations

import re
import sys
from functools import lru_cache
from pathlib import Path

import yaml

from catalog import (entry_index, generic_type_terms, iter_lines, iter_types, line_tokens,
                     load_catalog, match_token, narrow_line_hits_by_device, pick_dominant_line_hits)
from resolve import identify_all

ROOT = Path(__file__).resolve().parent.parent
FAULTS = ROOT / "references" / "faults"
MIN_SCORE = 2

_PUNCT = r"[\s，。、；：！？,.;:!?（）()\[\]\"'“”‘’\-—/]"


def norm(text: str) -> str:
    return re.sub(_PUNCT, "", str(text)).lower()


@lru_cache(maxsize=1)
def load_faults() -> list[dict]:
    """加载全部条目；同一进程内缓存，eval 批量检索时不再逐题重读 YAML。"""
    items = []
    for p in sorted(FAULTS.glob("*.yaml")):
        items.append(yaml.safe_load(p.read_text(encoding="utf-8")))
    return items


def _tokens(*lists) -> list[str]:
    out = []
    for lst in lists:
        for item in lst or []:
            for part in str(item).split("/"):
                part = part.strip()
                if len(norm(part)) >= 2:
                    out.append(part)
    return out


def scope(text: str) -> dict:
    """返回 {kind: active|planned|planned_type|ambiguous|none, ...}。"""
    cat = load_catalog()
    nt = norm(text)
    generic = generic_type_terms(cat)
    hits = []
    for c, t, line in iter_lines(cat):
        toks = line_tokens(line, generic)
        matched = [norm(tok) for tok in toks if match_token(tok, text)]
        if matched:
            hits.append((max(matched, key=len), c, t, line, matched))
    if hits:
        hits = narrow_line_hits_by_device(cat, hits, text)
        hits = pick_dominant_line_hits(hits)
        active = [x for x in hits if x[3].get("status") == "active" and x[3].get("entries")]
        if active:
            ids = {x[3]["id"] for x in active}
            if len(ids) == 1:
                c, t, line = active[0][1], active[0][2], active[0][3]
                return {"kind": "active", "line": line, "allowed": set(line.get("entries") or [])}
            return {"kind": "ambiguous", "lines": [x[3] for x in active]}
        c, t, line = hits[0][1], hits[0][2], hits[0][3]
        return {"kind": "planned", "category": c, "type": t, "line": line}

    for c, t in iter_types(cat):
        if t.get("status") != "planned":
            continue
        toks = [x for x in (t.get("aka") or []) + [t.get("name", "")] if len(norm(x)) >= 2]
        if any(norm(kw) in nt for kw in toks):
            return {"kind": "planned_type", "category": c, "type": t}
    return {"kind": "none"}


def score_item(text: str, item: dict) -> tuple[int, list[str]]:
    t = norm(text)
    s, hits = 0, []
    for kw in item.get("phenomenon", []) or []:
        k = norm(kw)
        if k and k in t:
            s += len(k)
            hits.append(kw)
    return s, hits


def lookup(text: str, topk: int = 3) -> list[dict]:
    sc = scope(text)
    if sc["kind"] in ("planned", "planned_type", "ambiguous"):
        return []
    allowed = sc.get("allowed")
    idx = entry_index(load_catalog())
    results = []
    for item in load_faults():
        eid = str(item.get("id"))
        if allowed is not None and eid not in allowed:
            continue
        s, hits = score_item(text, item)
        if s > 0:
            results.append({"score": s, "hits": hits, "item": item})
    results.sort(key=lambda r: (-r["score"], r["item"]["id"]))
    # 最高分并列且分属不同系列 → 歧义，不硬选（先判并列，再做跨设备防错配）
    if len(results) > 1 and results[0]["score"] == results[1]["score"]:
        l0 = idx.get(results[0]["item"]["id"], {}).get("line", {}).get("id")
        l1 = idx.get(results[1]["item"]["id"], {}).get("line", {}).get("id")
        if l0 != l1:
            return []
    # 没提型号时，条目按原逻辑打分后用设备定位结果做跨设备防错配：
    # 命中条目的设备类型/系列必须和现场定位到的具体设备一致，否则不能用它下结论。
    # （只用具体 type/line，不用泛大类；避免“微型泵/蠕动泵”这类描述词误伤分析仪。）
    if sc["kind"] == "none":
        want_types, want_lines = set(), set()
        for r in identify_all(text):
            if r["kind"] == "line":
                want_lines.add(str(r["line"]["id"]))
            elif r["kind"] == "lines":
                want_lines.update(str(l["id"]) for l in r["lines"])
            elif r["kind"] == "type":
                want_types.add(str(r["type"]["id"]))
        if want_types or want_lines:
            results = [
                r for r in results
                if str(idx.get(r["item"]["id"], {}).get("type", {}).get("id")) in want_types
                or str(idx.get(r["item"]["id"], {}).get("line", {}).get("id")) in want_lines
            ]
    return results[:topk]


def main() -> int:
    text = " ".join(sys.argv[1:]).strip()
    if not text:
        text = sys.stdin.read().strip()
    if not text:
        print('用法: python scripts/lookup.py "现象描述"')
        return 2

    sc = scope(text)
    if sc["kind"] == "planned":
        line = sc["line"]
        print(f"out_of_scope：{sc['category']['name']} > {sc['type']['name']} > {line['brand']} {line.get('series', '')} 已建目录但条目未收录，不要套用其他品牌条目。")
        if line.get("note"):
            print(f"备注：{line['note']}")
        return 0
    if sc["kind"] == "planned_type":
        t = sc["type"]
        print(f"out_of_scope：{sc['category']['name']} > {t['name']} 目录已建但条目未收录。")
        if t.get("note"):
            print(f"备注：{t['note']}")
        return 0
    if sc["kind"] == "ambiguous":
        print("need_more_info：描述里同时命中多个系列，先确认型号/品牌；不要直接选条目。")
        print("候选：" + "；".join(f"{l['brand']} {l.get('series', '')}（{l['id']}）" for l in sc["lines"]))
        return 0

    results = lookup(text)
    if not results or results[0]["score"] < MIN_SCORE:
        print("need_more_info / out_of_scope：知识库未命中，不要下结论。")
        print("请补充：设备类型与型号（如 Sulzer J7）、具体现象（不转/启动即停/出水少/噪音振动）、出现时间与现场情况。")
        if results:
            print(f"（最接近的候选：{results[0]['item']['id']}，仅 {results[0]['score']} 分，低于阈值）")
        return 0

    top = results[0]
    item = top["item"]
    matched = [r for r in results if r["score"] >= MIN_SCORE]
    if len(matched) > 1:
        print(f"一次提到多个现象：命中 {len(matched)} 条条目，不合并、一次只查一条：")
        for r in matched:
            print(f"  - {r['item']['id']} — {r['item']['title']}（score={r['score']}）")
        print("先让用户选一个先查（影响进水/溢流 > 设备损坏风险 > 噪音），以下只展示分数最高的一条的起步问句。\n")
    at = item.get("applies_to", {})
    print(f"命中：{item['id']} — {item['title']}")
    print(f"设备：{item['equipment']}｜适用：{at.get('brand')} {at.get('series')}｜型号：{', '.join(at.get('models', []))}")
    if sc["kind"] == "none":
        print("注意：用户没给型号，当前库里只有这一个系列有该现象条目；回答前先和用户核对铭牌品牌/型号，不是该系列不能套用。")
    print(f"匹配关键词：{', '.join(top['hits'])}（score={top['score']}）")
    if len(results) > 1:
        print("其他候选：" + "；".join(f"{r['item']['id']}({r['score']})" for r in results[1:]))
    first = item["triage"][0]
    print("\n下一步：按 triage 一次只问一个问题，先问：")
    print(f"  [{first['id']}] {first['ask']}")
    for o in first["options"]:
        print(f"    {o['key']}. {o['text']}")
    print("\n（拿到回答后用 python scripts/triage.py <id> --answers \"q1=x\" 沿树走）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
