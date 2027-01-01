#!/usr/bin/env python3
"""现场设备定位：用户不知道设备是什么、甚至不确定大类时，先定位到目录节点。

顺序：
1. 型号/品牌词命中（Sulzer、J7、DESMI、WQX…）→ 直接到系列/子类
2. 子类别称/特征词命中（潜污泵、格栅机、罗茨风机…）→ 到设备子类
3. 只命中大类泛称（“泵”“风机”）→ 停在大类，列出子类和现场确认特征让人继续选
4. 都没命中 → 不猜，列出大类 + 问位置/外观

用法：
    python scripts/resolve.py "池子里的泵不转了，有嗡嗡声"
    python scripts/resolve.py "进水渠上的齿耙卡住了"
    python scripts/resolve.py "Sulzer J7 启动就跳"
"""
from __future__ import annotations

import re
import sys

from catalog import (generic_type_terms, iter_lines, iter_types, line_tokens, load_catalog,
                     match_token, narrow_line_hits_by_device, pick_dominant_line_hits)

_PUNCT = r"[\s，。、；：！？,.;:!?（）()\[\]\"'“”‘’\-—/]"


def norm(text: str) -> str:
    return re.sub(_PUNCT, "", str(text)).lower()


def _tokens(*lists, min_len: int = 2) -> list[str]:
    out = []
    for lst in lists:
        for item in lst or []:
            for part in str(item).split("/"):
                part = part.strip()
                if len(norm(part)) >= min_len:
                    out.append(part)
    return out


def identify(text: str) -> dict:
    """返回 {kind: line|lines|type|category|unknown, ...}，不打印。"""
    cat = load_catalog()
    nt = norm(text)
    generic = generic_type_terms(cat)

    # 1) 系列/型号命中
    line_hits = []
    for c, t, line in iter_lines(cat):
        toks = line_tokens(line, generic)
        matched = [norm(tok) for tok in toks if match_token(tok, text)]
        if matched:
            line_hits.append((max(matched, key=len), c, t, line, matched))
    if line_hits:
        line_hits = narrow_line_hits_by_device(cat, line_hits, text)
        line_hits = pick_dominant_line_hits(line_hits)
        ids = {x[3]["id"] for x in line_hits}
        if len(ids) == 1:
            c, t, line = line_hits[0][1], line_hits[0][2], line_hits[0][3]
            return {"kind": "line", "category": c, "type": t, "line": line, "status": line.get("status")}
        return {"kind": "lines", "lines": [x[3] for x in line_hits]}

    # 1.5) 长轴液下泵：显式叫法或“电机在地上、很长一根轴伸到池底/泵房顶”的描述
    long_shaft_desc = (
        "长轴" in nt or "液下" in nt
        or ("很长" in nt and any(k in nt for k in ("泵房顶", "房顶", "伸到", "伸入", "通到", "从地下", "从池底")))
    )
    if long_shaft_desc and "泵" in nt:
        for c, t in iter_types(cat):
            if t.get("id") == "long-shaft-pump":
                lines = [l for c2, t2, l in iter_lines(cat) if t2 is t]
                return {"kind": "type", "category": c, "type": t,
                        "hits": ["长轴液下泵（名称或现场描述）"], "status": t.get("status"), "lines": lines}

    # 2) 子类打分
    tscores = []
    for c, t in iter_types(cat):
        toks = _tokens(t.get("aka"), [t.get("name", "")])
        hits = [kw for kw in toks if norm(kw) and norm(kw) in nt]
        score = sum(len(norm(kw)) for kw in hits)
        if score:
            tscores.append((score, c, t, hits))
    if tscores:
        tscores.sort(key=lambda x: -x[0])
        top = tscores[0][0]
        tops = [x for x in tscores if x[0] == top]
        if len(tops) == 1 and top >= 2:
            _, c, t, hits = tops[0]
            lines = [l for c2, t2, l in iter_lines(cat) if t2 is t]
            return {"kind": "type", "category": c, "type": t, "hits": hits,
                    "status": t.get("status"), "lines": lines}
        # 并列或分太低 → 看是不是同一大类
        cats = {x[1]["id"] for x in tops}
        if len(cats) == 1:
            c = tops[0][1]
            return {"kind": "category", "category": c,
                    "candidates": [x[2] for x in tscores if x[1] is c][:4],
                    "hits": [h for x in tops for h in x[3]]}

    # 3) 大类泛称
    cscores = []
    for c in cat.get("categories", []):
        toks = _tokens(c.get("aka"), min_len=1)
        hits = [kw for kw in toks if norm(kw) in nt]
        score = sum(len(norm(kw)) for kw in hits)
        if score:
            cscores.append((score, c, hits))
    if cscores:
        cscores.sort(key=lambda x: -x[0])
        if len(cscores) == 1 or cscores[0][0] > cscores[1][0]:
            _, c, hits = cscores[0]
            return {"kind": "category", "category": c, "candidates": [], "hits": hits}

    return {"kind": "unknown"}


