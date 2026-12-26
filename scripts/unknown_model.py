#!/usr/bin/env python3
"""未知型号第一轮通用现场初筛（覆盖目录全部 8 大类 / 21 类型）。

只输出通用可观察检查项，不引用具体系列/型号的 cause、阈值或案例。
确认型号后应改用 lookup.py + triage.py。
"""
import sys

SAFETY_STOP = (
    "CJJ 60-2011 3.2.5：水泵运行中发现下列情况时，必须立即停机："
    "1 水泵发生断轴故障；2 电机发生严重故障；3 突然发生异常声响或振动；"
    "4 轴承温升过高；5 电压表、电流表、流量计的显示值过低或过高；"
    "6 机房进（出）水管道、闸阀发生大量漏水。"
)
SAFETY_LIFT = (
    "CJJ 60-2011 3.2.6-3：起吊和吊放潜水泵时，严禁直接牵提泵的电缆。"
)

# type_id: (name, status, checks dict, media, safety)
PUMP_LOW_FLOW = [
    "泵是否在转：贴近听声音、看出水脉动；完全没声音就转电气/控制柜检查（由电工做）。",
    "出口阀是否全开、出水管是否漏水或堵塞；出口压力低还是高。",
    "集水井液位是否足够，泵入口有没有漩涡或明显吸空气。",
    "入口格栅/滤网是否堵塞；吊泵后看叶轮有没有纤维、塑料袋等缠绕。",
    "吊泵后看叶轮、蜗壳/耐磨板是否磨损、间隙是否变大。",
    "是否近期维修过电气或换过相；有电流表就看电流偏高还是偏低。",
]
PUMP_NO_START = [
    "先看电源/控制柜/保护器是否动作，复位和电气检查由电工做，不要反复强制启动。",
    "看液位/浮球/液位计是否误动作。",
    "断电挂牌后盘动叶轮，看是否卡死或被杂物塞住。",
    "查绕组、电缆、缺相由合格电工测；不要带电打开接线盒。",
]
PUMP_TRIP = [
    "先停机断电，不强行复位合闸。",
    "查是否叶轮卡滞、过载、缺相、进水/绝缘下降；绝缘测试由电工做。",
    "查热保护/断路器整定是否合适；不要反复试启。",
]
PUMP_NOISE = [
    "听是平稳嗡嗡声、金属摩擦声、振动声还是间歇喘振；是否吸入空气/汽蚀。",
    "看叶轮是否缠绕杂物、磨损，轴承/自动耦合/安装是否松动。",
    "问是否近期动过电气或换相（排除转向异常）。",
]
PUMP_LEAK = [
    "停泵断电，检查油室、密封、电缆外观是否进油/进水或乳化。",
    "绝缘测试由合格电工做；不要带电检查。",
    "需要吊泵拆检密封和轴承，吊泵用吊环/吊链，严禁拉电缆。",
]

