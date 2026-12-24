#!/usr/bin/env python3
"""零模型检索：把一句现场描述匹配到 references/faults/*.yaml。

不调用任何大模型、不需要密钥。只做两件事：
1. 用 phenomenon 关键词做子串打分，给出候选条目；
2. 分数不够（< MIN_SCORE）时明确返回 need_more_info / out_of_scope，不硬猜。

用法：
    python scripts/lookup.py "提升泵突然金属响声，泵体抖动得厉害"
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
FAULTS = ROOT / "references" / "faults"
MIN_SCORE = 3

_PUNCT = r"[\s，。、；：！？,.;:!?（）()\[\]\"'“”‘’\-—/]"


def norm(text: str) -> str:
    return re.sub(_PUNCT, "", str(text))


def load_faults() -> list[dict]:
    items = []
    for p in sorted(FAULTS.glob("*.yaml")):
        items.append(yaml.safe_load(p.read_text(encoding="utf-8")))
    return items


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
    results = []
    for item in load_faults():
        s, hits = score_item(text, item)
        if s > 0:
            results.append({"score": s, "hits": hits, "item": item})
    results.sort(key=lambda r: (-r["score"], r["item"]["id"]))
    return results[:topk]


def main() -> int:
    text = " ".join(sys.argv[1:]).strip()
    if not text:
        text = sys.stdin.read().strip()
    if not text:
        print("用法: python scripts/lookup.py \"现象描述\"")
        return 2

    results = lookup(text)
    if not results or results[0]["score"] < MIN_SCORE:
        print("need_more_info / out_of_scope：知识库未命中，不要下结论。")
        print("请补充：设备类型、设备所在单元、具体现象（声音/振动/温度/电流/流量）、出现时间与工况。")
        if results:
            print(f"（最接近的候选：{results[0]['item']['id']}，仅 {results[0]['score']} 分，低于阈值）")
        return 0

    top = results[0]
    item = top["item"]
    print(f"命中：{item['id']} — {item['title']}（{item['unit']}，{item['equipment']}）")
    print(f"匹配关键词：{', '.join(top['hits'])}（score={top['score']}）\n")

    print("先追问（信息不全前不要下结论）：")
    for q in item.get("triage", []):
        print(f"  - {q['ask']}\n      为什么问：{q['why']}（依据 {q.get('basis')}）")

    print("\n可能原因（按可能性排序）：")
    for c in item.get("causes", []):
        print(f"  - [{c.get('prior')}] {c['cause']}\n      怎么区分：{c['test']}（依据 {c.get('basis')}）")

    print("\n排查顺序：")
    for i, s in enumerate(item.get("checklist", []), 1):
        print(f"  {i}. {s['step']}（依据 {s.get('basis')}）")

    print(f"\n安全提示：{item.get('safety')}")
    print(f"预防：{item.get('prevention')}")
    print("\n依据原文：")
    for s in item.get("sources", []):
        print(f"  - {s.get('standard')} {s.get('clause')}：{s.get('quote')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())