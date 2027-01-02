#!/usr/bin/env python3
"""零模型追问树执行器：按 references/faults/<id>.yaml 的 triage 一步步走。

追问树是写死在 YAML 里的：节点 = 一个问题 + 若干选项；
每个选项只能落到四种结果之一：
  then     -> 跳到下一个问题节点
  conclude -> 落到原因（causes 里的 id）
  see      -> 转去另一条故障条目
  other    -> 表 6 已列原因全部排除时的说明

用法：
    python scripts/triage.py <fault_id> --answers "q1=a,q2=c"
    python scripts/triage.py <fault_id> --facts '{"q1":"a","q2":"c"}'
    python scripts/triage.py <fault_id> --hypotheses   # 老手模式：原因排序 + 一击确认法
    python scripts/triage.py <fault_id>                  # 只打印第一问
退出码 0；need_answer 时打印下一问。
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
FAULTS = ROOT / "references" / "faults"


def load_faults() -> dict[str, dict]:
    out: dict[str, dict] = {}
    for p in sorted(FAULTS.glob("*.yaml")):
        out[p.stem] = yaml.safe_load(p.read_text(encoding="utf-8"))
    return out


def walk(fault_id: str, answers: dict[str, str], faults: dict[str, dict]) -> dict:
    """沿追问树走；answers = {节点 id: 选项 key}。返回结果字典。"""
    fault = faults[fault_id]
    nodes = {str(n["id"]): n for n in fault["triage"]}
    nid = str(fault["triage"][0]["id"])
    path: list[tuple[str, str]] = []
    while True:
        node = nodes[nid]
        ans = answers.get(nid)
        if ans is None:
            return {"status": "need_answer", "node": node, "path": path}
        opt = next((o for o in node["options"] if str(o["key"]) == str(ans)), None)
        if opt is None:
            return {"status": "bad_answer", "node": node, "path": path, "given": ans}
        path.append((nid, str(ans)))
        if opt.get("then"):
            nid = str(opt["then"])
            continue
        if opt.get("conclude"):
            return {"status": "concluded", "path": path, "causes": [str(x) for x in opt["conclude"]], "fault": fault}
        if opt.get("see"):
            return {"status": "see", "path": path, "see": str(opt["see"])}
        return {"status": "other", "path": path, "other": opt.get("other", "")}


def print_question(node: dict) -> None:
    print(f"下一个问题 [{node['id']}]：{node['ask']}")
    print(f"  为什么问：{node['why']}")
    for o in node["options"]:
        print(f"  {o['key']}. {o['text']}")


def parse_facts(raw: str) -> dict[str, str]:
    """--facts：JSON 对象字符串，或 @文件 / 存在的 JSON 文件路径。"""
    s = raw.strip()
    if s.startswith("@"):
        s = Path(s[1:]).read_text(encoding="utf-8")
    elif not s.startswith("{") and Path(s).is_file():
        s = Path(s).read_text(encoding="utf-8")
    data = json.loads(s)
    if not isinstance(data, dict):
        raise ValueError("--facts 必须是 JSON 对象（节点 id → 选项 key）")
    return {str(k): str(v) for k, v in data.items()}


def print_hypotheses(fault_id: str, fault: dict) -> None:
    """C 模式：按条目 prior + 证据记录数排序；明确不是现场概率。"""
    order = {"high": 0, "medium": 1, "low": 2}
    causes = list(fault.get("causes") or [])
    ranked = sorted(
        enumerate(causes),
        key=lambda it: (
            order.get(str(it[1].get("prior")), 9),
            -sum(1 for s in it[1].get("sources") or [] if s.get("type") == "case"),
            it[0],
        ),
    )
    print(f"假设排序（{fault_id} — {fault.get('title', '')}）")
    print("说明：按条目 prior 与已录入证据记录数排序，不是现场发生概率；未给出现场事实时仍需按确认方法逐条核实。")
    for rank, (_idx, c) in enumerate(ranked, 1):
        cases = sum(1 for s in c.get("sources") or [] if s.get("type") == "case")
        manuals = sum(1 for s in c.get("sources") or [] if s.get("type") == "manual")
        print(f"{rank}. [{c.get('prior')}] {c.get('cause')}")
        print(f"   一击确认：{c.get('confirm')}")
        print(f"   处置：{c.get('fix')}")
        print(f"   证据记录：手册来源 {manuals} 条 / 案例来源 {cases} 条（仅为条目引用数，不代表现场概率）")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("fault_id")
    ap.add_argument("--answers", default="")
    ap.add_argument("--facts", help="JSON 对象（节点 id→选项 key）或 @JSON 文件")
    ap.add_argument("--hypotheses", action="store_true", help="C 模式：输出原因排序 + 每条确认方法与证据记录数")
    args = ap.parse_args()

    faults = load_faults()
    if args.fault_id not in faults:
        print(f"没有这条故障：{args.fault_id}")
        print("可用：" + ", ".join(sorted(faults)))
        return 1
    if args.hypotheses:
        print_hypotheses(args.fault_id, faults[args.fault_id])
        return 0
    answers = {}
    if args.facts:
        try:
            answers = parse_facts(args.facts)
        except Exception as e:  # noqa: BLE001
            print(f"--facts 解析失败: {e}", file=sys.stderr)
            return 2
    else:
        for part in args.answers.replace("，", ",").split(","):
            if "=" in part:
                k, v = part.split("=", 1)
                answers[k.strip()] = v.strip()

    res = walk(args.fault_id, answers, faults)
    fault = faults[args.fault_id]
    if res["path"]:
        print("已走过：" + " → ".join(f"{q}:{a}" for q, a in res["path"]))
    st = res["status"]
    if st == "need_answer":
        print_question(res["node"])
    elif st == "bad_answer":
        print(f"选项不存在：{res['given']}，请重新选。")
        print_question(res["node"])
    elif st == "see":
        target = faults[res["see"]]
        print(f"转去另一条：{res['see']} — {target['title']}")
    elif st == "other":
        print(f"已排除：{res['other']}")
    elif st == "concluded":
        causes = {c["id"]: c for c in fault["causes"]}
        print("结论（按可能性排序）：")
        for cid in sorted(res["causes"], key=lambda x: {"high": 0, "medium": 1, "low": 2}.get(causes[x]["prior"], 9)):
            c = causes[cid]
            print(f"  - [{c['prior']}] {c['cause']}")
            print(f"      怎么确认：{c['confirm']}")
            print(f"      处置：{c['fix']}")
            for s in c["sources"]:
                if s.get("type") == "manual":
                    print(f"      出处：{s.get('doc')} {s.get('section')} — “{s['quote']}”")
                elif s.get("type") == "case":
                    print(f"      案例：{s.get('author')}《{s.get('title')}》，{s.get('venue')}，{s.get('year')} — “{s['quote']}”")
                else:
                    print(f"      出处：{s.get('type')} — “{s['quote']}”")
        print("安全条款：")
        for s in fault["safety"]:
            print(f"  - CJJ 60-2011 {s['clause']}：“{s['quote']}”")
        print(f"  参考：{fault['applies_to']['brand']} {fault['applies_to']['series']} 厂商资料（{fault['applies_to']['models']}）")
    return 0


if __name__ == "__main__":
    sys.exit(main())