_SPLIT = re.compile(r"[，。；;！!？?\n]|还有|另外|然后|同时")


def identify_all(text: str) -> list[dict]:
    """一句话里提到多个设备/线索时，拆成小句分别定位，返回去重后的结果列表。

    不自动合并，也不替用户挑一个：结果 >1 条时由上层列出来让用户选先查哪个。
    """
    clauses = [c.strip() for c in _SPLIT.split(str(text)) if c and c.strip()]
    out: list[dict] = []
    seen: set[str] = set()
    for clause in clauses:
        r = identify(clause)
        if r["kind"] == "unknown":
            continue
        if r["kind"] == "line":
            key = "line:" + r["line"]["id"]
        elif r["kind"] == "lines":
            key = "lines:" + ",".join(sorted(l["id"] for l in r["lines"]))
        elif r["kind"] == "type":
            key = "type:" + r["type"]["id"]
        else:
            key = "category:" + r["category"]["id"]
        if key not in seen:
            seen.add(key)
            out.append(r)
    if not out:
        r = identify(text)
        if r["kind"] != "unknown":
            out.append(r)
    return out


def describe(res: dict) -> str:
    """把 identify 结果转成给现场/Agent 看的中文说明。"""
    kind = res["kind"]
    if kind == "line":
        c, t, line = res["category"], res["type"], res["line"]
        s = [f"定位：{c['name']} > {t['name']} > {line['brand']} {line.get('series', '')}（{line['id']}）"]
        if res.get("status") == "active":
            s.append(f"状态：已收录 {len(line.get('entries') or [])} 条故障条目")
            s.append(f"型号：{', '.join(line.get('models') or [])}")
            s.append(f"下一步：用 lookup.py 检索现象；追问时先和现场核对铭牌型号是否在以上列表")
        else:
            s.append("状态：目录已建、故障条目还没收录（手册摘录/案例在整理中），不要套用其他品牌条目")
        return "\n".join(s)

    if kind == "lines":
        s = ["命中了不止一个系列，请确认是哪一个："]
        for l in res["lines"]:
            s.append(f"  - {l['brand']} {l.get('series', '')}（{l['id']}，{l.get('status')}）")
        return "\n".join(s)

    if kind == "type":
        c, t = res["category"], res["type"]
        s = [f"定位：{c['name']} > {t['name']}（{t['id']}）"]
        if t.get("status") == "active" and any(l.get("status") == "active" for l in res["lines"]):
            act = [l for l in res["lines"] if l.get("status") == "active"]
            s.append("状态：已收录")
            for l in act:
                s.append(f"  - {l['brand']} {l.get('series', '')}（{l['id']}）：{', '.join(l.get('models') or [])}")
            s.append("下一步：看泵/机铭牌确认品牌系列和型号，再进 lookup；铭牌看不清时看现场特征确认子类")
        else:
            s.append("状态：目录已建、故障条目还没收录（不要把别的品牌/设备的条目套过来）")
            if t.get("note"):
                s.append(f"备注：{t['note']}")
        s.append("现场确认特征：")
        for x in t.get("traits") or []:
            s.append(f"  - {x}")
        s.append("常见位置：" + "、".join(t.get("typical_locations") or []))
        return "\n".join(s)

    if kind == "category":
        c = res["category"]
        s = [f"只定位到大类：{c['name']}（{c['id']}），具体设备没定下来。"]
        s.append("向现场确认两件事：装在哪、长什么样：")
        s.append("  常见位置：" + "、".join(c.get("typical_locations") or []))
        for x in c.get("traits") or []:
            s.append(f"  - {x}")
        for t in res.get("candidates") or []:
            s.append(f"  · {t['name']}：{'；'.join((t.get('traits') or [])[:2])}")
        if not res.get("candidates"):
            for c2, t in iter_types(load_catalog()):
                if c2["id"] == c["id"]:
                    s.append(f"  · {t['name']}（{t['id']}，{t.get('status')}）")
        s.append("拿到位置/外观后再跑一次 resolve.py，或直接让用户选。")
        return "\n".join(s)

    cat = load_catalog()
    s = ["没认出设备，不要猜。先问现场：这台设备在厂里哪个位置？长什么样、干什么用？"]
    for c in cat.get("categories", []):
        s.append(f"  - {c['name']}：{'、'.join(c.get('typical_locations') or [])}")
    return "\n".join(s)


def main() -> int:
    text = " ".join(sys.argv[1:]).strip()
    if not text:
        print(__doc__)
        return 2
    results = identify_all(text)
    if not results:
        print(describe({"kind": "unknown"}))
        return 0
    if len(results) == 1:
        print(describe(results[0]))
        return 0
    print(f"一次说了 {len(results)} 个设备/线索，分别定位如下（不合并，一次只查一个）：")
    for i, r in enumerate(results, 1):
        print(f"\n[{i}]")
        print(describe(r))
    print("\n先让用户选一个先查（优先会影响进水/溢流或有人身安全风险的），再拿选中的那个去 lookup / triage。")
    return 0


if __name__ == "__main__":
    sys.exit(main())