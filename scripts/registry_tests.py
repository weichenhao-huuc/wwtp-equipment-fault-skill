#!/usr/bin/env python3
"""共享判别试验注册表维护：references/tests.yaml。

用法：
  python scripts/registry_tests.py --write   # 根据 77 张未知树重算 used_by
  python scripts/registry_tests.py --check   # 校验 used_by 与树引用一致、字段齐全
"""
from __future__ import annotations

import argparse
import sys
from collections import OrderedDict, defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "references" / "tests.yaml"
TREES_DIR = ROOT / "references" / "unknown-trees"
REQUIRED = ("name", "instrument", "requires_power_off", "who", "safety_note", "how", "default_outcomes", "used_by")


class _Dumper(yaml.SafeDumper):
    pass


_Dumper.add_representer(
    OrderedDict,
    lambda dumper, data: dumper.represent_mapping("tag:yaml.org,2002:map", data.items()),
)


def collect_used_by() -> dict[str, list[str]]:
    used: dict[str, set[str]] = defaultdict(set)
    for p in sorted(TREES_DIR.glob("*.yaml")):
        tree = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
        for out in (tree.get("outcomes") or {}).values():
            if not isinstance(out, dict) or out.get("kind") != "blocked_on":
                continue
            for disc in out.get("discriminators") or []:
                if isinstance(disc, dict) and disc.get("test"):
                    used[str(disc["test"])].add(p.stem)
    return {k: sorted(v) for k, v in used.items()}


def load_registry() -> dict:
    return yaml.safe_load(REGISTRY.read_text(encoding="utf-8")) or {}


def write_registry() -> None:
    data = load_registry()
    tests = data.get("tests") or {}
    used = collect_used_by()
    unknown = sorted(set(used) - set(tests))
    if unknown:
        raise SystemExit(f"树引用了未注册的试验: {unknown}")
    for tid, meta in tests.items():
        meta["used_by"] = used.get(tid, [])
    data["tests"] = tests
    REGISTRY.write_text(
        yaml.dump(data, Dumper=_Dumper, allow_unicode=True, sort_keys=False, width=110),
        encoding="utf-8",
        newline="\n",
    )
    print(f"已写入 {REGISTRY}（{len(tests)} 条试验，{sum(1 for v in tests.values() if v.get('used_by'))} 条被引用）")


def check_registry() -> list[str]:
    data = load_registry()
    tests = data.get("tests") or {}
    used = collect_used_by()
    errs: list[str] = []
    for tid in sorted(set(used) - set(tests)):
        errs.append(f"树引用了未注册试验 {tid}")
    for tid, meta in tests.items():
        if not isinstance(meta, dict):
            errs.append(f"{tid} 不是映射")
            continue
        for k in REQUIRED:
            if k not in meta or meta[k] in (None, ""):
                errs.append(f"{tid} 缺字段 {k}")
        if not isinstance(meta.get("requires_power_off"), bool):
            errs.append(f"{tid}.requires_power_off 必须是布尔值")
        if meta.get("used_by") != used.get(tid, []):
            errs.append(f"{tid}.used_by 与树引用不一致（运行 --write 刷新）")
        if not meta.get("used_by") and tid not in used:
            errs.append(f"{tid} 未被任何树引用")
    return errs


def main() -> int:
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--write", action="store_true")
    g.add_argument("--check", action="store_true")
    args = ap.parse_args()
    if args.write:
        write_registry()
        return 0
    errs = check_registry()
    if errs:
        for e in errs:
            print(f"[FAIL] {e}")
        return 1
    n = len(load_registry().get("tests") or {})
    print(f"[ OK ] 判别试验注册表：{n} 条试验字段齐全，used_by 与树引用一致")
    return 0


if __name__ == "__main__":
    sys.exit(main())
