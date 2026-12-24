#!/usr/bin/env python3
"""跑种子评测：子任务两件。

1) tests/cases.jsonl — 检索分类：一句现场描述 → 期望的条目 id（或 null = 不该命中）
   字段：id / kind（diagnose | vague | out_of_scope）/ text / expect
2) tests/triage_paths.jsonl — 追问树：给定回答路径 → 期望落点
   expect 写法：conclude:c1、conclude:c1,c2、see:<fault_id>、other、need_answer

退出码 0 = 全部通过。说明：这是小样本种子集，用于防止改坏，不作为简历指标。
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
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


def main() -> int:
    bad = 0
    total = 0

    # 1) 检索分类
    rows = [json.loads(l) for l in CASES.read_text(encoding="utf-8").splitlines() if l.strip()]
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