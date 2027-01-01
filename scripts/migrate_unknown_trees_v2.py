#!/usr/bin/env python3
"""把存量 v1 未知树批量迁移到 schema_version 2（一次性迁移工具）。

迁移规则：
- confirmed -> concluded，safety -> safety_stop；
- suspected/teardown -> blocked_on，从共享判别试验库按关键词选择 1-2 条试验，
  生成 blocked_on.who/what/resume_map 与 discriminators（结果分支取试验库 default_outcomes）；
- 保留原 title/finding/action/needs 与节点结构，不改路径和终点 ID。
用法：python scripts/migrate_unknown_trees_v2.py
"""
from __future__ import annotations

import collections
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
TREES = ROOT / "references" / "unknown-trees"
LIB = ROOT / "references" / "unknown-discriminators.yaml"


class Dumper(yaml.SafeDumper):
    pass


Dumper.add_representer(
    collections.OrderedDict,
    lambda dumper, data: dumper.represent_mapping("tag:yaml.org,2002:map", data.items()),
)


def pick_tests(text: str, oid: str) -> list[str]:
    if oid == "o_need_observation" or "信息不足" in text:
        return ["visual-basic"]
    if re.search(r"报警|诊断代码|代码|故障表|日志|显示屏|不亮|黑屏|显示数值|无法操作|模块|电子|传感器|电极|探头|变送器|控制器|主板", text):
        return ["fault-code-crosscheck"]
    if re.search(r"试剂|标液|校准|标定|耗材", text):
        return ["consumable-check", "sensor-calibration-check"]
    if re.search(r"采样|进样|管路|软管|流通池|吸液|排液|滤网|过滤|水样|取样|柱塞泵|蠕动泵", text):
        return ["sample-path-check"]
    if re.search(r"渗漏|泄漏|漏液|漏水|漏油|漏气|外漏", text):
        return ["leak-trace"]
    if re.search(r"异响|噪声|噪音|振动", text):
        return ["noise-localize"]
    if re.search(r"盘车|卡死|卡阻|卡滞|缠绕", text):
        return ["manual-barring"]
    if re.search(r"电源|供电|保险|接线|缺相|绝缘|绕组|受潮|接触器|热保护|跳闸|电气|电机|电流|整定", text):
        tests = []
        if re.search(r"绝缘|绕组|受潮|电机", text):
            tests.append("insulation-resistance")
        if re.search(r"电源|供电|保险|接线|缺相|电压", text):
            tests.append("wiring-power-check")
        if re.search(r"保护|整定|接触器|热保护|跳闸", text):
            tests.append("protection-setting")
        return tests[:2] or ["wiring-power-check"]
    if re.search(r"性能|流量|扬程|压力|工况|出力|曝气量", text):
        return ["performance-test"]
    if re.search(r"拆检|拆开|拆洗|拆解|磨损|轴承|间隙|密封|隔膜|阀座|O 形圈|更换|吊泵|拆立柱", text):
        return ["disassembly-inspect"]
    if re.search(r"观察|现场确认|补充观察|核实", text):
        return ["visual-basic"]
    return ["disassembly-inspect"]


def migrate_outcome(oid: str, out: dict, lib: dict) -> collections.OrderedDict:
    lvl = str(out.get("level") or "")
    base_title = str(out.get("title") or "")
    finding = str(out.get("finding") or "")
    action = str(out.get("action") or "")
    needs = str(out.get("needs") or "")
    if lvl == "confirmed":
        res = collections.OrderedDict(kind="concluded", title=base_title, finding=finding, action=action)
        if needs:
            res["needs"] = needs
        return res
    if lvl == "safety":
        res = collections.OrderedDict(kind="safety_stop", title=base_title, finding=finding, action=action)
        if needs:
            res["needs"] = needs
        return res
    text = f"{base_title} {finding} {action} {needs}"
    test_ids = pick_tests(text, oid)
    tests = []
    for tid in test_ids:
        meta = (lib.get("tests") or {}).get(tid) or {}
        tests.append((tid, meta))
    resume = collections.OrderedDict()
    discs = []
    whos = []
    names = []
    for tid, meta in tests:
        oc = meta.get("default_outcomes") or {}
        if len(oc) < 2:
            oc = {"异常": f"按 {meta.get('name', tid)} 结果处置", "正常": "结果正常 → 复查其他原因"}
        discs.append(collections.OrderedDict(test=tid, outcomes=collections.OrderedDict(oc.items())))
        names.append(str(meta.get("name") or tid))
        who = str(meta.get("who") or "设备人员")
        if who not in whos:
            whos.append(who)
        for k, v in oc.items():
            key = str(k)
            if key in resume:
                key = f"{key}（{tid}）"
            resume[key] = str(v)
    what = "；".join(names)
    if needs:
        what += "；" + needs[:80]
    return collections.OrderedDict(
        kind="blocked_on",
        title=base_title,
        finding=finding,
        action=action,
        needs=needs or "先完成判别试验并回报结果",
        blocked_on=collections.OrderedDict(
            who="、".join(whos[:2]),
            what=what,
            resume_map=resume,
        ),
        discriminators=discs,
    )


def main() -> int:
    lib = yaml.safe_load(LIB.read_text(encoding="utf-8")) or {}
    changed = 0
    for path in sorted(TREES.glob("*.yaml")):
        tree = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        if int(tree.get("schema_version") or 1) >= 2:
            continue
        tree["schema_version"] = 2
        new_outcomes = collections.OrderedDict()
        for oid, out in (tree.get("outcomes") or {}).items():
            new_outcomes[oid] = migrate_outcome(oid, out, lib)
        tree["outcomes"] = new_outcomes
        path.write_text(yaml.dump(tree, Dumper=Dumper, allow_unicode=True, sort_keys=False, width=110), encoding="utf-8", newline="\n")
        changed += 1
    print(f"migrated trees: {changed}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
