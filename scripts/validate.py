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
4. safety 每条引用 CJJ 60 条文：clause 在摘录中，quote 逐字出自该条（去空白后子串）；
5. 来源分层：references/provenance.yaml 必须覆盖全部手册摘录与案例文件（一一对应，无缺无多），
   每条写明 source_tier / verified_at / source_url（无链接时写 no_url_reason）/ note；fault 里的
   manual/case 来源必须能在 provenance 中找到对应条目；
6. catalog 一致性：条目登记、applies_to 与 line 对应。

用法：
  python scripts/validate.py                  # 全量校验（提交前 / CI）
  python scripts/validate.py --series <id>    # 只校验某个 active 系列（施工中增量自检）
  python scripts/validate.py --category <id>  # 只校验某个大类下已收录条目
退出码 0 = 全部通过；1 = 有错误。
"""
from __future__ import annotations

import argparse
import re
import sys
from datetime import date
from pathlib import Path

import yaml

from catalog import CATALOG, entry_index, find_line, iter_lines, iter_types, load_catalog
from provenance import PATH as PROVENANCE_PATH, TIER_LABELS, load as load_provenance

ROOT = Path(__file__).resolve().parent.parent
FAULTS = ROOT / "references" / "faults"
MANUALS = ROOT / "references" / "manuals"
CASES = ROOT / "references" / "cases"
EXCERPTS = ROOT / "references" / "standards" / "cjj60-excerpts.txt"

REQUIRED = ["id", "equipment", "applies_to", "title", "phenomenon", "triage", "causes", "safety"]
PRIOR = {"high", "medium", "low"}
SRC_TYPES = {"manual", "regulation", "case", "experience"}
OPTION_TARGETS = ("then", "conclude", "see", "other")

# 案例来源防回归（2026-12-29 证据可套用性审计 P2）：
# 1) 所有 case 来源必须写 note 说明借用边界；
# 2) 三类历史高发错配条目按“案例原文必须出现的语义词”做轻量闸门，防止再次只凭零件名/原因代码硬挂。
CASE_NOTE_HINTS = (
    "不套", "不支撑", "不适用", "不借", "不计", "不新增", "不确认", "不写", "不能",
    "仅作", "边界", "低置信", "弱旁证", "不证明", "不等同",
)
ZTURBO_B_TROUBLESHOOT_ENTRIES = {
    "centrifugal-blower-zturbo-b-discharge-pressure-overlimit",
    "centrifugal-blower-zturbo-b-discharge-temp-overlimit",
    "centrifugal-blower-zturbo-b-inlet-temp-overlimit",
    "centrifugal-blower-zturbo-b-motor-temp-overlimit",
    "centrifugal-blower-zturbo-b-start-timeout",
    "centrifugal-blower-zturbo-b-speed-abnormal",
    "centrifugal-blower-zturbo-b-vfd-alarm",
    "centrifugal-blower-zturbo-b-vfd-current-overlimit",
    "centrifugal-blower-zturbo-b-vfd-temp-overlimit",
    "centrifugal-blower-zturbo-b-vibration-sensor-fault",
}
ZTURBO_B_CASE_TERMS = ("离心", "气悬浮", "磁悬浮", "高速电机", "永磁电机", "ZTURBO")
HEATER_CAUSE_TERMS = {
    "c1": ("接线", "短路", "绝缘", "松动"),
    "c2": ("热继电器", "热保护", "整定", "加热器", "启动器"),
    "c3": ("螺旋桨", "叶轮", "杂物", "缠绕", "卡阻", "堵塞"),
    "c4": ("控制柜", "过热", "温升", "散热", "通风"),
    "c5": ("轴承",),
}
MARTIN_SPILLAGE_TERMS = ("撒料", "落料", "漏料", "溢料")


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


def check_source(s, excerpts, manuals, errs: list[str], where: str,
                 entry_id: str | None = None, cause_id: str | None = None,
                 provenance: dict | None = None) -> None:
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
        if provenance is not None:
            entry = (provenance.get("manuals") or {}).get(str(doc))
            if not isinstance(entry, dict):
                errs.append(f"{where}: 手册 {doc} 未在 references/provenance.yaml 登记来源层级")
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
        cnote = str(s.get("note") or "")
        if not cnote.strip():
            errs.append(f"{where}: case 来源必须有 note 写明借用边界")
        elif not any(h in cnote for h in CASE_NOTE_HINTS):
            errs.append(f"{where}: case note 未写明限制/借用边界（如不套数值、仅作弱旁证、不支撑某分支）")
        cid = s.get("case_id")
        if cid:
            p = CASES / f"{cid}.md"
            if not p.exists():
                errs.append(f"{where}: 案例摘录 references/cases/{cid}.md 不存在")
            else:
                if provenance is not None:
                    entry = (provenance.get("cases") or {}).get(str(cid))
                    if not isinstance(entry, dict):
                        errs.append(f"{where}: 案例 {cid} 未在 references/provenance.yaml 登记来源层级")
                ctext = p.read_text(encoding="utf-8")
                if norm(quote) not in norm(ctext):
                    errs.append(f"{where}: quote 与案例摘录 {cid} 对不上（需逐字抄录）")
                # 防回归闸门：按案例原文语义词校验，而不是只凭零件名/原因代码
                if entry_id in ZTURBO_B_TROUBLESHOOT_ENTRIES:
                    if not any(t in ctext for t in ZTURBO_B_CASE_TERMS):
                        errs.append(
                            f"{where}: ZTURBO B 排故点清单条目只接受含离心/气悬浮/磁悬浮/高速电机语境的案例，"
                            f"{cid} 原文无对应证据"
                        )
                if entry_id == "surface-aerator-aqua-jet-heater-trips":
                    terms = HEATER_CAUSE_TERMS.get(str(cause_id))
                    if terms and not any(t in ctext for t in terms):
                        errs.append(
                            f"{where}: Aqua-Jet 加热器跳闸条目 {cause_id} 需案例原文含 {'/'.join(terms)} 对应证据，"
                            f"{cid} 原文无对应语义"
                        )
                if entry_id == "belt-conveyor-martin-lumps-spillage":
                    if not any(t in ctext for t in MARTIN_SPILLAGE_TERMS):
                        errs.append(
                            f"{where}: Martin 撒料条目需案例原文提到撒料/落料/漏料/溢料，{cid} 原文无对应现象"
                        )
    elif st == "experience":
        if not s.get("url"):
            errs.append(f"{where}: experience 来源缺 url")


def check_fault(p: Path, data, all_ids: set[str], excerpts, manuals,
                provenance: dict | None = None) -> list[str]:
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
            check_source(s, excerpts, manuals, errs, f"causes[{i}]({cid}).sources[{j}]",
                         entry_id=str(data.get("id")), cause_id=str(cid), provenance=provenance)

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


def check_catalog(loaded: dict[str, tuple[Path, dict]]) -> list[str]:
    """校验 references/catalog.yaml 与 faults/*.yaml 的对应关系。"""
    errs: list[str] = []
    if not CATALOG.exists():
        return ["references/catalog.yaml 不存在"]
    try:
        cat = load_catalog()
    except Exception as e:  # noqa: BLE001
        return [f"catalog.yaml 解析失败: {e}"]

    cat_ids, type_ids, line_ids = set(), set(), set()
    seen_entries: dict[str, str] = {}

    for c in cat.get("categories", []) or []:
        cid = c.get("id")
        if not cid or cid in cat_ids:
            errs.append(f"catalog 大类 id 缺失或重复: {cid!r}")
        cat_ids.add(str(cid))
        for k in ("name", "aka"):
            if not c.get(k):
                errs.append(f"catalog 大类 {cid} 缺 {k}")
        for t in c.get("types", []) or []:
            tid = t.get("id")
            if not tid or tid in type_ids:
                errs.append(f"catalog 子类 id 缺失或重复: {tid!r}")
            type_ids.add(str(tid))
            st = t.get("status")
            if st not in ("active", "planned"):
                errs.append(f"catalog 子类 {tid} status 必须是 active/planned，实际 {st!r}")
            for k in ("name", "aka", "traits", "typical_locations"):
                if not t.get(k):
                    errs.append(f"catalog 子类 {tid} 缺 {k}")
            lines = t.get("lines", []) or []
            if st == "active" and not lines:
                errs.append(f"catalog 子类 {tid} 标 active 但没有系列")
            for line in lines:
                lid = line.get("id")
                if not lid or lid in line_ids:
                    errs.append(f"catalog 系列 id 缺失或重复: {lid!r}")
                line_ids.add(str(lid))
                lst = line.get("status")
                if lst not in ("active", "planned"):
                    errs.append(f"catalog 系列 {lid} status 必须是 active/planned，实际 {lst!r}")
                entries = [str(x) for x in (line.get("entries") or [])]
                if lst == "active":
                    for k in ("brand", "series", "models", "manual"):
                        if not line.get(k):
                            errs.append(f"catalog 系列 {lid} 缺 {k}")
                    if not entries:
                        errs.append(f"catalog 系列 {lid} 标 active 但没有 entries")
                elif entries:
                    errs.append(f"catalog 系列 {lid} 标 planned 却列了 entries")
                if line.get("manual"):
                    mp = MANUALS / f"{line['manual']}.md"
                    if not mp.exists():
                        errs.append(f"catalog 系列 {lid} 的手册摘录 references/manuals/{line['manual']}.md 不存在")
                for e in entries:
                    if e in seen_entries:
                        errs.append(f"catalog 条目 {e} 重复挂在 {seen_entries[e]} 和 {lid}")
                    seen_entries[e] = str(lid)
                    if e not in loaded:
                        errs.append(f"catalog 系列 {lid} 引用了不存在的条目 {e}")
                        continue
                    data = loaded[e][1]
                    at = data.get("applies_to") or {}
                    if at.get("brand") != line.get("brand"):
                        errs.append(f"{e}: applies_to.brand({at.get('brand')}) 与 catalog 系列 {lid} 的 brand({line.get('brand')}) 不一致")
                    if at.get("series") != line.get("series"):
                        errs.append(f"{e}: applies_to.series({at.get('series')}) 与 catalog 系列 {lid} 的 series({line.get('series')}) 不一致")
                    if list(at.get("models") or []) != list(line.get("models") or []):
                        errs.append(f"{e}: applies_to.models 与 catalog 系列 {lid} 的 models 不一致")

    for eid in loaded:
        if eid not in seen_entries:
            errs.append(f"条目 {eid} 没有登记进 references/catalog.yaml（每个条目必须挂在一条 active 系列下）")

    # 别称不要在不同子类/系列间重复（避免定位互相抢）
    token_owner: dict[str, str] = {}
    for c, t in iter_types(cat):
        for kw in (t.get("aka") or []):
            k = norm(kw).lower()
            if k in token_owner and token_owner[k] != t.get("id"):
                errs.append(f"catalog 别称 {kw!r} 同时属于 {token_owner[k]} 和 {t.get('id')}")
            token_owner[k] = str(t.get("id"))

    return errs


def check_provenance(data) -> list[str]:
    """校验 references/provenance.yaml 的覆盖面与字段完整性。"""
    errs: list[str] = []
    if not isinstance(data, dict):
        return ["provenance.yaml 顶层不是 mapping"]
    if data.get("schema_version") != 1:
        errs.append(f"provenance.schema_version 应为 1，实际为 {data.get('schema_version')!r}")
    for kind, folder in (("manuals", MANUALS), ("cases", CASES)):
        entries = data.get(kind)
        if not isinstance(entries, dict):
            errs.append(f"provenance.{kind} 缺失或不是 mapping")
            continue
        files = {p.stem for p in folder.glob("*.md")}
        keys = set(entries)
        for k in sorted(files - keys):
            errs.append(f"provenance.{kind} 缺少 {k}（{folder.name}/{k}.md 未登记来源层级）")
        for k in sorted(keys - files):
            errs.append(f"provenance.{kind} 多出 {k}（{folder.name}/{k}.md 不存在）")
        for k in sorted(keys & files):
            v = entries[k]
            if not isinstance(v, dict):
                errs.append(f"provenance.{kind}.{k} 不是 mapping")
                continue
            tier = v.get("source_tier")
            if tier not in TIER_LABELS:
                errs.append(f"provenance.{kind}.{k}: source_tier={tier!r} 不在约定枚举内")
            elif kind == "manuals" and tier not in {"official_pdf", "official_web", "third_party_copy"}:
                errs.append(f"provenance.manuals.{k}: 手册层级只能用 official_pdf / official_web / third_party_copy，实际为 {tier!r}")
            va = v.get("verified_at")
            ok_date = False
            if isinstance(va, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", va):
                try:
                    date.fromisoformat(va)
                    ok_date = True
                except ValueError:
                    ok_date = False
            if not ok_date:
                errs.append(f"provenance.{kind}.{k}: verified_at 应为 YYYY-MM-DD 日期，实际为 {va!r}")
            url = v.get("source_url")
            if url:
                if not isinstance(url, str) or not url.startswith(("http://", "https://")):
                    errs.append(f"provenance.{kind}.{k}: source_url 不是 http(s) URL: {url!r}")
            elif not str(v.get("no_url_reason") or "").strip():
                errs.append(f"provenance.{kind}.{k}: 缺 source_url（无链接时必须写 no_url_reason）")
            if not str(v.get("note") or "").strip():
                errs.append(f"provenance.{kind}.{k}: 缺 note（来源性质说明）")
            extra = v.get("extra_urls")
            if extra is not None and (not isinstance(extra, list) or not all(
                    isinstance(u, str) and u.startswith(("http://", "https://")) for u in extra)):
                errs.append(f"provenance.{kind}.{k}: extra_urls 必须是 http(s) URL 列表")
    return errs


def check_cascade(excerpts, provenance: dict | None) -> tuple[list[str], int]:
    """校验 references/cascade.yaml：只允许 active 有源模式，不留下 draft。"""
    errs: list[str] = []
    path = ROOT / "references" / "cascade.yaml"
    if not path.exists():
        return ["references/cascade.yaml 不存在"], 0
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        return [f"读取/解析失败: {e}"], 0
    if not isinstance(data, dict):
        return ["顶层不是 mapping"], 0
    if data.get("schema_version") != 1:
        errs.append(f"schema_version 应为 1，实际为 {data.get('schema_version')!r}")
    pats = data.get("patterns")
    if not isinstance(pats, list) or not pats:
        return errs + ["patterns 必须是非空列表"], 0
    try:
        from unknown_diagnose import FORBIDDEN_BRANDS
    except Exception:  # noqa: BLE001
        FORBIDDEN_BRANDS = ["Sulzer", "Flygt", "KSB", "Grundfos", "ABS"]
    seen: set[str] = set()
    for i, p in enumerate(pats):
        where = f"patterns[{i}]"
        if not isinstance(p, dict):
            errs.append(f"{where}: 不是 mapping")
            continue
        pid = str(p.get("id") or "")
        where = f"{where}({pid or '无id'})"
        if not re.fullmatch(r"cascade-\d{3}", pid):
            errs.append(f"{where}: id 必须形如 cascade-001")
        elif pid in seen:
            errs.append(f"{where}: id 重复")
        seen.add(pid)
        for k in ("name", "trigger", "effect", "mechanism", "observable"):
            if not str(p.get(k) or "").strip():
                errs.append(f"{where}: 缺 {k}")
        if p.get("status") != "active":
            errs.append(f"{where}: status 只能为 active（draft/未挂源模式不得随仓库发布，实际 {p.get('status')!r}）")
        if p.get("direction") not in {"downstream", "upstream", "parallel"}:
            errs.append(f"{where}: direction 必须是 downstream/upstream/parallel 之一")
        if p.get("severity_hint") not in {"high", "medium", "low"}:
            errs.append(f"{where}: severity_hint 必须是 high/medium/low 之一")
        tier = p.get("source_tier")
        if tier not in TIER_LABELS or tier == "pending":
            errs.append(f"{where}: source_tier={tier!r} 不在来源分层枚举内（active 不得为 pending）")
        mech = str(p.get("mechanism") or "")
        if re.search(r"\d", mech):
            errs.append(f"{where}: mechanism 不得含数值/阈值: {mech[:60]}")
        low = mech.lower()
        for brand in FORBIDDEN_BRANDS:
            if brand.lower() in low:
                errs.append(f"{where}: mechanism 不得含品牌/系列名 {brand!r}")
                break

        sources = p.get("sources")
        if not isinstance(sources, list) or not sources:
            errs.append(f"{where}: active 模式必须至少有一条可溯源原文（sources 非空）")
        else:
            for j, s in enumerate(sources):
                sw = f"{where}.sources[{j}]"
                if not isinstance(s, dict):
                    errs.append(f"{sw}: 不是 mapping")
                    continue
                st = s.get("type")
                quote = str(s.get("quote") or "")
                if st not in {"regulation", "case"}:
                    errs.append(f"{sw}: type 必须是 regulation/case 之一（本仓库只认本地可核原文），实际 {st!r}")
                    continue
                if not quote.strip():
                    errs.append(f"{sw}: 缺 quote")
                    continue
                if st == "regulation":
                    clause = str(s.get("clause") or "")
                    base = excerpt_base(clause, excerpts)
                    if not str(s.get("standard") or "").strip():
                        errs.append(f"{sw}: regulation 来源缺 standard")
                    if base is None:
                        errs.append(f"{sw}: 条文 {clause!r} 不在 CJJ 60 摘录中")
                    elif norm(quote) not in excerpts[base]:
                        errs.append(f"{sw}: quote 与 {clause} 原文对不上（需逐字抄录）")
                else:
                    cid = str(s.get("case_id") or "")
                    cnote = str(s.get("note") or "")
                    if not cid:
                        errs.append(f"{sw}: case 来源缺 case_id")
                    if not cnote.strip():
                        errs.append(f"{sw}: case 来源必须有 note 写明借用边界")
                    elif not any(h in cnote for h in CASE_NOTE_HINTS):
                        errs.append(f"{sw}: case note 未写明限制/借用边界（如不套数值、仅作弱旁证）")
                    if cid:
                        cp = CASES / f"{cid}.md"
                        if not cp.exists():
                            errs.append(f"{sw}: 案例摘录 references/cases/{cid}.md 不存在")
                        else:
                            if norm(quote) not in norm(cp.read_text(encoding="utf-8")):
                                errs.append(f"{sw}: quote 与案例摘录 {cid} 对不上（需逐字抄录）")
                            if provenance is not None:
                                entry = (provenance.get("cases") or {}).get(cid)
                                if not isinstance(entry, dict):
                                    errs.append(f"{sw}: 案例 {cid} 未在 references/provenance.yaml 登记来源层级")

        cues = p.get("cues")
        if not isinstance(cues, list) or len(cues) < 2:
            errs.append(f"{where}: cues 至少要有 2 组（每组 any 为关键词列表）")
        else:
            for j, g in enumerate(cues):
                if not isinstance(g, dict) or not isinstance(g.get("any"), list) or not g["any"]:
                    errs.append(f"{where}.cues[{j}] 必须形如 {{any: [关键词, ...]}} 且非空")
                elif not all(isinstance(x, str) and x.strip() for x in g["any"]):
                    errs.append(f"{where}.cues[{j}].any 每项必须是非空字符串")
    return errs, len(pats)


def select_entries(args) -> tuple[list[str] | None, str]:
    """按 --series / --category 返回要校验的条目 id；无筛选返回 None。"""
    if not args.series and not args.category:
        return None, ""
    cat = load_catalog()
    if args.series:
        hit = find_line(cat, args.series)
        if not hit:
            raise ValueError(f"catalog 找不到系列 {args.series}")
        _, _, line = hit
        entries = [str(x) for x in (line.get("entries") or [])]
        if not entries:
            raise ValueError(f"系列 {args.series} 没有 entries（status={line.get('status')}）")
        return entries, f"series={args.series}"

    cats = [c for c in (cat.get("categories") or []) if c.get("id") == args.category]
    if not cats:
        raise ValueError(f"catalog 找不到大类 {args.category}")
    entries: list[str] = []
    for t in cats[0].get("types") or []:
        for line in t.get("lines") or []:
            entries.extend(str(x) for x in (line.get("entries") or []))
    if not entries:
        raise ValueError(f"大类 {args.category} 下没有已收录条目")
    return entries, f"category={args.category}"


def main() -> int:
    parser = argparse.ArgumentParser(description="校验 faults/*.yaml 与 catalog")
    parser.add_argument("--series", help="只校验指定 line id 的条目（施工中增量自检用）")
    parser.add_argument("--category", help="只校验指定大类 id 下已收录条目（施工中增量自检用）")
    args = parser.parse_args()

    excerpts = load_excerpts()
    manuals = ManualCache()
    try:
        provenance = load_provenance()
    except Exception as e:  # noqa: BLE001
        print(f"[FAIL] references/provenance.yaml\n   - 读取/解析失败: {e}")
        return 1
    prov_errs = check_provenance(provenance)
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

    try:
        selected, label = select_entries(args)
    except ValueError as e:
        print(f"[FAIL] {e}")
        return 1

    if selected is None:
        targets = list(loaded.items())
        scope = ""
    else:
        missing = [e for e in selected if e not in loaded]
        if missing:
            print(f"[FAIL] 筛选 {label} 引用了不存在的条目: {missing}")
            return 1
        targets = [(e, loaded[e]) for e in selected]
        scope = f"（筛选 {label}）"

    bad = 0
    for stem, (p, data) in targets:
        errs = check_fault(p, data, all_ids, excerpts, manuals, provenance=provenance)
        if errs:
            bad += 1
            print(f"[FAIL] {p.name}")
            for e in errs:
                print(f"   - {e}")
        else:
            print(f"[ OK ] {p.name}")

    cat_errs = check_catalog(loaded)
    fault_bad = bad
    if cat_errs:
        print("[FAIL] references/catalog.yaml")
        for e in cat_errs:
            print(f"   - {e}")
    else:
        print("[ OK ] references/catalog.yaml")
    if prov_errs:
        print("[FAIL] references/provenance.yaml")
        for e in prov_errs:
            print(f"   - {e}")
    else:
        print("[ OK ] references/provenance.yaml")
    cascade_errs, cascade_count = check_cascade(excerpts, provenance)
    if cascade_errs:
        print("[FAIL] references/cascade.yaml")
        for e in cascade_errs:
            print(f"   - {e}")
    else:
        print(f"[ OK ] references/cascade.yaml（{cascade_count} 条 active，均有原文出处）")

    print(f"\n故障条目 {len(targets)} 条{scope}：通过 {len(targets) - fault_bad} 条，失败 {fault_bad} 条；"
          f"目录校验：{'失败' if cat_errs else '通过'}；来源分层校验：{'失败' if prov_errs else '通过'}；"
          f"连锁层校验：{'失败' if cascade_errs else '通过'}")
    return 1 if (bad or cat_errs or prov_errs or cascade_errs) else 0


if __name__ == "__main__":
    sys.exit(main())