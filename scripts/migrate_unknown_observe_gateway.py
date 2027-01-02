#!/usr/bin/env python3
"""把入口的“说不清/其他现象”改接到安全观察网关 q_basic_observe。

背景：未迁移的通用树在 `q_symptom`（start）里把“说不清具体现象”直接指向
`blocked_on` 兜底终点，用户第一问就会被挂起。本脚本照长轴液下泵样板，为每张
树新增一个 `q_basic_observe` 问题节点：列出现有安全可观察的现象分类（复用原
入口选项），只有“现场没人能实际观察”才落到原来的 `blocked_on` 终点。

纯数据迁移：不新增/删除终点，不改变任何终点 kind，不增加知识条目。
用法：
  python scripts/migrate_unknown_observe_gateway.py --check
  python scripts/migrate_unknown_observe_gateway.py --write
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
TREES = ROOT / "references" / "unknown-trees"

ASK_GENERAL = (
    "现场能先确认哪一项？只做安全观察：看运行指示/显示与报警原文、"
    "听异响或振动、看液位/流量/压力、看泄漏/堵塞或出水；"
    "不接触转动部件、不带电开柜，遇泄漏/有毒气体先撤离并上报。"
)
ASK_INSTRUMENT = (
    "现场能先确认哪一项？只做安全观察：看显示与报警原文、看试剂/标样和样品液位、"
    "看取样/泵阀是否动作、留意泄漏或异常声音；不拆解分析仪、不带电开柜。"
)
WHY = (
    "把“说不清/其他现象”改成可继续回答的安全观察问题节点，"
    "只有现场确实无人能观察时才挂起。"
)
NO_IDEA_TEXT = "现场没人能实际观察，或观察后仍无法确认现象"


def vague_target(start_node: dict, outcomes: dict) -> str | None:
    """返回入口中代表“说不清/信息不足”的选项 key。"""
    for key, opt in start_node["options"].items():
        rid = opt.get("result")
        text = str(opt.get("text", ""))
        if not rid:
            continue
        out = outcomes.get(rid) or {}
        if out.get("kind") != "blocked_on":
            continue
        if key == "unclear" or (
            key == "other" and re.search(r"说不清|无法分类|信息不足", text)
        ):
            return key
    return None


def migrate_tree(tree: dict) -> tuple[bool, str, str]:
    """原地修改一张树；返回 (changed, target_key, no_idea_key)。"""
    if "q_basic_observe" in tree["nodes"]:
        return False, "", ""
    start_id = str(tree["start"])
    start_node = tree["nodes"][start_id]
    target = vague_target(start_node, tree["outcomes"])
    if target is None:
        return False, "", ""

    target_result = str(start_node["options"][target]["result"])
    opts: dict[str, dict] = {}
    for key, opt in start_node["options"].items():
        if key == target:
            continue
        opts[key] = dict(opt)
    no_idea_key = "no_idea"
    while no_idea_key in opts:
        no_idea_key += "_fallback"
    opts[no_idea_key] = {"text": NO_IDEA_TEXT, "result": target_result}

    ask = ASK_INSTRUMENT if tree.get("category") == "instrumentation" else ASK_GENERAL
    tree["nodes"]["q_basic_observe"] = {"ask": ask, "why": WHY, "options": opts}
    # 入口“说不清”改为进入观察网关，不再直接挂起
    start_node["options"][target] = {"text": start_node["options"][target]["text"], "next": "q_basic_observe"}
    return True, target, no_idea_key


def main() -> int:
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--check", action="store_true", help="只统计还有多少棵树需要迁移")
    g.add_argument("--write", action="store_true", help="写入迁移结果")
    args = ap.parse_args()

    changed = 0
    already = 0
    skipped = 0
    for p in sorted(TREES.glob("*.yaml")):
        tree = yaml.safe_load(p.read_text(encoding="utf-8"))
        if "q_basic_observe" in tree["nodes"]:
            already += 1
            continue
        probe = yaml.safe_load(p.read_text(encoding="utf-8"))
        ok, target, no_idea = migrate_tree(probe)
        if not ok:
            skipped += 1
            continue
        if args.check:
            changed += 1
            print(f"[待迁移] {p.stem}: {target} -> q_basic_observe (no_idea={no_idea})")
            continue
        changed += 1
        p.write_text(
            yaml.safe_dump(probe, allow_unicode=True, sort_keys=False, default_flow_style=False),
            encoding="utf-8",
        )
        print(f"[已迁移] {p.stem}: {target} -> q_basic_observe (no_idea={no_idea})")

    if args.check:
        print(f"[待迁移] {changed} 棵；已有网关 {already} 棵；无入口说不清分支 {skipped} 棵")
    else:
        print(f"[完成] 迁移 {changed} 棵；已有网关 {already} 棵；无入口说不清分支 {skipped} 棵")
    return 0


if __name__ == "__main__":
    sys.exit(main())
