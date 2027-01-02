#!/usr/bin/env python3
"""未知型号通用诊断：按 references/unknown-trees/*.yaml 的物理因果树逐问排查。

目标：没有品牌/系列/型号时，也能用现场可观察证据把常见故障收敛到
“已确认 / 高度怀疑 / 待拆检 / 安全停机”四类终点；不引用任何型号级的
cause_key、阈值、quote 或案例。

用法：
  python scripts/unknown_diagnose.py --list
  python scripts/unknown_diagnose.py --check
  python scripts/unknown_diagnose.py --check-paths
  python scripts/unknown_diagnose.py --check-type submersible-sewage-pump
  python scripts/unknown_diagnose.py --type submersible-sewage-pump --answers "yes,no,yes"
  python scripts/unknown_diagnose.py --type submersible-sewage-pump --facts '{"q_symptom":"low_flow"}'
  python scripts/unknown_diagnose.py --check-facts
  python scripts/unknown_diagnose.py "潜水泵在水下，出水很小，有平稳嗡嗡声，阀门全开，没漏水" --answers "low_flow,running,open_low_pressure,enough,blocked"
  python scripts/unknown_diagnose.py --type submersible-sewage-pump    # 交互式逐问
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
TREES_DIR = ROOT / "references" / "unknown-trees"
CATALOG = ROOT / "references" / "catalog.yaml"
DISCRIMINATORS = ROOT / "references" / "tests.yaml"
LEGACY_BASELINE = ROOT / "references" / "unknown-legacy-baseline.json"

LEVELS = {
    "confirmed": "已确认",
    "suspected": "高度怀疑",
    "teardown": "待拆检/待试验",
    "safety": "安全停机",
}
KINDS = {
    "concluded": "已收口（单一故障族/部件）",
    "safety_stop": "安全停机",
    "blocked_on": "挂起待判别（附试验合同）",
}
KIND_TO_LEVEL = {"concluded": "confirmed", "safety_stop": "safety", "blocked_on": "teardown"}
INSTRUMENTS = {"none", "flashlight", "multimeter", "megger", "teardown"}
FORBIDDEN_BRANDS = [
    "Sulzer", "Flygt", "KSB", "EBARA", "Wilo", "Grundfos", "格兰富",
    "南方泵业", "上海连成", "DESMI", "Xylem", "华东风机", "百事德",
    "锦工", "丰源", "兰江", "ABS", "凯士比", "威乐", "荏原", "苏尔寿",
    "飞力",
]
# 与 unknown_model.classify_symptom 的 emergency 口径一致：安全红线优先于任何排故追问
EMERGENCY_KEYWORDS = ("漏电", "触电", "冒烟", "焦糊", "焦味", "水淹", "涌水")
EMERGENCY_ACTION = (
    "立即停机断电并撤离人员，不做设备识别或排故追问；"
    "由合格电工/现场应急人员确认安全、排除险情后再检查设备。"
)
EMERGENCY_SAFETY = [
    "不要带电检查、施救或触碰设备；先切断电源并挂牌，人员撤到安全位置。",
    "按现场应急规程上报；电气故障由合格电工处理，有限空间、吊装、带压作业按现场规程执行。",
]
# 具体阀门型式关键词；只有泛称“阀门”时先提示细分，不硬判成闸阀/蝶阀
VALVE_SPECIFIC_WORDS = (
    "闸阀", "蝶阀", "止回阀", "截止阀", "电动阀", "球阀",
    "刀闸阀", "刀型闸阀", "浆液阀",
    "闸门", "启闭机", "闸板", "拍门",
)
# unknown_model.classify_type 的内部 key -> catalog 子类 id
CARD_TO_TYPE = {
    "pump_sub": "submersible-sewage-pump",
    "pump_long_shaft": "long-shaft-pump",
    "pump_cutting": "submersible-cutting-pump",
    "pump_screw": "screw-pump",
    "dosing_system_integrated": "integrated-dosing-system",
    "pump_dosing": "dosing-pump",
    "pump_vertical_multistage": "vertical-multistage-pump",
    "pump_end_suction": "end-suction-pump",
    "pump_internal_recirculation": "internal-recirculation-pump",
    "pump_rotary_lobe": "rotary-lobe-pump",
    "pump_air_operated_diaphragm": "air-operated-diaphragm-pump",
    "screen_bar": "bar-screen",
    "screen_drum": "drum-screen",
    "screen_mesh": "mesh-screen",
    "screen_spiral": "spiral-screen",
    "fiber_disc_filter": "fiber-disc-filter",
    "blower_roots": "roots-blower",
    "blower_centrifugal": "centrifugal-blower",
    "cooling_tower": "cooling-tower",
    "surface_aerator": "surface-aerator",
    "diffuser_microporous": "microporous-diffuser",
    "powder_dosing": "dry-powder-dosing",
    "ozone_generator": "ozone-generator",
    "chlorinator": "chlorinator",
    "dissolved_oxygen_analyzer": "dissolved-oxygen-analyzer",
    "chlorine_analyzer": "chlorine-analyzer",
    "ph_orp_analyzer": "ph-orp-analyzer",
    "turbidity_analyzer": "turbidity-analyzer",
    "conductivity_analyzer": "conductivity-analyzer",
    "cod_analyzer": "cod-analyzer",
    "ammonia_analyzer": "ammonia-analyzer",
    "total_phosphorus_analyzer": "total-phosphorus-analyzer",
    "phosphate_analyzer": "phosphate-analyzer",
    "silica_analyzer": "silica-analyzer",
    "hardness_analyzer": "hardness-analyzer",
    "iron_analyzer": "iron-analyzer",
    "manganese_analyzer": "manganese-analyzer",
    "sludge_blanket_analyzer": "sludge-blanket-analyzer",
    "suspended_solids_analyzer": "suspended-solids-analyzer",
    "total_nitrogen_analyzer": "total-nitrogen-analyzer",
    "alkalinity_analyzer": "alkalinity-analyzer",
    "fluoride_analyzer": "fluoride-analyzer",
    "sodium_analyzer": "sodium-analyzer",
    "aluminum_analyzer": "aluminum-analyzer",
    "copper_analyzer": "copper-analyzer",
    "chloride_analyzer": "chloride-analyzer",
    "chromium_analyzer": "chromium-analyzer",
    "nitrite_analyzer": "nitrite-analyzer",
    "toc_analyzer": "toc-analyzer",
    "nitrate_analyzer": "nitrate-analyzer",
    "vortex_grit_separator": "vortex-grit-separator",
    "uv_disinfection": "uv-disinfection",
    "sodium_hypochlorite_generator": "sodium-hypochlorite-generator",
    "chlorine_dioxide_generator": "chlorine-dioxide-generator",
    "daf_flotation": "dissolved-air-flotation",
    "mbr_membrane": "mbr-membrane",
    "self_cleaning_filter": "self-cleaning-filter",
    "microfilter": "microfilter",
    "continuous_sand_filter": "continuous-sand-filter",
    "double_suction_pump": "double-suction-pump",
    "bio_odor_control": "bio-odor-control",
    "dry_scrubber": "dry-scrubber",
    "sludge_scraper": "scraper",
    "sludge_suction": "suction-dredger",
    "dewatering_belt": "belt-filter",
    "dewatering_plate": "plate-filter",
    "dewatering_decanter": "decanter",
    "dewatering_screw": "screw-press",
    "dewatering_rotary_drum": "rotary-drum-thickener",
    "mixer_sub": "submersible-mixer",
    "mixer": "mixer",
    "conveyor_screw": "screw-conveyor",
    "conveyor_belt": "belt-conveyor",
    "valve_gate": "gate-valve",
    "valve_penstock": "penstock",
    "knife_gate": "knife-gate-valve",
    "valve_flap": "flap-gate",
}
GENERIC_CHOICES = {
    "dewatering": ("污泥脱水设备（需要细分类型）", [
        ("belt-filter", "带式压滤机"), ("plate-filter", "板框压滤机"),
        ("decanter", "离心脱水机（卧螺）"), ("screw-press", "叠螺脱水机"),
        ("rotary-drum-thickener", "转鼓式污泥浓缩机（转鼓浓缩机）"),
    ]),
    "conveyor": ("输送设备（需要细分类型）", [
        ("screw-conveyor", "螺旋输送机"), ("belt-conveyor", "皮带输送机"),
    ]),
    "valve": ("阀门与闸门（需要细分类型）", [
        ("gate-valve", "闸阀/蝶阀/止回阀"), ("knife-gate-valve", "刀闸阀"), ("penstock", "闸门与启闭机"),
        ("flap-gate", "拍门（止回拍门）"),
    ]),
}


# ---------- 目录与树加载 ----------

def load_catalog_types() -> dict[str, dict]:
    data = yaml.safe_load(CATALOG.read_text(encoding="utf-8")) or {}
    out: dict[str, dict] = {}
    for cat in data.get("categories") or []:
        for t in cat.get("types") or []:
            out[str(t["id"])] = {
                "id": str(t["id"]),
                "name": str(t.get("name") or t["id"]),
                "status": str(t.get("status") or "planned"),
                "category": str(cat.get("id") or ""),
                "category_name": str(cat.get("name") or ""),
                "aka": [str(x) for x in (t.get("aka") or [])],
            }
    return out


def load_tree(path: Path) -> dict:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("YAML 顶层必须是映射")
    return data


def load_discriminators() -> dict[str, dict]:
    """共享判别试验库：未知树 blocked_on 终点按 test id 引用，不各写一遍。"""
    data = yaml.safe_load(DISCRIMINATORS.read_text(encoding="utf-8")) or {}
    return data.get("tests") or {}


def merged_discriminator_outcomes(out: dict) -> dict[str, str]:
    """判别结果映射的唯一真源：按顺序汇总 discriminators[].outcomes。
    blocked_on.resume_map 仅为旧字段，不再手写；出现时必须与汇总结果一致。"""
    merged: dict[str, str] = {}
    for disc in out.get("discriminators") or []:
        if isinstance(disc, dict) and isinstance(disc.get("outcomes"), dict):
            for k, v in disc["outcomes"].items():
                merged[str(k)] = str(v)
    return merged


def load_legacy_baseline() -> dict:
    if not LEGACY_BASELINE.exists():
        return {}
    return json.loads(LEGACY_BASELINE.read_text(encoding="utf-8"))


def outcome_level(tree: dict, oid: str) -> str:
    """兼容 v1（level）与 v2（kind）终点，返回旧版 level 口径供测试/交互复用。"""
    out = tree["outcomes"][oid]
    if "level" in out:
        return str(out["level"])
    return KIND_TO_LEVEL[str(out.get("kind") or "")]


def iter_strings(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for v in obj.values():
            yield from iter_strings(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from iter_strings(v)


def _validate_v2_outcome(oid: str, out: dict, tests: dict[str, dict], category: str = "") -> list[str]:
    """schema_version 2 终点校验：三类 kind；blocked_on 必须有判别合同。"""
    errs: list[str] = []
    allowed = {"kind", "title", "finding", "action", "needs", "discriminators", "blocked_on"}
    extra = set(out) - allowed
    if extra:
        errs.append(f"outcome[{oid}] 有多余字段: {sorted(extra)}")
    kind = out.get("kind")
    if kind not in KINDS:
        errs.append(f"outcome[{oid}].kind 必须是 {sorted(KINDS)} 之一，实际 {kind!r}")
    for k in ("title", "finding", "action"):
        if not out.get(k) or not str(out[k]).strip():
            errs.append(f"outcome[{oid}] 缺 {k}")
    title = str(out.get("title") or "")
    if kind == "concluded":
        if "discriminators" in out or "blocked_on" in out:
            errs.append(f"outcome[{oid}] concluded 不应再带 discriminators/blocked_on")
    elif kind == "safety_stop":
        if "discriminators" in out or "blocked_on" in out:
            errs.append(f"outcome[{oid}] safety_stop 不应带 discriminators/blocked_on")
    elif kind == "blocked_on":
        bo = out.get("blocked_on")
        if not isinstance(bo, dict):
            errs.append(f"outcome[{oid}] blocked_on 必须是映射（who/what）")
        else:
            extra_bo = set(bo) - {"who", "what", "resume_map"}
            if extra_bo:
                errs.append(f"outcome[{oid}].blocked_on 有多余字段: {sorted(extra_bo)}")
            for k in ("who", "what"):
                if not bo.get(k) or not str(bo[k]).strip():
                    errs.append(f"outcome[{oid}].blocked_on 缺 {k}")
            rm = bo.get("resume_map")
        discs = out.get("discriminators")
        if not isinstance(discs, list) or not discs:
            errs.append(f"outcome[{oid}] blocked_on 必须至少挂 1 条 discriminators 判别试验")
        else:
            merged: dict[str, str] = {}
            conflicts: list[str] = []
            for i, disc in enumerate(discs, 1):
                if not isinstance(disc, dict):
                    errs.append(f"outcome[{oid}].discriminators[{i}] 不是映射")
                    continue
                extra_d = set(disc) - {"test", "instrument", "outcomes", "note"}
                if extra_d:
                    errs.append(f"outcome[{oid}].discriminators[{i}] 有多余字段: {sorted(extra_d)}")
                tid = str(disc.get("test") or "")
                if tid not in tests:
                    errs.append(f"outcome[{oid}].discriminators[{i}] test={tid!r} 不在共享判别试验库")
                elif category:
                    applies = tests[tid].get("applies_to_categories")
                    if isinstance(applies, list) and category not in applies:
                        errs.append(
                            f"outcome[{oid}].discriminators[{i}] test={tid!r} 不适用于大类 {category} "
                            f"（applies_to_categories: {','.join(str(x) for x in applies)}）"
                        )
                inst = disc.get("instrument")
                if inst is not None and inst not in INSTRUMENTS:
                    errs.append(f"outcome[{oid}].discriminators[{i}].instrument 必须是 {sorted(INSTRUMENTS)} 之一")
                oc = disc.get("outcomes")
                if not isinstance(oc, dict) or len(oc) < 2:
                    errs.append(f"outcome[{oid}].discriminators[{i}].outcomes 至少 2 个结果分支")
                else:
                    for k, v in oc.items():
                        if not str(k).strip() or not str(v).strip():
                            errs.append(f"outcome[{oid}].discriminators[{i}].outcomes 键值不得为空")
                            continue
                        if k in merged and merged[k] != str(v):
                            conflicts.append(f"{k}（discriminators[{i}] 与前面分支结果不一致）")
                        merged[k] = str(v)
            if len(merged) < 2:
                errs.append(f"outcome[{oid}] 判别结果汇总后至少要有 2 个结果分支")
            if conflicts:
                errs.append(f"outcome[{oid}] 跨判别试验的结果键冲突: {'; '.join(conflicts)}")
            if isinstance(bo, dict) and "resume_map" in bo:
                rm2 = bo.get("resume_map")
                if not isinstance(rm2, dict) or len(rm2) < 2:
                    errs.append(f"outcome[{oid}].blocked_on.resume_map 已废弃（由 discriminators 自动汇总），若保留须与汇总一致")
                else:
                    for k, v in rm2.items():
                        if not str(k).strip() or not str(v).strip():
                            errs.append(f"outcome[{oid}].blocked_on.resume_map 键值不得为空")
                    if rm2 != merged:
                        errs.append(f"outcome[{oid}].blocked_on.resume_map 与 discriminators 汇总结果不一致；请删除 resume_map，由 discriminators 自动生成")
    return errs


def validate_tree(tree: dict, path: Path, catalog_types: dict[str, dict]) -> list[str]:
    errs: list[str] = []
    tid = str(tree.get("id") or "")
    if not tid:
        errs.append("缺 id")
    elif tid != path.stem:
        errs.append(f"id({tid}) 与文件名({path.stem})不一致")
    if tid and tid not in catalog_types:
        errs.append(f"id({tid}) 不在 catalog.yaml 的类型中")
    if not tree.get("name"):
        errs.append("缺 name")
    if not isinstance(tree.get("safety"), list) or not tree["safety"]:
        errs.append("safety 必须是非空列表")
    elif not all(isinstance(x, str) and x.strip() for x in tree["safety"]):
        errs.append("safety 每项必须是非空字符串")

    nodes = tree.get("nodes")
    outcomes = tree.get("outcomes")
    if not isinstance(nodes, dict) or not nodes:
        errs.append("nodes 必须是非空映射")
        return errs
    if not isinstance(outcomes, dict) or not outcomes:
        errs.append("outcomes 必须是非空映射")
        return errs

    start = tree.get("start")
    if not start or start not in nodes:
        errs.append(f"start({start!r}) 不在 nodes 中")

    schema_version = int(tree.get("schema_version") or 1)
    category = str(tree.get("category") or "")
    discriminator_tests = load_discriminators()
    for oid, out in outcomes.items():
        if not isinstance(out, dict):
            errs.append(f"outcome[{oid}] 不是映射")
            continue
        if schema_version >= 2:
            errs.extend(_validate_v2_outcome(oid, out, discriminator_tests, category))
            continue
        extra = set(out) - {"level", "title", "finding", "action", "needs"}
        if extra:
            errs.append(f"outcome[{oid}] 有多余字段: {sorted(extra)}")
        lvl = out.get("level")
        if lvl not in LEVELS:
            errs.append(f"outcome[{oid}].level 必须是 {sorted(LEVELS)} 之一，实际 {lvl!r}")
        for k in ("title", "finding", "action"):
            if not out.get(k) or not str(out[k]).strip():
                errs.append(f"outcome[{oid}] 缺 {k}")

    referenced_outcomes: set[str] = set()
    edge_map: dict[str, list[str]] = {}
    for nid, node in nodes.items():
        if not isinstance(node, dict):
            errs.append(f"node[{nid}] 不是映射")
            continue
        extra = set(node) - {"ask", "options", "why"}
        if extra:
            errs.append(f"node[{nid}] 有多余字段: {sorted(extra)}")
        if not node.get("ask") or not str(node["ask"]).strip():
            errs.append(f"node[{nid}] 缺 ask")
        opts = node.get("options")
        if not isinstance(opts, dict) or len(opts) < 2:
            errs.append(f"node[{nid}] options 至少要有 2 项")
            continue
        edge_map[nid] = []
        for key, opt in opts.items():
            if not isinstance(opt, dict):
                errs.append(f"node[{nid}].{key} 不是映射")
                continue
            extra = set(opt) - {"text", "next", "result"}
            if extra:
                errs.append(f"node[{nid}].{key} 有多余字段: {sorted(extra)}")
            if not opt.get("text") or not str(opt["text"]).strip():
                errs.append(f"node[{nid}].{key} 缺 text")
            has_next = bool(opt.get("next"))
            has_result = bool(opt.get("result"))
            if has_next == has_result:
                errs.append(f"node[{nid}].{key} 必须且只能有 next/result 之一")
                continue
            if has_next:
                nxt = str(opt["next"])
                if nxt not in nodes:
                    errs.append(f"node[{nid}].{key} next 指向不存在节点 {nxt}")
                else:
                    edge_map[nid].append(nxt)
            else:
                rid = str(opt["result"])
                if rid not in outcomes:
                    errs.append(f"node[{nid}].{key} result 指向不存在终点 {rid}")
                else:
                    referenced_outcomes.add(rid)

    # 可达性
    if start in nodes:
        seen: set[str] = set()
        stack = [str(start)]
        while stack:
            cur = stack.pop()
            if cur in seen:
                continue
            seen.add(cur)
            for nxt in edge_map.get(cur, []):
                stack.append(nxt)
        unreachable = set(nodes) - seen
        if unreachable:
            errs.append(f"有走不到的节点: {sorted(unreachable)}")

    unused_outcomes = set(outcomes) - referenced_outcomes
    if unused_outcomes:
        errs.append(f"有未被任何选项引用的终点: {sorted(unused_outcomes)}")

    # 环检测（DFS 三色）
    color: dict[str, int] = {}

    def has_cycle(u: str) -> bool:
        color[u] = 1
        for v in edge_map.get(u, []):
            if color.get(v, 0) == 1:
                return True
            if color.get(v, 0) == 0 and has_cycle(v):
                return True
        color[u] = 2
        return False

    if start in nodes and has_cycle(str(start)):
        errs.append("决策树存在环，必须保证任何回答都能走到终点")

    for text in iter_strings(tree):
        low = text.lower()
        for brand in FORBIDDEN_BRANDS:
            if brand.lower() in low:
                errs.append(f"通用树不得出现品牌/系列名 {brand!r}: {text[:60]}")
                break

    # CI 门禁：只拦新增无判别挂起（v1 suspected/teardown 超出冻结基线即失败）
    if schema_version < 2 and tid:
        pending = sorted(
            oid for oid, out in outcomes.items()
            if isinstance(out, dict) and out.get("level") in ("suspected", "teardown")
        )
        allowed = set((load_legacy_baseline().get("trees") or {}).get(tid, {}).get("pending") or [])
        new_pending = [oid for oid in pending if oid not in allowed]
        if new_pending:
            errs.append(
                f"新增无判别挂起终点（v1 冻结基线外）: {new_pending}；"
                "请迁移为 schema_version 2 的 blocked_on（带 blocked_on 合同与 discriminators）"
            )
    return errs


def check_all(catalog_types: dict[str, dict]) -> tuple[list[str], list[str]]:
    files = sorted(TREES_DIR.glob("*.yaml"))
    errs: list[str] = []
    loaded: dict[str, dict] = {}
    for p in files:
        try:
            tree = load_tree(p)
        except Exception as e:  # noqa: BLE001
            errs.append(f"{p.name}: 解析失败: {e}")
            continue
        tid = str(tree.get("id") or "")
        if tid in loaded:
            errs.append(f"{p.name}: 类型 id 重复 {tid}")
        loaded[tid] = tree
        for e in validate_tree(tree, p, catalog_types):
            errs.append(f"{p.name}: {e}")
    missing = set(catalog_types) - set(loaded)
    extra = set(loaded) - set(catalog_types)
    if missing:
        errs.append(f"缺少类型的决策树: {sorted(missing)}")
    if extra:
        errs.append(f"多出目录外类型: {sorted(extra)}")
    return errs, sorted(loaded)


# ---------- 类型推断 ----------

def infer_type(text: str, catalog_types: dict[str, dict]) -> tuple[str | None, str]:
    """先用 unknown_model 的细分关键词分类；泛称/未识别时再用 catalog 名称/别称最长匹配。

    说明：catalog 别称里既有“细格栅”（属格栅机）又有“转鼓”（属转鼓格栅），
    若只按最长别称匹配，“转鼓细格栅”会被误判成格栅机；因此细分关键词分类优先。
    泛称“阀门”（未写闸阀/蝶阀/止回阀/闸门等）单独返回 generic，提示先细分。
    """
    norm = text.replace(" ", "")
    matches: list[tuple[int, str]] = []
    for tid, t in catalog_types.items():
        names = [t["name"], *t["aka"], tid]
        for nm in names:
            key = str(nm).replace(" ", "")
            if key and key in norm:
                matches.append((len(key), tid))
    catalog_best: str | None = None
    catalog_note = "catalog 名称/别称匹配"
    if matches:
        matches.sort(reverse=True)
        top_len = matches[0][0]
        top = {tid for ln, tid in matches if ln == top_len}
        if len(top) == 1:
            catalog_best = next(iter(top))
        else:
            catalog_note = f"多个类型同时匹配: {sorted(top)}"

    try:
        from unknown_model import classify_type  # 同目录脚本
    except Exception:  # noqa: BLE001
        raw = None
    else:
        raw = classify_type(text)

    if raw == "valve_gate" and "阀门" in norm and not any(k in norm for k in VALVE_SPECIFIC_WORDS):
        return "valve", "generic（泛称阀门，需细分）"
    if raw in CARD_TO_TYPE:
        return CARD_TO_TYPE[raw], "unknown_model 关键词分类"
    if raw in GENERIC_CHOICES:
        # 如“隔膜压滤机”被关键词分成泛称 dewatering，但 catalog 别称能落到板框压滤机
        if catalog_best:
            return catalog_best, catalog_note
        return raw, "generic"
    if catalog_best:
        return catalog_best, catalog_note
    if matches:
        return None, catalog_note
    return None, "未识别设备类型"


def detect_emergency(text: str) -> bool:
    """现场描述出现漏电/触电/冒烟/焦糊/水淹等安全红线。"""
    return any(k in text for k in EMERGENCY_KEYWORDS)


# ---------- 运行决策树 ----------

def print_options(tree: dict, node_id: str) -> None:
    node = tree["nodes"][node_id]
    if node.get("why"):
        print(f"（{node['why']}）")
    for i, (key, opt) in enumerate(node["options"].items(), 1):
        print(f"  [{i}] {key}：{opt['text']}")


def render_outcome(tree: dict, oid: str) -> str:
    out = tree["outcomes"][oid]
    if "kind" in out:
        verdict = KINDS[str(out["kind"])]
    else:
        verdict = LEVELS[str(out["level"])]
    lines = [
        "",
        "== 未知型号通用诊断 ==",
        f"设备类型：{tree['name']}（未确认品牌/系列/型号）",
        f"判定：{verdict}",
        f"最终问题：{out['title']}",
        f"现场依据：{out['finding']}",
        f"处置：{out['action']}",
    ]
    if out.get("needs"):
        lines.append(f"还需要：{out['needs']}")
    bo = out.get("blocked_on")
    if isinstance(bo, dict):
        lines.append(f"挂起待办：{bo.get('who', '')} 负责 {bo.get('what', '')}")
        merged_rm = merged_discriminator_outcomes(out)
        lines.append("结果对应（自动汇总自判别试验）：")
        for k, v in merged_rm.items():
            lines.append(f"- {k}：{v}")
    tests = load_discriminators()
    discs = out.get("discriminators") or []
    if discs:
        lines.append("判别试验（共享试验库）：")
        for disc in discs:
            tid = str(disc.get("test") or "")
            meta = tests.get(tid) or {}
            label = meta.get("name") or tid
            inst = disc.get("instrument") or meta.get("instrument") or "none"
            how = meta.get("how") or ""
            who = meta.get("who") or ""
            lines.append(f"- {label}（test={tid}；instrument={inst}；执行人：{who}）")
            if how:
                lines.append(f"  做法：{how}")
            for k, v in (disc.get("outcomes") or {}).items():
                lines.append(f"  · {k} → {v}")
    lines.append("说明：这是按现场物理证据收敛的通用结论/挂起合同，不引用具体型号的原因表、阈值或案例；确认型号后再按型号级条目复核。")
    lines.append("")
    lines.append("安全提示：")
    for s in tree.get("safety") or []:
        lines.append(f"- {s}")
    return "\n".join(lines)


def choose_answer(node: dict, token: str) -> str | None:
    """接受选项 key 或序号（1 起）。"""
    t = token.strip()
    opts = node["options"]
    if t in opts:
        return t
    if t.isdigit():
        i = int(t) - 1
        keys = list(opts)
        if 0 <= i < len(keys):
            return keys[i]
    return None


class AnswerError(ValueError):
    """回答序列走不通；code: incomplete / node / invalid / extra。"""

    def __init__(self, code: str, message: str):
        super().__init__(message)
        self.code = code


def simulate_tree(tree: dict, answers: list[str]) -> dict:
    """纯函数：按顺序回答沿树走到底，返回 {outcome, level, path}。"""
    node_id = str(tree["start"])
    used: list[str] = []
    idx = 0
    while True:
        node = tree["nodes"][node_id]
        if idx >= len(answers):
            raise AnswerError("incomplete", f"回答未走完，当前节点：{node_id}")
        raw = str(answers[idx]).strip()
        idx += 1
        if "=" in raw:
            want_node, key = raw.split("=", 1)
            if want_node.strip() != node_id:
                raise AnswerError("node", f"回答节点不匹配：当前在 {node_id}，收到 {raw}")
        else:
            key = raw
        chosen = choose_answer(node, key)
        if chosen is None:
            raise AnswerError("invalid", f"无效回答 {raw!r}；节点 {node_id} 可选项：{list(node['options'])}")
        used.append(f"{node_id}={chosen}")
        opt = node["options"][chosen]
        if opt.get("result"):
            rid = str(opt["result"])
            if idx < len(answers):
                raise AnswerError("extra", f"已到终点，但还有多余回答：{answers[idx:]}")
            return {"outcome": rid, "level": outcome_level(tree, rid), "path": used}
        node_id = str(opt["next"])


def enumerate_paths(tree: dict) -> list[tuple[str, list[str]]]:
    """枚举从 start 到每个终点的所有回答路径（须先通过结构校验，树无环）。"""
    paths: list[tuple[str, list[str]]] = []

    def dfs(nid: str, answers: list[str]) -> None:
        node = tree["nodes"][nid]
        for key, opt in node["options"].items():
            nxt_answers = answers + [str(key)]
            if opt.get("result"):
                paths.append((str(opt["result"]), nxt_answers))
            else:
                dfs(str(opt["next"]), nxt_answers)

    dfs(str(tree["start"]), [])
    return paths


def walk_with_facts(tree: dict, facts: dict[str, object]) -> dict:
    """跳答引擎（纯函数）：facts = {节点 id: 选项 key/序号}。

    只沿树走已答节点，不猜缺失事实；停在一个未答节点（need_answer）或终点（concluded）。
    facts 里多余的键不会生效，并在 unused_facts 中原样报告，便于发现节点 id 写错。
    """
    fs = {str(k): str(v) for k, v in (facts or {}).items()}
    node_id = str(tree["start"])
    used: list[str] = []
    consumed: set[str] = set()
    while True:
        node = tree["nodes"][node_id]
        if node_id not in fs:
            return {
                "status": "need_answer",
                "node_id": node_id,
                "node": node,
                "path": used,
                "unused_facts": sorted(set(fs) - consumed),
            }
        chosen = choose_answer(node, fs[node_id])
        if chosen is None:
            return {
                "status": "bad_answer",
                "node_id": node_id,
                "node": node,
                "path": used,
                "given": fs[node_id],
                "allowed": list(node["options"]),
                "unused_facts": sorted(set(fs) - consumed),
            }
        consumed.add(node_id)
        used.append(f"{node_id}={chosen}")
        opt = node["options"][chosen]
        if opt.get("result"):
            rid = str(opt["result"])
            return {
                "status": "concluded",
                "outcome": rid,
                "level": outcome_level(tree, rid),
                "path": used,
                "unused_facts": sorted(set(fs) - consumed),
            }
        node_id = str(opt["next"])


def check_facts_all(catalog_types: dict[str, dict]) -> tuple[list[str], int, int]:
    """种子覆盖：对全部根→终点路径验证跳答引擎的前缀、全量、非法与多余事实。"""
    errs, _loaded = check_all(catalog_types)
    if errs:
        return errs, 0, 0
    total_paths = 0
    total_checks = 0
    for p in sorted(TREES_DIR.glob("*.yaml")):
        tree = load_tree(p)
        for expected, answers in enumerate_paths(tree):
            total_paths += 1
            steps: list[tuple[str, str]] = []
            node_id = str(tree["start"])
            for key in answers:
                steps.append((node_id, key))
                opt = tree["nodes"][node_id]["options"][key]
                if opt.get("result"):
                    break
                node_id = str(opt["next"])
            facts = {nid: key for nid, key in steps}

            # 全量事实：一次走到底，终点必须与路径枚举一致
            res = walk_with_facts(tree, facts)
            total_checks += 1
            if res.get("status") != "concluded" or res.get("outcome") != expected:
                errs.append(
                    f"{p.stem}: 全量事实期望 {expected}，实际 {res.get('status')}/{res.get('outcome')}"
                )
            elif any(not x.startswith(f"{nid}={key}") for x, (nid, key) in zip(res.get("path", []), steps)):
                errs.append(f"{p.stem}: 全量事实路径顺序不一致 {res.get('path')}")

            # 前缀事实：已答 k 步必须跳过 k 步并停在下一个未答节点
            for k in range(len(steps)):
                prefix = {nid: key for nid, key in steps[:k]}
                res = walk_with_facts(tree, prefix)
                total_checks += 1
                if res.get("status") != "need_answer" or res.get("node_id") != steps[k][0] or len(res.get("path", [])) != k:
                    errs.append(
                        f"{p.stem}: 前缀 {k} 步期望停在 {steps[k][0]}，实际 "
                        f"{res.get('status')}/{res.get('node_id')}/path={len(res.get('path', []))}"
                    )

            # 非法回答：必须报 bad_answer，不能静默跳过或编造分支
            res = walk_with_facts(tree, {steps[0][0]: "__invalid__"})
            total_checks += 1
            if res.get("status") != "bad_answer" or res.get("node_id") != steps[0][0]:
                errs.append(f"{p.stem}: 非法回答未报 bad_answer，实际 {res.get('status')}")

            # 多余事实：不影响走到终点，但必须列入 unused_facts
            res = walk_with_facts(tree, dict(facts, __extra_fact__="x"))
            total_checks += 1
            if res.get("status") != "concluded" or res.get("outcome") != expected or "__extra_fact__" not in res.get("unused_facts", []):
                errs.append(f"{p.stem}: 多余事实处理异常 {res.get('status')}/{res.get('unused_facts')}")
    return errs, total_paths, total_checks


def parse_facts(raw: str | None) -> dict[str, str]:
    """解析 --facts：JSON 对象字符串，或 @文件 / 存在的 JSON 文件路径。"""
    if raw is None:
        return {}
    s = raw.strip()
    if not s:
        return {}
    if s.startswith("@"):
        s = Path(s[1:]).read_text(encoding="utf-8")
    elif not s.startswith("{") and Path(s).is_file():
        s = Path(s).read_text(encoding="utf-8")
    data = json.loads(s)
    if not isinstance(data, dict):
        raise ValueError("--facts 必须是 JSON 对象（节点 id → 选项 key/序号）")
    return {str(k): str(v) for k, v in data.items()}


def check_all_paths(catalog_types: dict[str, dict]) -> tuple[list[str], int, int]:
    """对所有类型对应的决策树枚举全部根→终点路径并用 simulate_tree 实跑。"""
    errs, loaded = check_all(catalog_types)
    if errs:
        return errs, 0, 0
    total_paths = 0
    total_outcomes: set[tuple[str, str]] = set()
    for p in sorted(TREES_DIR.glob("*.yaml")):
        tree = load_tree(p)
        for expected, answers in enumerate_paths(tree):
            total_paths += 1
            try:
                res = simulate_tree(tree, answers)
            except AnswerError as e:
                errs.append(f"{p.name}: 路径 {'/'.join(answers)} 走不通: {e}")
                continue
            if res["outcome"] != expected:
                errs.append(f"{p.name}: 路径 {'/'.join(answers)} 期望 {expected}，实际 {res['outcome']}")
            total_outcomes.add((p.stem, res["outcome"]))
    for p in sorted(TREES_DIR.glob("*.yaml")):
        tree = load_tree(p)
        for oid in tree["outcomes"]:
            if (p.stem, oid) not in total_outcomes:
                errs.append(f"{p.name}: 终点 {oid} 没有被任何完整路径走到")
    return errs, total_paths, len(total_outcomes)


def render_emergency_stop() -> str:
    lines = [
        "",
        "== 未知型号通用诊断 ==",
        "判定：安全停机",
        "最终问题：现场出现漏电/触电/冒烟/焦糊味/水淹等安全红线",
        f"处置：{EMERGENCY_ACTION}",
        "说明：安全红线优先于设备识别和排故追问；本结论不引用任何型号级原因、阈值或案例。",
        "",
        "安全提示：",
    ]
    for s in EMERGENCY_SAFETY:
        lines.append(f"- {s}")
    return "\n".join(lines)


def run_tree(tree: dict, answers: list[str] | None, interactive: bool) -> int:
    node_id = str(tree["start"])
    used: list[str] = []
    idx = 0
    while True:
        node = tree["nodes"][node_id]
        if answers is not None and idx < len(answers):
            raw = answers[idx].strip()
            idx += 1
            if "=" in raw:
                want_node, key = raw.split("=", 1)
                if want_node.strip() != node_id:
                    print(f"回答节点不匹配：当前在 {node_id}，收到 {raw}", file=sys.stderr)
                    return 2
            else:
                key = raw
            chosen = choose_answer(node, key)
            if chosen is None:
                print(f"无效回答 {raw!r}；节点 {node_id} 可选项：{list(node['options'])}", file=sys.stderr)
                return 2
            used.append(f"{node_id}={chosen}")
        elif answers is not None:
            print(f"回答未走完，当前节点：{node_id}")
            print(f"问题：{node['ask']}")
            print_options(tree, node_id)
            return 3
        elif interactive:
            print(f"\n[{node_id}] {node['ask']}")
            print_options(tree, node_id)
            while True:
                try:
                    raw = input("请输入选项 key 或序号（q 退出）：").strip()
                except EOFError:
                    return 3
                if raw.lower() in ("q", "quit", "exit"):
                    return 3
                chosen = choose_answer(node, raw)
                if chosen is not None:
                    break
                print("没识别，请重新输入。")
            used.append(f"{node_id}={chosen}")
        else:
            print(f"[{node_id}] {node['ask']}")
            print_options(tree, node_id)
            return 0

        opt = node["options"][chosen]
        if opt.get("result"):
            rid = str(opt["result"])
            if answers is not None and idx < len(answers):
                print(f"已到终点，但还有多余回答：{answers[idx:]}", file=sys.stderr)
                return 2
            print(f"已走路径：{' → '.join(used)}")
            print(render_outcome(tree, rid))
            return 0
        node_id = str(opt["next"])


def run_facts(tree: dict, facts: dict[str, str]) -> int:
    """一次性收集事实后的跳答输出。"""
    res = walk_with_facts(tree, facts)
    if res["path"]:
        print(f"已跳过已答节点：{' → '.join(res['path'])}")
    if res.get("unused_facts"):
        print(f"提示：以下事实键未被当前路径使用（检查节点 id 或缺失前置回答）：{res['unused_facts']}")
    status = res["status"]
    if status == "bad_answer":
        print(
            f"无效回答 {res['given']!r}；节点 {res['node_id']} 可选项：{res['allowed']}",
            file=sys.stderr,
        )
        return 2
    if status == "need_answer":
        node = res["node"]
        print(f"仍需判别 [{res['node_id']}]：{node['ask']}")
        print_options(tree, res["node_id"])
        return 0
    print(render_outcome(tree, res["outcome"]))
    return 0


def print_type_list(catalog_types: dict[str, dict]) -> None:
    by_cat: dict[str, list[dict]] = {}
    for t in catalog_types.values():
        by_cat.setdefault(t["category_name"], []).append(t)
    for cname, items in by_cat.items():
        print(f"\n{cname}（{len(items)}）")
        for t in items:
            print(f"  {t['id']:<30} {t['name']} [{t['status']}]")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="未知型号通用诊断决策树")
    parser.add_argument("text", nargs="?", help="现场描述（不带 --type 时用于推断类型）")
    parser.add_argument("--type", dest="type_id", help="catalog 子类 id")
    parser.add_argument("--answers", help="逗号分隔的选项 key/序号，如 yes,no,yes 或 q1=yes,q2=no")
    parser.add_argument("--facts", help="JSON 对象（节点 id→选项 key/序号）或 @JSON 文件；一次收口后跳过已答节点")
    parser.add_argument("--interactive", action="store_true", help="交互式逐问")
    parser.add_argument("--list", action="store_true", help="列出全部类型")
    parser.add_argument("--check", action="store_true", help="校验全部决策树与 catalog 类型覆盖")
    parser.add_argument("--check-paths", action="store_true", help="枚举全部根→终点路径并逐条实跑校验")
    parser.add_argument("--check-facts", action="store_true", help="校验跳答引擎：全部路径的前缀/全量/非法/多余事实种子")
    parser.add_argument("--check-type", help="只校验一个类型的决策树")
    args = parser.parse_args(argv)

    catalog_types = load_catalog_types()

    if args.list:
        print_type_list(catalog_types)
        return 0

    if args.check:
        errs, loaded = check_all(catalog_types)
        if errs:
            print("[FAIL] 未知型号决策树校验")
            for e in errs:
                print(f"  - {e}")
            return 1
        print(f"[ OK ] 未知型号决策树：{len(loaded)}/{len(catalog_types)} 类型全覆盖，结构/可达性/无环/无品牌名校验通过")
        return 0

    if args.check_paths:
        errs, n_paths, n_outcomes = check_all_paths(catalog_types)
        if errs:
            print("[FAIL] 未知型号决策树路径校验")
            for e in errs[:50]:
                print(f"  - {e}")
            if len(errs) > 50:
                print(f"  ... 共 {len(errs)} 条错误")
            return 1
        print(f"[ OK ] 未知型号决策树：{len(catalog_types)}/{len(catalog_types)} 类型、{n_paths} 条根→终点路径全部实跑通过，覆盖 {n_outcomes} 个终点")
        return 0

    if args.check_facts:
        errs, n_paths, n_checks = check_facts_all(catalog_types)
        if errs:
            print("[FAIL] 未知型号跳答引擎校验")
            for e in errs[:50]:
                print(f"  - {e}")
            if len(errs) > 50:
                print(f"  ... 共 {len(errs)} 条错误")
            return 1
        print(f"[ OK ] 未知型号跳答引擎：{n_paths} 条路径、{n_checks} 组事实种子（前缀/全量/非法/多余）全部通过")
        return 0

    if args.check_type:
        tid = args.check_type
        if tid not in catalog_types:
            print(f"[FAIL] 类型 {tid!r} 不在 catalog.yaml", file=sys.stderr)
            return 2
        p = TREES_DIR / f"{tid}.yaml"
        if not p.exists():
            print(f"[FAIL] 缺少决策树 references/unknown-trees/{tid}.yaml", file=sys.stderr)
            return 1
        try:
            tree = load_tree(p)
        except Exception as e:  # noqa: BLE001
            print(f"[FAIL] YAML 解析失败: {e}", file=sys.stderr)
            return 1
        errs = validate_tree(tree, p, catalog_types)
        if errs:
            print(f"[FAIL] {tid}")
            for e in errs:
                print(f"  - {e}")
            return 1
        print(f"[ OK ] {tid}：{len(tree['nodes'])} 个问题节点 / {len(tree['outcomes'])} 个终点，结构校验通过")
        return 0

    # 安全红线优先于任何设备识别/排故追问
    if args.text and detect_emergency(args.text):
        print(f"用户描述：{args.text}")
        print(render_emergency_stop())
        return 0

    tid = args.type_id
    if not tid and args.text:
        tid, how = infer_type(args.text, catalog_types)
        if tid in GENERIC_CHOICES:
            title, choices = GENERIC_CHOICES[tid]
            print(f"需要先细分类型：{title}")
            for cid, cname in choices:
                print(f"  - {cid}：{cname}")
            print("请用 --type 指定具体类型后重新诊断。")
            return 2
        if not tid:
            print(f"无法从描述判断设备类型（{how}）。", file=sys.stderr)
            print("不要猜类型：请先补充设备所在位置（泵房/格栅渠/脱水机房/阀门井/渠道等）、外观和动作（有没有电机/叶轮/链条/滤布/手轮），或拍铭牌和现场照片。", file=sys.stderr)
            print(f"也可以用 --list 查看目录 {len(catalog_types)} 类型，再用 --type 指定后重新诊断。", file=sys.stderr)
            return 2
        print(f"设备类型推断：{catalog_types.get(tid, {}).get('name', tid)}（{how}）")

    if not tid:
        parser.print_help()
        return 2
    if tid not in catalog_types:
        print(f"类型 {tid!r} 不在 catalog.yaml；用 --list 查看。", file=sys.stderr)
        return 2
    p = TREES_DIR / f"{tid}.yaml"
    if not p.exists():
        print(f"类型 {tid} 的决策树还没建：references/unknown-trees/{tid}.yaml", file=sys.stderr)
        return 1
    try:
        tree = load_tree(p)
    except Exception as e:  # noqa: BLE001
        print(f"决策树解析失败: {e}", file=sys.stderr)
        return 1
    errs = validate_tree(tree, p, catalog_types)
    if errs:
        print(f"[FAIL] {p.name}")
        for e in errs:
            print(f"  - {e}")
        return 1

    answers = None
    if args.answers is not None:
        answers = [x.strip() for x in args.answers.split(",") if x.strip()]
    if args.facts is not None:
        try:
            facts = parse_facts(args.facts)
        except Exception as e:  # noqa: BLE001
            print(f"[FAIL] --facts 解析失败: {e}", file=sys.stderr)
            return 2
        return run_facts(tree, facts)
    return run_tree(tree, answers, args.interactive)


if __name__ == "__main__":
    raise SystemExit(main())