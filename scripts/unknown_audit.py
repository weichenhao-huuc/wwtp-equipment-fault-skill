#!/usr/bin/env python3
"""审计未知型号树终点收口情况，输出最差 10 棵树清单。

口径与 docs/unknown-tree-endpoints.md 一致：
- v2：concluded / safety_stop / blocked_on（blocked_on 必须有判别合同，不记为违规）
- v1：confirmed→已收口、safety→安全停机；suspected/teardown→违规（存量无判别）
- 排序按违规终点数量降序，并列按违规占比降序。

用法：
  python scripts/unknown_audit.py
  python scripts/unknown_audit.py --write
"""
from __future__ import annotations

import argparse
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
TREES = ROOT / "references" / "unknown-trees"
OUT = ROOT / "docs" / "audits" / "unknown-tree-endpoints-2027-01-02.md"


def collect() -> list[dict]:
    rows = []
    for path in sorted(TREES.glob("*.yaml")):
        tree = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        version = int(tree.get("schema_version") or 1)
        outs = tree.get("outcomes") or {}
        concluded = safety = blocked = violation = 0
        for out in outs.values():
            if not isinstance(out, dict):
                violation += 1
                continue
            if version >= 2:
                kind = out.get("kind")
                if kind == "concluded":
                    concluded += 1
                elif kind == "safety_stop":
                    safety += 1
                elif kind == "blocked_on":
                    blocked += 1
                else:
                    violation += 1
            else:
                lvl = out.get("level")
                if lvl == "confirmed":
                    concluded += 1
                elif lvl == "safety":
                    safety += 1
                else:
                    violation += 1
        total = len(outs)
        rows.append({
            "id": tree.get("id") or path.stem,
            "name": tree.get("name") or "",
            "version": version,
            "total": total,
            "concluded": concluded,
            "safety": safety,
            "blocked": blocked,
            "violation": violation,
            "rate": (violation * 100 / total) if total else 0.0,
        })
    rows.sort(key=lambda r: (-r["violation"], -r["rate"], r["id"]))
    return rows


def render(rows: list[dict]) -> str:
    total = sum(r["total"] for r in rows)
    v2 = [r for r in rows if r["version"] >= 2]
    v1 = [r for r in rows if r["version"] < 2]
    concluded = sum(r["concluded"] for r in rows)
    safety = sum(r["safety"] for r in rows)
    blocked = sum(r["blocked"] for r in rows)
    violation = sum(r["violation"] for r in rows)
    lines = [
        "# 未知型号树终点收口审计（2027-01-02）",
        "",
        "> 口径：v2 终点 `concluded / safety_stop / blocked_on`；v1 的 `confirmed` 计已收口、`safety` 计安全停机、`suspected/teardown` 计违规（存量无判别合同）。违规终点才是迁移队列；`blocked_on` 已带判别合同，不计违规。",
        "",
        "## 总览",
        "",
        f"- 树总数：{len(rows)}（v2 已迁移 {len(v2)}，存量 v1 {len(v1)}）",
        f"- 终点总数：{total}",
        f"- concluded：{concluded}；safety_stop：{safety}；blocked_on：{blocked}；违规（存量无判别）：{violation}",
        f"- 违规占比：{violation * 100 / total:.1f}%（目标不是压到 0，而是迁移为带判别合同的 `blocked_on`）",
        "",
        "## 最差 10 棵树（按违规终点数量，其次按违规占比）",
        "",
        "| # | 树 id | 名称 | 版本 | 终点 | 已收口 | 安全 | 有判别挂起 | 违规 | 违规占比 |",
        "| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for i, r in enumerate(rows[:10], 1):
        lines.append(
            f"| {i} | `{r['id']}` | {r['name']} | v{r['version']} | {r['total']} | "
            f"{r['concluded']} | {r['safety']} | {r['blocked']} | {r['violation']} | {r['rate']:.1f}% |"
        )
    lines += [
        "",
        "## 迁移建议",
        "",
        "1. 先迁上表中违规数量最多、现场高频的设备树，一次只迁一棵，保留 v1 基线不新增；",
        "2. 迁移时按 `docs/unknown-tree-endpoints.md`：confirmed→`concluded`、safety→`safety_stop`、suspected/teardown→`blocked_on` + 共享试验库 + who/what/resume_map；",
        "3. 迁移后同步更新 `tests/unknown_paths.jsonl` 的路径/期望等级并跑全量 eval；",
        "4. 未迁移的 v1 树继续受 `references/unknown-legacy-baseline.json` 冻结基线约束，CI 只拦新增无判别挂起。",
        "",
        "## v2 样板",
        "",
        "- `long-shaft-pump`：24 个终点，concluded 9 / safety_stop 1 / blocked_on 14 / 违规 0；共享试验库见 `references/unknown-discriminators.yaml`。",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    text = render(collect())
    if args.write:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(text, encoding="utf-8")
        print(f"已写入 {OUT}")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
