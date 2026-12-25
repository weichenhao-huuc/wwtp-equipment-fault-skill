#!/usr/bin/env python3
"""设备目录工具：读取 references/catalog.yaml，提供目录查询与索引。

层级：category（大类）→ type（设备子类）→ line（品牌/系列）→ entries（故障条目）

用法：
    python scripts/catalog.py list
    python scripts/catalog.py show sulzer-j
    python scripts/catalog.py show submersible-sewage-pump
"""
from __future__ import annotations

import sys
from functools import lru_cache
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "references" / "catalog.yaml"


@lru_cache(maxsize=1)
def load_catalog() -> dict:
    """加载目录；同一进程内缓存，避免 lookup/resolve/eval 反复读文件。"""
    return yaml.safe_load(CATALOG.read_text(encoding="utf-8"))


def iter_types(cat: dict):
    for c in cat.get("categories", []):
        for t in c.get("types", []) or []:
            yield c, t


def iter_lines(cat: dict):
    for c, t in iter_types(cat):
        for line in t.get("lines", []) or []:
            yield c, t, line


def entry_index(cat: dict) -> dict[str, dict]:
    """条目 id -> {category, type, line}。"""
    out: dict[str, dict] = {}
    for c, t, line in iter_lines(cat):
        for eid in line.get("entries", []) or []:
            out[str(eid)] = {"category": c, "type": t, "line": line}
    return out


def find_line(cat: dict, key: str):
    for c, t, line in iter_lines(cat):
        if line.get("id") == key:
            return c, t, line
    return None


def find_type(cat: dict, key: str):
    for c, t in iter_types(cat):
        if t.get("id") == key:
            return c, t
    return None


def main() -> int:
    args = sys.argv[1:]
    cat = load_catalog()
    if not args or args[0] == "list":
        for c, t in iter_types(cat):
            status = "已收录" if t.get("status") == "active" else "待收录"
            print(f"{c['id']:<16} {c['name']}  >  {t['id']:<26} {t['name']}  [{status}]")
            for c2, t2, line in iter_lines(cat):
                if t2 is t:
                    n = len(line.get("entries") or [])
                    print(f"     └ {line['id']:<14} {line['brand']} {line.get('series', '')}（{n} 条）")
        return 0

    if args[0] == "show" and len(args) >= 2:
        key = args[1]
        hit = find_line(cat, key)
        if hit:
            c, t, line = hit
            print(f"大类：{c['name']}（{c['id']}）")
            print(f"子类：{t['name']}（{t['id']}）")
            print(f"系列：{line['brand']} {line.get('series', '')}（{line['id']}）")
            print(f"状态：{line.get('status')}｜手册：{line.get('manual', '-')}")
            print(f"型号：{', '.join(line.get('models') or [])}")
            print("条目：")
            for e in line.get("entries") or []:
                print(f"  - {e}")
            return 0
        ht = find_type(cat, key)
        if ht:
            c, t = ht
            print(f"大类：{c['name']}（{c['id']}）")
            print(f"子类：{t['name']}（{t['id']}）｜状态：{t.get('status')}")
            print(f"别称：{', '.join(t.get('aka') or [])}")
            print(f"常见位置：{', '.join(t.get('typical_locations') or [])}")
            for x in t.get("traits") or []:
                print(f"  特征：{x}")
            for c2, t2, line in iter_lines(cat):
                if t2 is t:
                    print(f"  系列：{line['id']}（{line.get('status')}）")
            if t.get("note"):
                print(f"备注：{t['note']}")
            return 0
        print(f"找不到：{key}")
        return 1

    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())