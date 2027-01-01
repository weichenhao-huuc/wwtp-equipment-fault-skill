#!/usr/bin/env python3
"""生成并校验 docs/STATUS.md（仓库统计单一真源）。

用法：
  python scripts/stats.py            # 打印当前统计 Markdown
  python scripts/stats.py --write    # 重写 docs/STATUS.md
  python scripts/stats.py --check    # 校验 docs/STATUS.md 是否与当前仓库一致
"""
from __future__ import annotations

import argparse
import sys
from collections import Counter
from pathlib import Path

import yaml

from provenance import TIER_LABELS, TIER_ORDER, load as load_provenance

ROOT = Path(__file__).resolve().parents[1]


def _load_yaml(path: Path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def compute() -> dict:
    catalog = _load_yaml(ROOT / "references" / "catalog.yaml")
    categories = catalog.get("categories", [])
    n_types = 0
    n_active = 0
    n_planned = 0
    for cat in categories:
        for typ in cat.get("types", []):
            n_types += 1
            for line in typ.get("lines", []):
                if line.get("status") == "active":
                    n_active += 1
                elif line.get("status") == "planned":
                    n_planned += 1

    fault_files = sorted((ROOT / "references" / "faults").glob("*.yaml"))
    entries = 0
    covered_entries = 0
    causes = 0
    covered_causes = 0
    citations: list[str] = []
    manual_citations: list[str] = []
    for path in fault_files:
        data = _load_yaml(path)
        entries += 1
        entry_covered = False
        for cause in data.get("causes", []) or []:
            causes += 1
            case_ids = [
                src.get("case_id")
                for src in (cause.get("sources") or [])
                if src.get("type") == "case" and src.get("case_id")
            ]
            manual_citations.extend(
                str(src.get("doc"))
                for src in (cause.get("sources") or [])
                if src.get("type") == "manual" and src.get("doc")
            )
            if case_ids:
                covered_causes += 1
                entry_covered = True
                citations.extend(case_ids)
        if entry_covered:
            covered_entries += 1

    case_files = sorted((ROOT / "references" / "cases").glob("*.md"))
    cited_unique = sorted(set(citations))
    uncited = len(case_files) - len(cited_unique)

    manuals = len(list((ROOT / "references" / "manuals").glob("*.md")))
    unknown_trees = len(list((ROOT / "references" / "unknown-trees").glob("*.yaml")))
    cascade_doc = _load_yaml(ROOT / "references" / "cascade.yaml")
    cascade_patterns = [
        p for p in (cascade_doc.get("patterns") or []) if isinstance(p, dict) and p.get("status") == "active"
    ]
    cascade_sources = sum(len(p.get("sources") or []) for p in cascade_patterns)

    endpoint = Counter()
    migrated_trees = 0
    legacy_trees = 0
    for path in sorted((ROOT / "references" / "unknown-trees").glob("*.yaml")):
        tree = _load_yaml(path)
        version = int(tree.get("schema_version") or 1)
        if version >= 2:
            migrated_trees += 1
        else:
            legacy_trees += 1
        for out in (tree.get("outcomes") or {}).values():
            if version >= 2:
                kind = str(out.get("kind") or "")
                if kind == "concluded":
                    endpoint["concluded"] += 1
                elif kind == "safety_stop":
                    endpoint["safety_stop"] += 1
                elif kind == "blocked_on":
                    endpoint["blocked_on"] += 1
                else:
                    endpoint["violation"] += 1
            else:
                level = str(out.get("level") or "")
                if level == "confirmed":
                    endpoint["concluded"] += 1
                elif level == "safety":
                    endpoint["safety_stop"] += 1
                elif level == "suspected" or level == "teardown":
                    endpoint["violation"] += 1
                else:
                    endpoint["violation"] += 1

    prov = load_provenance()
    prov_manuals = prov.get("manuals") or {}
    prov_cases = prov.get("cases") or {}
    manual_tiers = Counter(v.get("source_tier") for v in prov_manuals.values())
    case_tiers = Counter(v.get("source_tier") for v in prov_cases.values())
    manual_cit_tiers = Counter(
        (prov_manuals.get(doc) or {}).get("source_tier", "未登记") for doc in manual_citations
    )
    case_cit_tiers = Counter(
        (prov_cases.get(cid) or {}).get("source_tier", "未登记") for cid in citations
    )

    test_files = [
        "cases.jsonl",
        "identify.jsonl",
        "triage_paths.jsonl",
        "unknown_cases.jsonl",
        "unknown_paths.jsonl",
        "cascade_cases.jsonl",
    ]
    test_counts = {}
    for name in test_files:
        p = ROOT / "tests" / name
        test_counts[name] = sum(
            1 for line in p.read_text(encoding="utf-8").splitlines() if line.strip()
        )

    return {
        "categories": len(categories),
        "types": n_types,
        "active_lines": n_active,
        "planned_lines": n_planned,
        "entries": entries,
        "covered_entries": covered_entries,
        "zero_entries": entries - covered_entries,
        "causes": causes,
        "covered_causes": covered_causes,
        "zero_causes": causes - covered_causes,
        "cases": len(case_files),
        "cited_cases": len(cited_unique),
        "uncited_cases": uncited,
        "citations": len(citations),
        "manuals": manuals,
        "manual_citations": len(manual_citations),
        "manual_tiers": dict(manual_tiers),
        "case_tiers": dict(case_tiers),
        "manual_cit_tiers": dict(manual_cit_tiers),
        "case_cit_tiers": dict(case_cit_tiers),
        "provenance_date": prov.get("verified_at", ""),
        "unknown_trees": unknown_trees,
        "unknown_migrated_trees": migrated_trees,
        "unknown_legacy_trees": legacy_trees,
        "unknown_endpoints": dict(endpoint),
        "unknown_endpoint_total": sum(endpoint.values()),
        "cascade_patterns": len(cascade_patterns),
        "cascade_sources": cascade_sources,
        "tests_total": sum(test_counts.values()),
        "test_counts": test_counts,
    }


def _tier_summary(counts: dict) -> str:
    parts = [f"{TIER_LABELS[t]} {counts[t]}" for t in TIER_ORDER if counts.get(t)]
    if counts.get("未登记"):
        parts.append(f"未登记 {counts['未登记']}")
    return "、".join(parts) or "无"


def _endpoint_summary(s: dict) -> str:
    ep = s["unknown_endpoints"]
    total = max(s["unknown_endpoint_total"], 1)
    labels = [
        ("concluded", "concluded（已收口）"),
        ("safety_stop", "safety_stop（安全停机）"),
        ("blocked_on", "blocked_on（有判别挂起）"),
        ("violation", "违规（存量无判别）"),
    ]
    return "、".join(
        f"{label} {ep.get(key, 0)}（{ep.get(key, 0) * 100 / total:.1f}%）"
        for key, label in labels
    )


def render(s: dict) -> str:
    t = s["test_counts"]
    return (
        "# 仓库状态（自动生成）\n\n"
        "> 本文件由 `python scripts/stats.py --write` 根据当前仓库内容生成，**不要手改**；"
        "CI 通过 `python scripts/stats.py --check` 校验其与仓库现状一致。\n\n"
        "## 目录与知识量\n\n"
        f"- 设备目录：**{s['categories']} 大类 / {s['types']} 类型 / "
        f"{s['active_lines']} 个 active 系列 + {s['planned_lines']} 个 planned 系列**\n"
        f"- 故障条目：**{s['entries']} 条**（{s['covered_entries']} 条至少挂 1 条案例旁证，"
        f"{s['zero_entries']} 条整条零案例）\n"
        f"- 原因记录：**{s['causes']} 条**（{s['covered_causes']} 条至少挂 1 条案例旁证，"
        f"{s['zero_causes']} 条零案例）\n"
        f"- 维修案例：**{s['cases']} 篇**（已引用 {s['cited_cases']} 篇，未挂载 {s['uncited_cases']} 篇；"
        f"共 {s['citations']} 次引用）\n"
        f"- 手册摘录：**{s['manuals']} 份**\n"
        f"- 未知型号通用诊断树：**{s['unknown_trees']} 张**\n"
        f"- 多设备连锁模式（`references/cascade.yaml`）：**{s['cascade_patterns']} 条 active**"
        f"（来源引用 {s['cascade_sources']} 条；无未挂源 draft）\n\n"
        "## 未知树终点收口（schema v2 口径）\n\n"
        f"- 已迁移 v2：**{s['unknown_migrated_trees']} 张**；存量 v1：**{s['unknown_legacy_trees']} 张**\n"
        f"- 终点合计 **{s['unknown_endpoint_total']} 个**："
        f"{_endpoint_summary(s)}；"
        "违规=存量 v1 中尚未迁移的 suspected/teardown（无判别合同，当前已清零）；"
        "CI 拦截新增无判别挂起，新增/修改树必须走 v2 判别合同。\n\n"
        f"## 来源分层（`references/provenance.yaml`，盘点日 {s['provenance_date']}）\n\n"
        f"- 手册摘录 **{s['manuals']} 份**：{_tier_summary(s['manual_tiers'])}；"
        f"直接引文 **{s['manual_citations']} 条**（{_tier_summary(s['manual_cit_tiers'])}）\n"
        f"- 维修案例 **{s['cases']} 篇**：{_tier_summary(s['case_tiers'])}；"
        f"案例引文 **{s['citations']} 次**（{_tier_summary(s['case_cit_tiers'])}）\n"
        "- 分层只说明出处类型，不代表内容真伪已逐条复核；链接巡检用 `python scripts/link_check.py --write`，"
        f"报告见 `docs/audits/link-check-{s['provenance_date']}.md`（反映执行时网络可达性，不作为来源失效的单独依据）。\n\n"
        "## 种子测试集（`scripts/eval.py`）\n\n"
        f"- 合计：**{s['tests_total']} 项**\n"
        f"  - `tests/cases.jsonl`：{t['cases.jsonl']}\n"
        f"  - `tests/identify.jsonl`：{t['identify.jsonl']}\n"
        f"  - `tests/triage_paths.jsonl`：{t['triage_paths.jsonl']}\n"
        f"  - `tests/unknown_cases.jsonl`：{t['unknown_cases.jsonl']}\n"
        f"  - `tests/unknown_paths.jsonl`：{t['unknown_paths.jsonl']}\n"
        f"  - `tests/cascade_cases.jsonl`：{t['cascade_cases.jsonl']}\n\n"
        "## 校验入口\n\n"
        "- `python scripts/stats.py --check`：本文件与仓库现状一致\n"
        "- `python scripts/validate.py`：条目结构、追问树、引文逐字溯源、catalog 一致性、provenance 来源分层覆盖、连锁层 active 有源校验\n"
        "- `python scripts/link_check.py`：按 provenance 清单巡检来源链接可达性（独立脚本，不属 CI）\n"
        "- `python scripts/unknown_diagnose.py --check`：通用树全覆盖、可达性、无环、无品牌名\n"
        "- `python scripts/unknown_diagnose.py --check-paths`：全部根→终点路径逐条实跑\n"
        "- `python scripts/eval.py`：全量种子测试集\n"
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--write", action="store_true", help="重写 docs/STATUS.md")
    group.add_argument("--check", action="store_true", help="校验 docs/STATUS.md")
    args = parser.parse_args()

    rendered = render(compute())
    target = ROOT / "docs" / "STATUS.md"
    if args.write:
        target.write_text(rendered, encoding="utf-8")
        print(f"已写入 {target}")
        return 0
    if args.check:
        existing = target.read_text(encoding="utf-8") if target.exists() else ""
        if existing != rendered:
            print("docs/STATUS.md 与仓库现状不一致；请运行 python scripts/stats.py --write", file=sys.stderr)
            return 1
        print("docs/STATUS.md 与仓库现状一致")
        return 0
    print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
