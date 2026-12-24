#!/usr/bin/env python3
"""在 tests/cases.jsonl 上跑检索评测。

字段：id / kind（diagnose | vague | out_of_scope）/ text / expect（fault id 或 null）
输出：总体命中率 + 分类明细；退出码 0 表示没有漏判。

说明：这是种子集（10 题），不是正式评测；达到 30 题以上再作为简历数字。
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lookup import MIN_SCORE, lookup  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CASES = ROOT / "tests" / "cases.jsonl"


def predict(text: str):
    res = lookup(text, topk=1)
    if not res or res[0]["score"] < MIN_SCORE:
        return None
    return res[0]["item"]["id"]


def main() -> int:
    rows = [json.loads(l) for l in CASES.read_text(encoding="utf-8").splitlines() if l.strip()]
    ok, bad = 0, []
    by_kind = defaultdict(lambda: [0, 0])
    for r in rows:
        pred = predict(r["text"])
        hit = pred == r.get("expect")
        by_kind[r.get("kind", "diagnose")][0] += 1 if hit else 0
        by_kind[r.get("kind", "diagnose")][1] += 1
        if hit:
            ok += 1
        else:
            bad.append((r["id"], r.get("expect"), pred))

    for k, (a, b) in by_kind.items():
        print(f"  {k:<12} {a}/{b}")
    print(f"\n总体 top1 命中：{ok}/{len(rows)} = {ok / len(rows):.0%}")
    if bad:
        print("未命中：")
        for cid, exp, pred in bad:
            print(f"  - {cid}: 期望 {exp}，实际 {pred}")
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())