TYPE_CARDS = {
    "pump_sub": {
        "name": "潜水排污泵（未确认系列/型号）",
        "status": "active",
        "low_flow": PUMP_LOW_FLOW,
        "no_start": PUMP_NO_START,
        "trip": PUMP_TRIP,
        "noise": PUMP_NOISE,
        "leak": PUMP_LEAK,
        "media": "拍铭牌（品牌/系列/型号/功率/电压/频率）、控制柜、吊出后的叶轮/蜗壳照片；拿到型号后再按对应系列追问树继续。",
        "safety": SAFETY_STOP + "\n" + SAFETY_LIFT,
    },
    "pump_cutting": {
        "name": "切割型潜水排污泵（未确认系列/型号）",
        "status": "active",
        "low_flow": PUMP_LOW_FLOW[:-2] + [
            "吊泵后检查切割刀盘/刀片是否被长纤维、布条缠绕或刀口磨损、卡死。",
            "是否近期维修过电气或换过相；有电流表就看电流偏高还是偏低。",
        ],
        "no_start": PUMP_NO_START + ["断电挂牌后盘动叶轮和切割刀盘，看是否被纤维卡死。"],
        "trip": PUMP_TRIP,
        "noise": PUMP_NOISE,
        "leak": PUMP_LEAK,
        "media": "拍铭牌（品牌/系列/型号/功率/电压/频率）、控制柜、吊出后的叶轮/切割刀盘/蜗壳照片；拿到型号后再按对应系列追问树继续。",
        "safety": SAFETY_STOP + "\n" + SAFETY_LIFT,
    },
    "pump_screw": {
        "name": "螺杆泵（未确认系列/型号）",
        "status": "planned",
        "checks": [
            "停机断电：查橡胶定子/转子是否磨损、干转、过热烧损；料斗/吸入侧是否缺料或堵塞。",
            "查出口压力、阀门/管路是否堵塞或憋压；联轴器/万向节/轴封是否泄漏。",
            "查转速/变频器/电机电流；禁止干转，拆检前先隔离物料并泄压。",
            "拍铭牌（品牌/系列/型号/功率/转速）、控制柜、定子/转子照片。",
        ],
        "media": "拍铭牌、控制柜、定子/转子/轴封照片；该类型目前目录已建但条目未收录，不能套用其他泵型结论。",
        "safety": "停机断电挂牌并隔离物料；拆检前泄压，橡胶定子/转子检查由设备人员按规程做。",
    },
    "pump_dosing": {
        "name": "计量泵/加药泵（未确认系列/型号）",
        "status": "planned",
        "checks": [
            "查药箱液位、进出口阀门、药管过滤器/单向阀是否堵塞或进气。",
            "查泵头隔膜/柱塞/密封是否泄漏、冲程/频率设定是否被改动。",
            "查背压阀/止回阀/排气口；停泵后隔离药剂再拆泵头，注意药液防护。",
            "拍铭牌（品牌/系列/型号/流量/压力）、控制柜/加药管路照片。",
        ],
        "media": "拍铭牌、泵头/隔膜、加药管路和过滤器照片；该类型目前目录已建但条目未收录。",
        "safety": "停泵断电，关闭进出口阀并泄压；接触药液按化学品防护，不要带电拆泵头。",
    },
    "screen_bar": {
        "name": "格栅机（回转式/阶梯式/链条式，未确认型号）",
        "status": "active",
        "checks": [
            "停机断电挂牌；栅条/耙齿间是否有大块杂物或纤维缠绕。",
            "链条是否跑偏/张紧异常，耙齿是否变形/缺损，行程限位/过载保护是否动作。",
            "清理杂物用工具，禁止手伸入栅渠；拍铭牌确认型号后再查对应条目。",
        ],
        "media": "拍铭牌（品牌/系列/型号/功率等）、控制柜、栅条/耙齿和链条照片；拿到型号后再按对应系列追问树继续。",
        "safety": "停机断电挂牌；清理栅条/耙齿杂物用工具，禁止手伸入栅渠。",
    },
    "screen_drum": {
        "name": "转鼓格栅（未确认系列/型号）",
        "status": "planned",
        "checks": [
            "停机断电挂牌；转鼓滤网/栅缝是否被纤维、杂物堵塞。",
            "冲洗水/喷淋压力是否不足，喷头是否堵塞。",
            "转鼓驱动是否过载/卡阻，内部螺旋输送或排渣口是否堵塞。",
            "拍铭牌（品牌/系列/型号/功率/栅缝）、控制柜和转鼓照片。",
        ],
        "media": "拍铭牌、控制柜、转鼓滤网和排渣口照片；该类型目前目录已建但条目未收录。",
        "safety": "停机断电挂牌；禁止手伸入转鼓/栅槽，清理堵料用工具并由设备人员操作。",
    },
    "blower_roots": {
        "name": "罗茨鼓风机（未确认系列/型号）",
        "status": "active",
        "checks": [
            "停机检查：入口过滤器/消音器是否堵塞，出口阀门/止回阀/安全阀状态。",
            "查油位/油质、皮带/联轴器、转向；基础/联轴器是否松动。",
            "看排气压力是否异常、管道是否泄漏；电机电流由电工测。",
        ],
        "media": "拍铭牌（品牌/系列/型号/功率/转速）、控制柜、皮带/联轴器/油位照片；拿到型号后再按对应系列追问树继续。",
        "safety": "风机异常声/过热/振动先停机断电，电气和转向由合格电工查；禁止反转运行。",
    },
    "blower_centrifugal": {
        "name": "离心鼓风机/空气悬浮鼓风机（未确认系列/型号）",
        "status": "planned",
        "checks": [
            "停机断电：查入口过滤器/消音器是否堵塞，出口阀门/止回阀/安全阀和放空阀状态。",
            "查润滑油位/油质、轴承温度/振动监测、冷却系统是否正常。",
            "查皮带/联轴器、转向、变频器报警；高速风机禁止超速/反转运行。",
            "拍铭牌（品牌/系列/型号/功率/转速）、控制柜、轴承/油位照片。",
        ],
        "media": "拍铭牌、控制柜、轴承/油位/过滤器照片；该类型目前目录已建但条目未收录。",
        "safety": "停机断电；高速旋转部件停稳前不要开箱，电气/变频器由合格电工检查。",
    },
    "surface_aerator": {
        "name": "表面曝气机（未确认系列/型号）",
        "status": "planned",
        "checks": [
            "停机断电；查叶轮/转刷是否缠绕杂物、叶片变形或缺失。",
            "查浮筒/固定绳索/支架是否松动、倾斜，液位是否合适。",
            "查减速机油位/轴承/振动、电机过载和电缆密封。",
            "拍铭牌（品牌/系列/型号/功率/转速）、控制柜、叶轮/转刷照片。",
        ],
        "media": "拍铭牌、控制柜、叶轮/转刷和浮筒照片；该类型目前目录已建但条目未收录。",
        "safety": "停机断电；水上/池边作业按落水防护和有限空间规程，禁止带电下水。",
    },
    "sludge_scraper": {
        "name": "刮泥机（中心/周边传动，未确认系列/型号）",
        "status": "planned",
        "checks": [
            "停机断电挂牌；查行走轮/轨道/中心驱动/链条是否卡阻、过载或跑偏。",
            "查桁架/刮板是否变形、卡泥，底部泥斗/排泥管是否堵塞。",
            "查限位/行走控制、减速机油位、电缆卷筒；严禁下池，必须按有限空间规程。",
            "拍铭牌（品牌/系列/型号/功率）、控制柜、刮板/轨道照片。",
        ],
        "media": "拍铭牌、控制柜、刮板/轨道/驱动照片；该类型目前目录已建但条目未收录。",
        "safety": "停机断电挂牌；禁止下池，清池/检修按有限空间作业规程。",
    },
    "sludge_suction": {
        "name": "吸泥机（未确认系列/型号）",
        "status": "planned",
        "checks": [
            "停机断电挂牌；查吸泥管/虹吸管/排泥槽是否堵塞或漏气。",
            "查行走轮/轨道/驱动是否卡阻、过载，限位是否正常。",
            "查真空/虹吸形成条件、排泥阀开度、泥位；严禁下池，按有限空间规程。",
            "拍铭牌（品牌/系列/型号/功率）、控制柜、吸泥管照片。",
        ],
        "media": "拍铭牌、控制柜、吸泥管/行走驱动照片；该类型目前目录已建但条目未收录。",
        "safety": "停机断电挂牌；禁止下池，清池/检修按有限空间作业规程。",
    },
    "dewatering": {
        "name": "污泥脱水设备（带式/板框/离心/叠螺，未确认系列/型号）",
        "status": "planned",
        "checks": [
            "停机断电：查进泥/加药/絮凝是否正常，进泥浓度和加药量是否突变。",
            "查滤布/滤板/转鼓/叠螺环/螺旋是否堵塞、跑偏、磨损，冲洗水是否畅通。",
            "查滤液回流/排泥口/泥饼出口是否堵，液压站/差速器/油位/轴承/振动/过载是否正常。",
            "拍铭牌（品牌/系列/型号/功率/处理量）、控制柜、滤布/滤板/转鼓/螺旋照片。",
        ],
        "media": "拍铭牌、控制柜、滤布/滤板/转鼓/叠螺环/螺旋照片；该类型目前目录已建但条目未收录。",
        "safety": "停机断电挂牌；进入脱水机腔体/平台按有限空间和防坠落规程，清理堵料用工具。",
    },
    "mixer_sub": {
        "name": "潜水搅拌器/推流器（未确认系列/型号）",
        "status": "planned",
        "checks": [
            "停机断电挂牌；查叶轮/桨叶是否缠绕纤维、变形或松脱，推流/搅拌是否明显减弱。",
            "查导杆/吊链/固定是否松动，池底积泥/杂物是否卡住叶轮。",
            "查油室/密封/减速机油位、电缆密封、电机过载/绝缘（电工测）。",
            "拍铭牌（品牌/系列/型号/功率/转速）、控制柜、叶轮/桨叶照片。",
        ],
        "media": "拍铭牌、控制柜、叶轮/桨叶和导杆固定照片；该类型目前目录已建但条目未收录。",
        "safety": "停机断电挂牌；严禁带电下池，必须按有限空间作业规程，吊装用专用吊点。",
    },
    "mixer": {
        "name": "搅拌机（立式/桨式，未确认系列/型号）",
        "status": "planned",
        "checks": [
            "停机断电挂牌；查桨叶是否缠绕纤维、变形、松脱或刮池壁。",
            "查减速机油位/渗漏、轴承温度/振动、联轴器/长轴是否偏摆。",
            "查电机过载/缺相/电缆；池内清泥/检修按有限空间规程。",
            "拍铭牌（品牌/系列/型号/功率/转速）、控制柜、桨叶/减速机照片。",
        ],
        "media": "拍铭牌、控制柜、桨叶/减速机照片；该类型目前目录已建但条目未收录。",
        "safety": "停机断电挂牌；严禁带电下池，必须按有限空间作业规程。",
    },
    "conveyor": {
        "name": "输送设备（螺旋/皮带输送机，未确认系列/型号）",
        "status": "planned",
        "checks": [
            "停机断电挂牌；查槽体/输送带是否堵料、栅渣或泥饼卡住。",
            "查螺旋叶片/皮带是否磨损、跑偏，托辊/滚筒/张紧/扫料板是否正常。",
            "查落料口/卸料口是否堵塞、减速机油位、电机是否过载。",
            "拍铭牌（品牌/系列/型号/功率）、控制柜、螺旋/皮带照片。",
        ],
        "media": "拍铭牌、控制柜、螺旋/皮带和落料口照片；该类型目前目录已建但条目未收录。",
        "safety": "停机断电挂牌；禁止手伸入槽体/皮带滚筒，清理堵料用工具并由设备人员操作。",
    },
    "valve": {
        "name": "阀门与闸门（闸阀/蝶阀/止回阀/闸门启闭机，未确认系列/型号）",
        "status": "planned",
        "checks": [
            "先确认工艺是否允许关闭/开启，避免憋压、溢流或水锤；严禁带压拆卸。",
            "查阀位/闸位开度指示、手轮/电动执行器/丝杆是否卡死或空转。",
            "查密封面是否泄漏、异物卡住、止回阀是否卡住不回关。",
            "查电动/气动执行器电源、气源、限位和过载；拍铭牌和阀位照片。",
        ],
        "media": "拍铭牌（品牌/系列/型号/口径/压力等级）、执行器/阀位照片；该类型目前目录已建但条目未收录。",
        "safety": "操作前确认工艺允许；带压管道严禁拆卸阀门，电动执行器断电挂牌后检修。",
    },
}


