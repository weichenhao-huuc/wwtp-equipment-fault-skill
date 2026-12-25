#!/usr/bin/env python3
"""跑种子评测：子任务两件。

1) tests/cases.jsonl — 检索分类：一句现场描述 → 期望的条目 id（或 null = 不该命中）
   字段：id / kind（diagnose | vague | out_of_scope）/ text / expect
2) tests/triage_paths.jsonl — 追问树：给定回答路径 → 期望落点
   expect 写法：conclude:c1、conclude:c1,c2、see:<fault_id>、other、need_answer

用法：
  python scripts/eval.py                  # 全量评测（提交前 / CI）
  python scripts/eval.py --series <id>    # 只跑该系列相关用例（施工中增量自检）
  python scripts/eval.py --category <id>  # 只跑该大类相关用例

退出码 0 = 全部通过。说明：这是小样本种子集，用于防止改坏，不作为简历指标。
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from catalog import find_line, iter_types, load_catalog  # noqa: E402
from lookup import MIN_SCORE, lookup  # noqa: E402
from resolve import identify_all  # noqa: E402
from triage import load_faults, walk  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CASES = ROOT / "tests" / "cases.jsonl"
PATHS = ROOT / "tests" / "triage_paths.jsonl"
IDENTIFY = ROOT / "tests" / "identify.jsonl"


def identify_outcome(res: dict) -> str:
    kind = res["kind"]
    if kind == "line":
        return f"line:{res['line']['id']}"
    if kind == "lines":
        return "lines:" + ",".join(sorted(l["id"] for l in res["lines"]))
    if kind == "type":
        return f"type:{res['type']['id']}"
    if kind == "category":
        return f"category:{res['category']['id']}"
    return "unknown"


def identify_outcome_all(text: str) -> str:
    res = identify_all(text)
    if not res:
        return "unknown"
    outs = [identify_outcome(r) for r in res]
    if len(outs) == 1:
        return outs[0]
    return "multi:" + ",".join(sorted(outs))


def predict(text: str):
    res = lookup(text, topk=1)
    if not res or res[0]["score"] < MIN_SCORE:
        return None
    return res[0]["item"]["id"]


def outcome_of(res: dict) -> str:
    st = res["status"]
    if st == "concluded":
        return "conclude:" + ",".join(res["causes"])
    if st == "see":
        return "see:" + res["see"]
    return st


def _line_tokens(line: dict) -> set[str]:
    raw = [line.get("id"), line.get("series")]
    raw.extend(line.get("aliases") or [])
    raw.extend(line.get("models") or [])
    out: set[str] = set()
    for r in raw:
        if not r:
            continue
        s = str(r).strip().lower()
        if len(s) >= 2:
            out.add(s)
        for part in str(r).replace("/", " ").split():
            p = part.strip().lower()
            if len(p) >= 2:
                out.add(p)
    return out


def build_scope(args):
    """按 --series / --category 建筛选范围；无筛选返回 None（全量）。"""
    if not args.series and not args.category:
        return None
    cat = load_catalog()
    entries: set[str] = set()
    line_ids: set[str] = set()
    type_ids: set[str] = set()
    category_ids: set[str] = set()
    tokens: set[str] = set()
    lines: list[dict] = []

    if args.series:
        hit = find_line(cat, args.series)
        if not hit:
            raise ValueError(f"catalog 找不到系列 {args.series}")
        c, t, line = hit
        lines = [line]
        category_ids.add(str(c["id"]))
        type_ids.add(str(t["id"]))
        line_ids.add(str(line["id"]))
        entries.update(str(x) for x in (line.get("entries") or []))
        tokens |= _line_tokens(line)
        label = f"series={args.series}"
    else:
        cats = [c for c in (cat.get("categories") or []) if c.get("id") == args.category]
        if not cats:
            raise ValueError(f"catalog 找不到大类 {args.category}")
        category_ids.add(str(args.category))
        for t in cats[0].get("types") or []:
            type_ids.add(str(t["id"]))
            for line in t.get("lines") or []:
                lines.append(line)
                line_ids.add(str(line["id"]))
                entries.update(str(x) for x in (line.get("entries") or []))
                tokens |= _line_tokens(line)
        if not entries:
            raise ValueError(f"大类 {args.category} 下没有已收录条目")
        label = f"category={args.category}"

    return {
        "label": label,
        "entries": entries,
        "line_ids": line_ids,
        "type_ids": type_ids,
        "category_ids": category_ids,
        "tokens": tokens,
    }


def _mentions_token(text: str, scope: dict) -> bool:
    t = str(text or "").lower()
    return any(tok in t for tok in scope["tokens"])


def main() -> int:
    parser = argparse.ArgumentParser(description="跑种子评测（可增量筛选）")
    parser.add_argument("--series", help="只跑指定 line id 相关测试（施工中增量自检用）")
    parser.add_argument("--category", help="只跑指定大类 id 相关测试（施工中增量自检用）")
    args = parser.parse_args()

    try:
        scope = build_scope(args)
    except ValueError as e:
        print(f"[FAIL] {e}")
        return 2

    bad = 0
    total = 0
    if scope:
        print(f"筛选：{scope['label']}（条目 {len(scope['entries'])} 个）")

    # 1) 检索分类
    rows = [json.loads(l) for l in CASES.read_text(encoding="utf-8").splitlines() if l.strip()]
    if scope:
        rows = [r for r in rows if str(r.get("expect") or "") in scope["entries"] or _mentions_token(r.get("text"), scope)]
    by_kind = defaultdict(lambda: [0, 0])
    misses = []
    for r in rows:
        pred = predict(r["text"])
        hit = pred == r.get("expect")
        by_kind[r.get("kind", "diagnose")][0] += 1 if hit else 0
        by_kind[r.get("kind", "diagnose")][1] += 1
        total += 1
        if not hit:
            bad += 1
            misses.append((r["id"], r.get("expect"), pred))
    print("== 检索分类（lookup） ==")
    for k, (a, b) in by_kind.items():
        print(f"  {k:<12} {a}/{b}")
    print(f"  合计 {total - len(misses)}/{total}")
    for cid, exp, pred in misses:
        print(f"  未命中 {cid}: 期望 {exp}，实际 {pred}")

    # 2) 设备定位
    if IDENTIFY.exists():
        irows = [json.loads(l) for l in IDENTIFY.read_text(encoding="utf-8").splitlines() if l.strip()]
        if scope:
            def _ident_match(r):
                exp = str(r.get("expect") or "")
                if exp in {f"line:{x}" for x in scope["line_ids"]}:
                    return True
                if exp in {f"type:{x}" for x in scope["type_ids"]}:
                    return True
                if exp in {f"category:{x}" for x in scope["category_ids"]}:
                    return True
                if exp.startswith("lines:"):
                    got = set(exp.split(":", 1)[1].split(","))
                    if got & scope["line_ids"]:
                        return True
                if exp.startswith("multi:"):
                    parts = set(exp.split(":", 1)[1].split(","))
                    if any(p in {f"line:{x}" for x in scope["line_ids"]} for p in parts):
                        return True
                return _mentions_token(r.get("text"), scope)
            irows = [r for r in irows if _ident_match(r)]
        iok, imiss = 0, []
        for r in irows:
            got = identify_outcome_all(r["text"])
            exp = r["expect"]
            if exp.startswith("lines:"):
                exp = "lines:" + ",".join(sorted(exp.split(":", 1)[1].split(",")))
            if exp.startswith("multi:"):
                parts = exp.split(":", 1)[1].split(",")
                exp = "multi:" + ",".join(sorted(parts))
            if got == exp:
                iok += 1
            else:
                imiss.append((r["id"], exp, got))
        print("\n== 设备定位（resolve） ==")
        print(f"  合计 {iok}/{len(irows)}")
        for iid, exp, got in imiss:
            print(f"  未命中 {iid}: 期望 {exp}，实际 {got}")
        total += len(irows)
        bad += len(imiss)

    # 3) 追问树
    if PATHS.exists():
        faults = load_faults()
        prows = [json.loads(l) for l in PATHS.read_text(encoding="utf-8").splitlines() if l.strip()]
        if scope:
            prows = [r for r in prows if str(r.get("fault") or "") in scope["entries"]]
        pok, pmiss = 0, []
        for r in prows:
            res = walk(r["fault"], r.get("answers") or {}, faults)
            got = outcome_of(res)
            if got == r["expect"]:
                pok += 1
            else:
                pmiss.append((r["id"], r["expect"], got))
        print("\n== 追问树路径（triage） ==")
        print(f"  合计 {pok}/{len(prows)}")
        for pid, exp, got in pmiss:
            print(f"  未命中 {pid}: 期望 {exp}，实际 {got}")
        total += len(prows)
        bad += len(pmiss)

    print(f"\n总计 {total} 项，通过 {total - bad} 项")
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())