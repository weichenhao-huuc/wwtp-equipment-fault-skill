#!/usr/bin/env python3
"""校验 references/faults/*.yaml 的结构与引文溯源。

规则：
1. 必填字段齐全，id 与文件名一致；
2. prior 只能是 high / medium / low；
3. 每条 cause / checklist / triage 的 basis 必须能在 standards 摘录里找到对应条文；
4. sources 里每条 quote 必须逐字出自摘录中同一 clause 的原文（去掉空白后比对）。

用法：python scripts/validate.py
退出码 0 = 全部通过；1 = 有错误。
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
EXCERPTS = ROOT / "references" / "standards" / "cjj60-excerpts.txt"
FAULTS = ROOT / "references" / "faults"

REQUIRED = [
    "id", "equipment", "unit", "title", "phenomenon", "triage",
    "causes", "checklist", "safety", "prevention", "sources",
]
PRIOR = {"high", "medium", "low"}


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


def clause_ok(basis, excerpts: dict[str, str]) -> bool:
    if basis is None:
        return False
    b = str(basis).strip()
    if b in excerpts:
        return True
    return "-" in b and b.rsplit("-", 1)[0] in excerpts


def check_file(p: Path, excerpts: dict[str, str]) -> list[str]:
    errs: list[str] = []
    try:
        data = yaml.safe_load(p.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        return [f"YAML 解析失败: {e}"]
    if not isinstance(data, dict):
        return ["顶层不是映射"]

    for k in REQUIRED:
        if k not in data or data[k] in (None, "", []):
            errs.append(f"缺字段或为空: {k}")
    if data.get("id") != p.stem:
        errs.append(f"id({data.get('id')}) 与文件名({p.stem})不一致")

    for i, t in enumerate(data.get("triage") or []):
        if not isinstance(t, dict) or not t.get("ask") or not t.get("why"):
            errs.append(f"triage[{i}] 需同时有 ask 和 why")
        elif not clause_ok(t.get("basis"), excerpts):
            errs.append(f"triage[{i}] 的 basis({t.get('basis')}) 不在摘录中")

    for i, c in enumerate(data.get("causes") or []):
        if not isinstance(c, dict):
            errs.append(f"causes[{i}] 不是映射")
            continue
        for k in ("cause", "prior", "test", "basis"):
            if not c.get(k):
                errs.append(f"causes[{i}] 缺 {k}")
        if c.get("prior") not in PRIOR:
            errs.append(f"causes[{i}] prior({c.get('prior')}) 不是 high/medium/low")
        if c.get("basis") and not clause_ok(c.get("basis"), excerpts):
            errs.append(f"causes[{i}] 的 basis({c.get('basis')}) 不在摘录中")

    for i, s in enumerate(data.get("checklist") or []):
        if not isinstance(s, dict) or not s.get("step"):
            errs.append(f"checklist[{i}] 缺 step")
        elif not clause_ok(s.get("basis"), excerpts):
            errs.append(f"checklist[{i}] 的 basis({s.get('basis')}) 不在摘录中")

    for i, s in enumerate(data.get("sources") or []):
        if not isinstance(s, dict):
            errs.append(f"sources[{i}] 不是映射")
            continue
        std, clause, quote = s.get("standard"), str(s.get("clause")), s.get("quote")
        if not (std and clause and quote):
            errs.append(f"sources[{i}] 缺 standard/clause/quote")
            continue
        if std != "CJJ 60-2011":
            errs.append(f"sources[{i}] 暂只支持 CJJ 60-2011，实际 {std}")
            continue
        if clause not in excerpts:
            errs.append(f"sources[{i}] 条文 {clause} 不在摘录中")
        elif norm(quote) not in excerpts[clause]:
            errs.append(f"sources[{i}] 引文与 {clause} 原文对不上（需逐字抄录）")
    return errs


def main() -> int:
    excerpts = load_excerpts()
    files = sorted(FAULTS.glob("*.yaml"))
    if not files:
        print("没有找到 references/faults/*.yaml")
        return 1
    bad = 0
    for p in files:
        errs = check_file(p, excerpts)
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