# 细分类型的通用卡片（共用同一套通用检查项，只是名称不同）
for _tid, _nm in {
    "dewatering_belt": "带式压滤机（未确认系列/型号）",
    "dewatering_plate": "板框压滤机（未确认系列/型号）",
    "dewatering_decanter": "离心脱水机（卧螺沉降离心机，未确认系列/型号）",
    "dewatering_screw": "叠螺脱水机（未确认系列/型号）",
}.items():
    TYPE_CARDS[_tid] = dict(TYPE_CARDS["dewatering"])
    TYPE_CARDS[_tid]["name"] = _nm
for _tid, _nm in {
    "conveyor_screw": "螺旋输送机（未确认系列/型号）",
    "conveyor_belt": "皮带输送机（未确认系列/型号）",
}.items():
    TYPE_CARDS[_tid] = dict(TYPE_CARDS["conveyor"])
    TYPE_CARDS[_tid]["name"] = _nm
for _tid, _nm in {
    "valve_gate": "阀门（闸阀/蝶阀/止回阀，未确认系列/型号）",
    "valve_penstock": "闸门与启闭机（未确认系列/型号）",
}.items():
    TYPE_CARDS[_tid] = dict(TYPE_CARDS["valve"])
    TYPE_CARDS[_tid]["name"] = _nm


