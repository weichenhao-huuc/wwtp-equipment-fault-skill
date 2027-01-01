#!/usr/bin/env python3
"""设备目录工具：读取 references/catalog.yaml，提供目录查询与索引。

层级：category（大类）→ type（设备子类）→ line（品牌/系列）→ entries（故障条目）

用法：
    python scripts/catalog.py list
    python scripts/catalog.py show sulzer-j
    python scripts/catalog.py show submersible-sewage-pump
"""
from __future__ import annotations

import re
import sys
from functools import lru_cache
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "references" / "catalog.yaml"

_PUNCT = r"[\s，。、；：！？,.;:!?（）()\[\]\"'“”‘’\-—/]"


def norm(text: str) -> str:
    return re.sub(_PUNCT, "", str(text)).lower()


def _split_outside_parens(text: str) -> list[str]:
    """按括号外的 / 拆分；括号里的 / 往往是单位、型号后缀或说明书编号，不能切。"""
    parts, buf, depth = [], [], 0
    for ch in str(text):
        if ch in "（(":
            depth += 1
        elif ch in "）)":
            depth = max(0, depth - 1)
        if ch == "/" and depth == 0:
            parts.append("".join(buf)); buf = []
        else:
            buf.append(ch)
    parts.append("".join(buf))
    return parts


@lru_cache(maxsize=8192)
def _ascii_token_pattern(token_norm: str) -> re.Pattern:
    """把去标点的小写 ASCII token 编成允许分隔符（空格/连字符/斜线）的边界正则。"""
    core = r"[^a-z0-9]*".join(re.escape(ch) for ch in token_norm)
    return re.compile(rf"(?<![a-z0-9]){core}(?![a-z0-9])")


def match_token(token: str, text: str) -> bool:
    """token 是否出现在原始文本里。

    纯 ASCII 字母数字 token（如 ABS、J4、XFP、KSB）按词边界匹配，允许中间夹空格/连字符，
    避免 ABS 命中 absolute，同时兼容 “KSB Amarex N” 这类品牌与型号连写；
    含中文的 token 仍按去标点后的子串匹配。
    """
    t = norm(token)
    if not t:
        return False
    if re.fullmatch(r"[a-z]+", t) and len(t) <= 3:
        return _ascii_token_pattern(t).search(str(text).lower()) is not None
    return t in norm(text)


def pick_dominant_line_hits(hits: list) -> list:
    """同一句里命中多个系列时，判断是否有一个系列明显更具体。

    hits 为 [(matched, category, type, line), ...]。只有当最长命中词只属于一个系列，
    且其他系列命中的词都包含在该系列已命中的某个更长词里时才收窄（如
    “ABS XFP 100G-CB1”归 XFP，“KSB KRTK”归 Amarex KRT）；“Sulzer 和 DESMI”这类
    不同品牌的并列仍保留为多系列歧义。
    """
    if len({x[3]["id"] for x in hits}) <= 1:
        return hits
    longest = max(len(x[0]) for x in hits)
    top_ids = {x[3]["id"] for x in hits if len(x[0]) == longest}
    if len(top_ids) != 1:
        return hits
    top_id = next(iter(top_ids))
    top_tokens = [tok for x in hits if x[3]["id"] == top_id for tok in (x[4] if len(x) > 4 else [x[0]])]
    others = [x for x in hits if x[3]["id"] != top_id]
    if all(any(om in tok for om in (x[4] if len(x) > 4 else [x[0]]) for tok in top_tokens) for x in others):
        return [x for x in hits if x[3]["id"] == top_id]
    return hits


def narrow_line_hits_by_device(cat: dict, hits: list, text: str) -> list:
    """多个系列同时命中时，用文本里出现的子类/大类词把无关设备筛掉。

    hits 为 [(matched, category, type, line), ...]；只在筛选后非空时收窄。
    """
    if len({x[3]["id"] for x in hits}) <= 1:
        return hits
    type_ids = set()
    for c, t in iter_types(cat):
        toks = (t.get("aka") or []) + [t.get("name", "")]
        if any(match_token(x, text) for x in toks):
            type_ids.add(str(t["id"]))
    if type_ids:
        narrowed = [x for x in hits if str(x[2]["id"]) in type_ids]
        if narrowed:
            hits = narrowed
    if len({x[3]["id"] for x in hits}) <= 1:
        return hits
    cat_ids = set()
    for c in cat.get("categories", []):
        toks = (c.get("aka") or []) + [c.get("name", "")]
        if any(match_token(x, text) for x in toks):
            cat_ids.add(str(c["id"]))
    if cat_ids:
        narrowed = [x for x in hits if str(x[1]["id"]) in cat_ids]
        if narrowed:
            hits = narrowed
    return hits


def generic_type_terms(cat: dict) -> set[str]:
    """子类通用名（aka/name）的归一化集合；这些词只该定位到 type，不能靠 line 的 series 碎片抢先命中。"""
    out = set()
    for _, t in iter_types(cat):
        for x in (t.get("aka") or []) + [t.get("name", "")]:
            n = norm(x)
            if n:
                out.add(n)
    return out


def line_tokens(line: dict, generic_terms: set[str] | None = None) -> list[str]:
    """line 级匹配词：aliases 按 / 拆同义写法；series 只拆括号外 /；models 整段保留，绝不拆单位/选项。

    同时过滤与子类通用名完全相同的词（如 series 里的“带式压滤机”），避免泛称被某个 line 抢占。
    """
    generic = generic_terms or set()
    out: list[str] = []

    def add(part: str, skip_generic: bool = False) -> None:
        part = part.strip()
        n = norm(part)
        if len(n) >= 2 and not (skip_generic and n in generic):
            out.append(part)

    for item in line.get("aliases") or []:
        for part in str(item).split("/"):
            add(part)
    # 只有 series 碎片才过滤“带式压滤机”这类子类泛称；aliases/models 里的词本身是明确线索
    for part in _split_outside_parens(line.get("series", "")):
        add(part, skip_generic=True)
    for item in line.get("models") or []:
        add(str(item))
    return out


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