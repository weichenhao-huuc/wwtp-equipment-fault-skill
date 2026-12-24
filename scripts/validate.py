#!/usr/bin/env python3
"""校验 references/faults/*.yaml：结构、追问树完整性、引文溯源。

规则：
1. 必填字段齐全，id 与文件名一致；applies_to 写明品牌/系列/型号；prior 只能是 high/medium/low；
2. triage 是追问树：节点 id 唯一，每个选项只能落到 then / conclude / see / other 之一；
   then 指向本条目存在的节点，conclude 引用本条目 causes 的 id，see 指向存在的条目；
   所有节点必须能从第一问沿 then 走到；每个 cause 至少被一个 conclude 引用；
3. sources 按类型分别校验：
   - manual：doc 对应 references/manuals/<doc>.md，quote 逐字出自该文件（去空白后子串）
   - regulation：clause 在 references/standards/cjj60-excerpts.txt 中，quote 逐字出自该条
   - case：case_id 对应 references/cases/<case_id>.md，quote 逐字出自该文件（去空白后子串）；
     同时写题录 title / author / year / venue
   - experience：必须写 url，quote 非空
4. safety 每条引用 CJJ 60 条文：clause 在摘录中，quote 逐字出自该条（去空白后子串）。

用法：python scripts/validate.py
退出码 0 = 全部通过；1 = 有错误。
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
FAULTS = ROOT / "references" / "faults"
MANUALS = ROOT / "references" / "manuals"
CASES = ROOT / "references" / "cases"
EXCERPTS = ROOT / "references" / "standards" / "cjj60-excerpts.txt"

REQUIRED = ["id", "equipment", "applies_to", "title", "phenomenon", "triage", "causes", "safety"]
PRIOR = {"high", "medium", "low"}
SRC_TYPES = {"manual", "regulation", "case", "experience"}
OPTION_TARGETS = ("then", "conclude", "see", "other")


def norm(s: str) -> str:
    return re.sub(r"\s+", "", str(s))


def load_excerpts() -> dict[str, str]:
    text = EXCERPTS.read_text(encoding="utf-8")
    out: dict[str, str] = {}
    cur, buf = None, []
    for line in text.splitlines():
        if line.startswith("#"):
            continue
        m = re.fullmatch(r"\[(.+?)\]", line.strip())
        if m:
            if cur:
                out[cur] = norm("".join(buf))
            cur, buf = m.group(1), []
        elif cur is not None:
            buf.append(line.strip())
    if cur:
        out[cur] = norm("".join(buf))
    return out


def excerpt_base(clause: str, excerpts: dict[str, str]) -> str | None:
    """clause 可以是 3.2.6-3 这种子项写法，返回对应基础条文 key。"""
    b = str(clause).strip()
    if b in excerpts:
        return b
    if "-" in b and b.rsplit("-", 1)[0] in excerpts:
        return b.rsplit("-", 1)[0]
    return None


class ManualCache:
    def __init__(self) -> None:
        self._d: dict[str, str | None] = {}

    def get(self, doc: str) -> str | None:
        if doc not in self._d:
            p = MANUALS / f"{doc}.md"
            self._d[doc] = norm(p.read_text(encoding="utf-8")) if p.exists() else None
        return self._d[doc]


def check_source(s, excerpts, manuals, errs: list[str], where: str) -> None:
    if not isinstance(s, dict):
        errs.append(f"{where}: 不是映射")
        return
    st = s.get("type")
    if st not in SRC_TYPES:
        errs.append(f"{where}: type 必须是 {sorted(SRC_TYPES)} 之一，实际 {st!r}")
        return
    quote = s.get("quote")
    if not quote:
        errs.append(f"{where}: 缺 quote")
        return
    if st == "manual":
        doc, section = s.get("doc"), s.get("section")
        if not doc or not section:
            errs.append(f"{where}: manual 来源必须有 doc 和 section")
            return
        txt = manuals.get(str(doc))
        if txt is None:
            errs.append(f"{where}: 手册摘录 references/manuals/{doc}.md 不存在")
        elif norm(quote) not in txt:
            errs.append(f"{where}: quote 与手册 {doc} 摘录对不上（需逐字抄录）")
    elif st == "regulation":
        clause = str(s.get("clause") or "")
        base = excerpt_base(clause, excerpts)
        if base is None:
            errs.append(f"{where}: 条文 {clause!r} 不在 CJJ 60 摘录中")
        elif norm(quote) not in excerpts[base]:
            errs.append(f"{where}: quote 与 {clause} 原文对不上（需逐字抄录）")
    elif st == "case":
        for k in ("case_id", "title", "author", "year", "venue"):
            if not s.get(k):
                errs.append(f"{where}: case 来源缺字段 {k}")
        cid = s.get("case_id")
        if cid:
            p = CASES / f"{cid}.md"
            if not p.exists():
                errs.append(f"{where}: 案例摘录 references/cases/{cid}.md 不存在")
            elif norm(quote) not in norm(p.read_text(encoding="utf-8")):
                errs.append(f"{where}: quote 与案例摘录 {cid} 对不上（需逐字抄录）")
    elif st == "experience":
        if not s.get("url"):
            errs.append(f"{where}: experience 来源缺 url")


def check_fault(p: Path, data, all_ids: set[str], excerpts, manuals) -> list[str]:
    errs: list[str] = []
    fname = p.name

    for k in REQUIRED:
        if k not in data or data[k] in (None, "", []):
            errs.append(f"缺字段或为空: {k}")
    if data.get("id") != p.stem:
        errs.append(f"id({data.get('id')}) 与文件名({p.stem})不一致")

    at = data.get("applies_to")
    if not isinstance(at, dict) or not at.get("brand") or not at.get("series") or not at.get("models"):
        errs.append("applies_to 需写明 brand / series / models")

    ph = data.get("phenomenon")
    if not isinstance(ph, list) or not all(isinstance(x, str) and x.strip() for x in ph):
        errs.append("phenomenon 必须是非空字符串列表")

    # ---- causes ----
    causes = data.get("causes") or []
    cause_ids: set[str] = set()
    for i, c in enumerate(causes):
        if not isinstance(c, dict):
            errs.append(f"causes[{i}] 不是映射")
            continue
        cid = c.get("id")
        if not cid or cid in cause_ids:
            errs.append(f"causes[{i}] id 缺失或重复: {cid!r}")
        cause_ids.add(str(cid))
        for k in ("cause", "prior", "confirm", "fix", "sources"):
            if not c.get(k):
                errs.append(f"causes[{i}]({cid}) 缺 {k}")
        if c.get("prior") not in PRIOR:
            errs.append(f"causes[{i}]({cid}) prior({c.get('prior')}) 不是 high/medium/low")
        for j, s in enumerate(c.get("sources") or []):
            check_source(s, excerpts, manuals, errs, f"causes[{i}]({cid}).sources[{j}]")

    # ---- triage ----
    nodes = data.get("triage") or []
    node_map: dict[str, dict] = {}
    for i, n in enumerate(nodes):
        if not isinstance(n, dict) or not n.get("id"):
            errs.append(f"triage[{i}] 缺 id")
            continue
        nid = str(n["id"])
        if nid in node_map:
            errs.append(f"triage 节点 id 重复: {nid}")
        node_map[nid] = n
    concluded: set[str] = set()
    for nid, n in node_map.items():
        if not n.get("ask") or not n.get("why"):
            errs.append(f"triage[{nid}] 需有 ask 和 why")
        opts = n.get("options")
        if not isinstance(opts, list) or len(opts) < 2:
            errs.append(f"triage[{nid}] 至少要有 2 个选项")
            continue
        keys: set[str] = set()
        for j, o in enumerate(opts):
            if not isinstance(o, dict) or not o.get("key") or not o.get("text"):
                errs.append(f"triage[{nid}].options[{j}] 需有 key 和 text")
                continue
            k = str(o["key"])
            if k in keys:
                errs.append(f"triage[{nid}] 选项 key 重复: {k}")
            keys.add(k)
            kinds = [x for x in OPTION_TARGETS if o.get(x) not in (None, "", [])]
            if len(kinds) != 1:
                errs.append(f"triage[{nid}].{k} 必须且只能有 then/conclude/see/other 之一")
                continue
            kind = kinds[0]
            if kind == "then" and str(o["then"]) not in node_map:
                errs.append(f"triage[{nid}].{k} then 指向不存在的节点 {o['then']}")
            elif kind == "conclude":
                if not isinstance(o["conclude"], list) or not o["conclude"]:
                    errs.append(f"triage[{nid}].{k} conclude 必须是非空列表")
                else:
                    for cid in o["conclude"]:
                        if str(cid) not in cause_ids:
                            errs.append(f"triage[{nid}].{k} conclude 引用了不存在的 cause {cid}")
                        concluded.add(str(cid))
            elif kind == "see" and str(o["see"]) not in all_ids:
                errs.append(f"triage[{nid}].{k} see 指向不存在的条目 {o['see']}")

    if nodes:
        # 可达性：从第一问出发，只沿 then 走
        first = str(nodes[0].get("id"))
        seen, stack = set(), [first]
        while stack:
            nid = stack.pop()
            if nid in seen or nid not in node_map:
                continue
            seen.add(nid)
            for o in node_map[nid].get("options") or []:
                if isinstance(o, dict) and o.get("then"):
                    stack.append(str(o["then"]))
        unreachable = set(node_map) - seen
        if unreachable:
            errs.append(f"triage 有走不到的节点: {sorted(unreachable)}")
        missing = cause_ids - concluded
        if missing:
            errs.append(f"causes 未被任何 conclude 引用: {sorted(missing)}")

    # ---- safety ----
    safety = data.get("safety") or []
    if not isinstance(safety, list) or not safety:
        errs.append("safety 必须是非空列表")
    else:
        for i, s in enumerate(safety):
            if not isinstance(s, dict) or not s.get("clause") or not s.get("quote"):
                errs.append(f"safety[{i}] 需有 clause 和 quote")
                continue
            base = excerpt_base(str(s["clause"]), excerpts)
            if base is None:
                errs.append(f"safety[{i}] 条文 {s['clause']} 不在 CJJ 60 摘录中")
            elif norm(s["quote"]) not in excerpts[base]:
                errs.append(f"safety[{i}] quote 与 {s['clause']} 原文对不上")
            if not s.get("note"):
                errs.append(f"safety[{i}] 缺 note")

    return [f"{fname}: {e}" for e in errs]


def main() -> int:
    excerpts = load_excerpts()
    manuals = ManualCache()
    files = sorted(FAULTS.glob("*.yaml"))
    if not files:
        print("没有找到 references/faults/*.yaml")
        return 1

    loaded: dict[str, tuple[Path, dict]] = {}
    for p in files:
        try:
            data = yaml.safe_load(p.read_text(encoding="utf-8"))
        except Exception as e:  # noqa: BLE001
            print(f"[FAIL] {p.name}\n   - YAML 解析失败: {e}")
            return 1
        if isinstance(data, dict):
            loaded[p.stem] = (p, data)
    all_ids = set(loaded)

    bad = 0
    for stem, (p, data) in loaded.items():
        errs = check_fault(p, data, all_ids, excerpts, manuals)
        if errs:
            bad += 1
            print(f"[FAIL] {p.name}")
            for e in errs:
                print(f"   - {e}")
        else:
            print(f"[ OK ] {p.name}")
    print(f"\n共 {len(files)} 条，通过 {len(files) - bad} 条，失败 {bad} 条")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())