def classify_type(text: str):
    # ordered specific -> generic
    if any(k in text for k in ("转鼓格栅", "转鼓", "鼓形格栅", "圆筒格栅", "内进流格栅", "细格栅转鼓")):
        return "screen_drum"
    if any(k in text for k in ("格栅", "齿耙", "栅条", "耙齿", "清污机")):
        return "screen_bar"
    if any(k in text for k in ("表面曝气", "曝气机", "表曝机", "表曝", "倒伞", "转刷", "曝气叶轮")):
        return "surface_aerator"
    if any(k in text for k in ("离心鼓风机", "空气悬浮", "磁悬浮", "蜗壳式鼓风机", "高速鼓风机")):
        return "blower_centrifugal"
    if any(k in text for k in ("罗茨", "三叶罗茨", "三叶风机")):
        return "blower_roots"
    if any(k in text for k in ("鼓风机", "风机", "风量", "排气压力")):
        return "blower_roots"
    if any(k in text for k in ("吸泥机", "吸泥管", "虹吸")):
        return "sludge_suction"
    if any(k in text for k in ("刮泥机", "刮泥", "中心传动", "周边传动", "桁架")):
        return "sludge_scraper"
    if any(k in text for k in ("离心脱水", "卧螺", "沉降离心", "离心机")):
        return "dewatering_decanter"
    if any(k in text for k in ("板框", "压滤板")):
        return "dewatering_plate"
    if any(k in text for k in ("带式压滤", "带式脱水", "滤布")):
        return "dewatering_belt"
    if any(k in text for k in ("叠螺",)):
        return "dewatering_screw"
    if any(k in text for k in ("脱水机", "压滤", "泥饼", "含水率")):
        return "dewatering"
    if any(k in text for k in ("潜水搅拌", "推流器", "推流搅拌")):
        return "mixer_sub"
    if any(k in text for k in ("搅拌机", "桨叶", "立式搅拌")):
        return "mixer"
    if any(k in text for k in ("计量泵", "加药泵")):
        return "pump_dosing"
    if any(k in text for k in ("螺杆泵", "橡胶定子")):
        return "pump_screw"
    # 泵类优先于“阀门/管道”上下文词（例如“泵出口阀门全开”）
    if any(k in text for k in ("切割泵", "切割型", "刀盘", "切碎泵", "切刀", "切割刀")):
        return "pump_cutting"
    if any(k in text for k in ("潜水泵", "潜污泵", "水泵", "泵", "出水", "流量", "扬程", "叶轮", "油室", "嗡嗡")):
        return "pump_sub"
    if any(k in text for k in ("螺旋输送", "无轴螺旋")):
        return "conveyor_screw"
    if any(k in text for k in ("皮带输送", "输送带", "皮带机")):
        return "conveyor_belt"
    if any(k in text for k in ("输送机",)):
        return "conveyor"
    if any(k in text for k in ("闸门", "启闭机", "丝杆")):
        return "valve_penstock"
    if any(k in text for k in ("阀门", "闸阀", "蝶阀", "止回阀", "球阀", "手轮", "执行器")):
        return "valve_gate"
    return "unknown"


