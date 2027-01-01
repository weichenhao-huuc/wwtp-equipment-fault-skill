#!/usr/bin/env python3
"""多设备并发/连锁故障层（cascade）：把一句话对到候选连锁模式并给先后顺序。

用法：
  python scripts/cascade.py --list
  python scripts/cascade.py --match "1号进水泵停了以后，2号泵启停特别频繁"
  python scripts/cascade.py "粗格栅不运行，泵被垃圾堵了"

设计边界：
  - 只做候选提示和排序，不把相关当因果，不替代单设备追问树，不现场编链。
  - 工艺异常（出水氨氮/COD/总氮/总磷超标、污泥膨胀等）明确不接。
  - 匹配不到时返回空清单，提示按通用优先级先安全隔离再逐台查。
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CASCADE = ROOT / "references" / "cascade.yaml"

PROCESS_TERMS = (
    "出水氨氮", "氨氮超标", "氨氮升高", "COD超标", "COD 超标", "化学需氧量超标",
    "总氮超标", "总磷超标", "出水超标", "水质超标", "污泥膨胀", "生物泡沫",
    "污泥老化", "二沉池漂泥", "出水SS", "出水悬浮物",
)
SEQUENCE_MARKERS = (
    "先", "然后", "接着", "后来", "以后", "之后", "随后", "再", "同时", "又", "当", "发现",
)
DEVICE_WORDS = (
    "格栅", "提升泵", "进水泵", "潜污泵", "鼓风机", "脱水机", "搅拌机", "刮泥机",
    "吸泥机", "闸门", "输送机", "加药泵", "计量泵", "冷却塔", "离心机", "压滤机",
)
SPECIFIC_PUMP_WORDS = ("提升泵", "进水泵", "潜污泵", "加药泵", "计量泵")


def load_patterns(path: Path = CASCADE) -> list[dict]:
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    patterns = data.get("patterns")
    if not isinstance(patterns, list):
        return []
    return [p for p in patterns if isinstance(p, dict) and p.get("status") == "active"]


def _match_pattern(pattern: dict, text: str) -> dict | None:
    """所有 cue 组都要至少命中一个词；返回最早命中位置与命中词。"""
    cues = pattern.get("cues")
    if not isinstance(cues, list) or not cues:
        return None
    matched_groups: list[str] = []
    hits: list[str] = []
    earliest: int | None = None
    for group in cues:
        terms = [str(t) for t in (group.get("any") or []) if str(t)]
        found = [t for t in terms if t in text]
        if not found:
            return None
        matched_groups.append(found[0])
        for term in found:
            pos = text.find(term)
            if pos >= 0:
                hits.append(term)
                if earliest is None or pos < earliest:
                    earliest = pos
    return {"matched_terms": hits, "group_hits": matched_groups, "position": earliest if earliest is not None else 0}


def match(text: str, patterns: list[dict] | None = None) -> dict:
    """纯函数：返回候选连锁模式（按现场描述出现顺序排序）。"""
    text = str(text or "").strip()
    pats = load_patterns() if patterns is None else patterns
    process_hits = [t for t in PROCESS_TERMS if t in text]
    out_of_scope = bool(process_hits)

    matched: list[dict] = []
    for p in pats:
        r = _match_pattern(p, text)
        if not r:
            continue
        matched.append({
            "id": p.get("id"),
            "name": p.get("name"),
            "trigger": p.get("trigger"),
            "effect": p.get("effect"),
            "direction": p.get("direction"),
            "severity_hint": p.get("severity_hint"),
            "source_tier": p.get("source_tier"),
            "sources": p.get("sources") or [],
            "matched_terms": r["matched_terms"],
            "group_hits": r["group_hits"],
            "position": r["position"],
        })
    matched.sort(key=lambda m: (m["position"], str(m["id"])))
    for i, m in enumerate(matched):
        m["order"] = i + 1
        m["role"] = "先查（最靠前出现）" if i == 0 else "随后查（可能继发）"

    device_mentions: list[str] = [w for w in DEVICE_WORDS if w in text]
    pump_context = text.replace("泵房", "").replace("泵站", "").replace("泵坑", "")
    if not any(w in text for w in SPECIFIC_PUMP_WORDS) and "泵" in pump_context:
        device_mentions.append("泵")

    has_sequence = any(k in text for k in SEQUENCE_MARKERS)
    need_user_choice = (not matched) and (not out_of_scope) and len(device_mentions) >= 2 and not has_sequence

    if out_of_scope:
        advice = "描述里含工艺异常（" + "、".join(process_hits) + "），不接这条工艺支线；只处理前面设备本体故障，工艺问题交工艺/运行人员。"
    elif matched:
        ids = " → ".join(str(m["id"]) for m in matched)
        advice = f"候选链顺序：{ids}。先按先查项核实触发条件，再沿单设备追问树确认；每条的出处见 sources，不把相邻当因果。"
        if len(device_mentions) >= 2 and not has_sequence:
            advice += " 多台设备/多个现象未见明确先后，上述顺序只按描述出现位置排，需向现场确认时间先后。"
    elif need_user_choice:
        advice = "一句话提到多个设备但没有先后线索，不自动挑：先问用户最先发现哪个异常、各设备是否同一时间发生，再分别走单设备追问。"
    else:
        advice = "没有命中已收录的连锁模式，不现场编链；按安全隔离、先查最早出现/影响最大的设备、再逐台排查。"
    if out_of_scope and matched:
        advice += " 设备链候选： " + " → ".join(str(m["id"]) for m in matched) + "。"

    return {
        "text": text,
        "out_of_scope": out_of_scope,
        "process_terms": process_hits,
        "need_user_choice": need_user_choice,
        "device_mentions": device_mentions,
        "order": [m["id"] for m in matched],
        "matched": matched,
        "advice": advice,
    }


def render(result: dict) -> str:
    lines = ["== 多设备/连锁故障候选（cascade） ==", f"现场描述：{result['text']}"]
    if result["out_of_scope"]:
        lines.append("范围拦截：工艺异常（" + "、".join(result["process_terms"]) + "）不在设备排故范围，不接该支线。")
    if result["matched"]:
        lines.append("候选顺序：")
        for m in result["matched"]:
            lines.append(f"  {m['order']}. {m['id']} {m['name']}（{m['role']}，严重度提示：{m['severity_hint']}）")
            lines.append(f"     触发：{m['trigger']}")
            lines.append(f"     后果：{m['effect']}")
            lines.append(f"     现场线索：命中 {'、'.join(m['matched_terms'])}")
            lines.append(f"     出处：{len(m['sources'])} 条（来源分层：{m['source_tier']}）")
    else:
        lines.append("候选顺序：无（没有命中已收录的连锁模式）")
    if result["device_mentions"]:
        lines.append("设备线索：" + "；".join(result["device_mentions"]))
    lines.append("处理建议：" + result["advice"])
    lines.append("说明：cascade 只给候选链和排查顺序，不替代单设备追问；不把相关当因果，不套型号阈值，不现场编链。")
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description="多设备并发/连锁故障候选匹配")
    ap.add_argument("text", nargs="?", help="现场描述")
    ap.add_argument("--match", dest="match_text", help="现场描述（与位置参数等效）")
    ap.add_argument("--list", action="store_true", help="列出全部 active 连锁模式")
    ap.add_argument("--json", action="store_true", help="输出 JSON")
    args = ap.parse_args()

    if args.list:
        pats = load_patterns()
        if args.json:
            print(json.dumps(pats, ensure_ascii=False, indent=2))
            return 0
        print(f"== 连锁模式清单（{len(pats)} 条 active） ==")
        for p in pats:
            print(f"- {p['id']} {p['name']}（{p['direction']}，{p['severity_hint']}，{len(p.get('sources') or [])} 条出处）")
        return 0

    text = (args.match_text or args.text or "").strip()
    if not text:
        print('用法：python scripts/cascade.py --match "现场描述" 或 --list')
        return 2
    res = match(text)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        print(render(res))
    return 0


if __name__ == "__main__":
    sys.exit(main())
