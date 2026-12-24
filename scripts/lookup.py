#!/usr/bin/env python3
"""零模型检索：把一句现场描述匹配到 references/faults/*.yaml。

不调用任何大模型、不需要密钥。只做两件事：
1. 用 phenomenon 关键词做子串打分，给出候选条目；
2. 分数不够（< MIN_SCORE）时明确返回 need_more_info / out_of_scope，不硬猜。

用法：
    python scripts/lookup.py "Sulzer J7 的泵一启动就跳，热保护动作"
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
FAULTS = ROOT / "references" / "faults"
MIN_SCORE = 2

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
        print('用法: python scripts/lookup.py "现象描述"')
        return 2

    results = lookup(text)
    if not results or results[0]["score"] < MIN_SCORE:
        print("need_more_info / out_of_scope：知识库未命中，不要下结论。")
        print("请补充：设备类型与型号（如 Sulzer J7）、具体现象（不转/启动即停/出水少/噪音振动）、出现时间与现场情况。")
        if results:
            print(f"（最接近的候选：{results[0]['item']['id']}，仅 {results[0]['score']} 分，低于阈值）")
        return 0

    top = results[0]
    item = top["item"]
    at = item.get("applies_to", {})
    print(f"命中：{item['id']} — {item['title']}")
    print(f"设备：{item['equipment']}｜适用：{at.get('brand')} {at.get('series')}｜型号：{', '.join(at.get('models', []))}")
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