def classify_symptom(text: str) -> str:
    if any(k in text for k in ("漏电", "触电", "冒烟", "焦糊", "焦味", "水淹", "涌水")):
        return "emergency"
    if any(k in text for k in ("出水小", "出水量小", "出水很少", "出水很小", "出水少", "出水不足",
                               "流量小", "流量不足", "压力低", "扬程低", "风量不足", "风量小", "吸力不足", "抽不上")):
        return "low_flow"
    if any(k in text for k in ("不转", "不启动", "不能启动", "没反应", "无法启动", "不动")):
        return "no_start"
    if any(k in text for k in ("跳闸", "热保护", "停机", "保护动作", "过载", "卡死", "卡阻")):
        return "trip"
    if any(k in text for k in ("噪声", "噪音", "振动", "异响", "声音", "撞击")):
        return "noise"
    if any(k in text for k in ("漏油", "漏水", "漏泥", "漏药", "乳化", "进水", "密封")):
        return "leak"
    return "generic"


def main():
    text = " ".join(sys.argv[1:]).strip()
    if not text:
        print('用法：python scripts/unknown_model.py "<现场描述>"')
        return 2
    tid = classify_type(text)
    sym = classify_symptom(text)
    print("== 未知型号第一轮通用现场初筛 ==")
    if tid == "unknown":
        print("目前只能定位到：未识别设备（不在已建目录中）")
        print(f"用户描述：{text}")
        print("说明：不确定设备类型时不要猜；先问现场位置和外观（装在哪个池/渠/管道、长什么样、干什么用）。")
        print("先查这几项：")
        print("1. 描述安装位置（集水井/进水泵房/提升泵房/调节池/污泥脱水机房/加药间/管道等）。")
        print("2. 描述外观和动作（有没有电机/叶轮/皮带/链条/阀门/手轮/滤布/螺旋等）。")
        print("3. 拍整机铭牌和现场照片，再跑 resolve.py 定位设备大类。")
        print("\n安全提示：不确定设备类型时不要带电拆检；涉及有限空间、吊装或电气检查按现场规程并由合格人员执行。")
        return 0
    card = TYPE_CARDS[tid]
    status_label = "已收录系列（但具体型号未知）" if card["status"] == "active" else "目录已建、具体条目未收录"
    print(f"目前只能定位到：{card['name']}（{status_label}）")
    print(f"用户描述：{text}")
    print("说明：未确认品牌/系列/型号，以下是现场可观察检查项，不是型号级故障结论；不引用任何具体条目的原因或阈值。")
    if card["status"] != "active":
        print("注意：该类型目前没有具体故障条目，以下只是通用现场初筛和安全提示，不能套用其他设备/系列结论。")
    if sym == "emergency":
        print("\n先按安全红线处理：出现漏电/触电/冒烟/焦糊味/水淹时，立即停机断电并撤离人员；不要做设备识别或排故追问。")
        print(SAFETY_STOP)
        print(SAFETY_LIFT)
        return 0
    if "checks" in card:
        checks = card["checks"]
    elif sym in card:
        checks = card[sym]
    else:
        checks = card.get("generic", card.get("low_flow", []))
    print("\n先查这几项：")
    for i, item in enumerate(checks, 1):
        print(f"{i}. {item}")
    print("\n还需要：" + card["media"])
    print("\n" + card["safety"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())