#!/usr/bin/env python3
"""未知型号第一轮通用现场初筛。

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


def classify_device(text: str) -> str:
    if any(k in text for k in ("格栅", "齿耙", "栅条", "耙齿", "清污机", "链条")):
        return "格栅机"
    if any(k in text for k in ("罗茨", "鼓风机", "风机", "风量", "排气压力")):
        return "罗茨鼓风机"
    if any(k in text for k in ("泵", "出水", "流量", "扬程", "叶轮", "密封", "油室")):
        return "潜水排污泵（含切割型，未确认系列/型号）"
    return "未识别设备"


def classify_symptom(text: str) -> str:
    if any(k in text for k in ("漏电", "触电", "冒烟", "焦糊", "焦味", "水淹", "涌水")):
        return "emergency"
    if any(k in text for k in ("出水小", "出水量小", "出水很少", "出水很小", "出水少", "出水不足", "流量小", "流量不足", "压力低", "扬程低")):
        return "low_flow"
    if any(k in text for k in ("不转", "不启动", "不能启动", "没反应", "无法启动")):
        return "no_start"
    if any(k in text for k in ("跳闸", "热保护", "停机", "保护动作", "过载")):
        return "trip"
    if any(k in text for k in ("噪声", "噪音", "振动", "异响", "声音")):
        return "noise"
    if any(k in text for k in ("漏油", "进水", "乳化", "密封")):
        return "leak"
    if any(k in text for k in ("风量不足", "压力突然上升", "过热")):
        return "blower_abnormal"
    return "generic"


def pump_checks(sym: str):
    if sym == "low_flow":
        return [
            "泵是否在转：贴近听声音、看出水脉动；完全没声音就转电气/控制柜检查（由电工做）。",
            "出口阀是否全开、出水管是否漏水或堵塞；出口压力低还是高。",
            "集水井液位是否足够，泵入口有没有漩涡或明显吸空气。",
            "入口格栅/滤网是否堵塞；吊泵后看叶轮有没有纤维、塑料袋等缠绕。",
            "吊泵后看叶轮、蜗壳/耐磨板是否磨损、间隙是否变大。",
            "是否近期维修过电气或换过相；有电流表就看电流偏高还是偏低。",
        ]
    if sym == "no_start":
        return [
            "先看电源/控制柜/保护器是否动作，复位和电气检查由电工做，不要反复强制启动。",
            "看液位/浮球/液位计是否误动作。",
            "断电挂牌后盘动叶轮，看是否卡死或被杂物塞住。",
            "查绕组、电缆、缺相由合格电工测；不要带电打开接线盒。",
        ]
    if sym == "trip":
        return [
            "先停机断电，不强行复位合闸。",
            "查是否叶轮卡滞、过载、缺相、进水/绝缘下降；绝缘测试由电工做。",
            "查热保护/断路器整定是否合适；不要反复试启。",
        ]
    if sym == "noise":
        return [
            "听是平稳嗡嗡声、金属摩擦声、振动声还是间歇喘振；是否吸入空气/汽蚀。",
            "看叶轮是否缠绕杂物、磨损，轴承/自动耦合/安装是否松动。",
            "问是否近期动过电气或换相（排除转向异常）。",
        ]
    if sym == "leak":
        return [
            "停泵断电，检查油室、密封、电缆外观是否进油/进水或乳化。",
            "绝缘测试由合格电工做；不要带电检查。",
            "需要吊泵拆检密封和轴承，吊泵用吊环/吊链，严禁拉电缆。",
        ]
    return [
        "先描述设备装在哪个位置（集水井/进水泵房/提升泵房/调节池等）、长什么样。",
        "看泵是否在转、出口阀/压力/管路、液位/吸气、入口格栅。",
        "拍铭牌确认品牌/系列/型号后再进入具体系列追问树。",
    ]


def blower_checks(sym: str):
    if sym == "blower_abnormal":
        return [
            "先停机检查；入口过滤器/消音器是否堵塞，出口阀门/止回阀/安全阀状态。",
            "查油位/油质、皮带/联轴器、转向；基础/联轴器是否松动。",
            "看排气压力是否异常、管道是否泄漏；电机电流由电工测。",
        ]
    return [
        "入口过滤器、出口阀门/安全阀、油位/油质、皮带/联轴器、转向、排气压力逐项看。",
        "风机异常声/过热先停机；电气和转向由电工查，禁止反转运行。",
        "拍铭牌确认系列/型号后再进入具体系列追问树。",
    ]


def screen_checks(sym: str):
    return [
        "停机断电挂牌；栅条/耙齿间是否有大块杂物或纤维缠绕。",
        "链条是否跑偏/张紧异常，耙齿是否变形/缺损，行程限位/过载保护是否动作。",
        "清理杂物用工具，禁止手伸入栅渠；拍铭牌确认型号后再查对应条目。",
    ]


def main():
    text = " ".join(sys.argv[1:]).strip()
    if not text:
        print('用法：python scripts/unknown_model.py "<现场描述>"')
        return 2
    device = classify_device(text)
    sym = classify_symptom(text)
    print("== 未知型号第一轮通用现场初筛 ==")
    print(f"目前只能定位到：{device}")
    print(f"用户描述：{text}")
    print("说明：未确认品牌/系列/型号，以下是现场可观察检查项，不是型号级故障结论；不引用任何具体条目的原因或阈值。")
    if sym == "emergency":
        print("\n先按安全红线处理：出现漏电/触电/冒烟/焦糊味/水淹时，立即停机断电并撤离人员；不要做设备识别或排故追问。")
        print(SAFETY_STOP)
        print(SAFETY_LIFT)
        return 0
    if device.startswith("格栅机"):
        checks = screen_checks(sym)
        media = "还需要：拍铭牌（品牌/系列/型号/功率等）、控制柜、栅条/耙齿和链条照片；拿到型号后再按对应系列追问树继续。"
        safety = "安全提示：停机断电挂牌；清理栅条/耙齿杂物用工具，禁止手伸入栅渠。"
    elif device == "罗茨鼓风机":
        checks = blower_checks(sym)
        media = "还需要：拍铭牌（品牌/系列/型号/功率/转速）、控制柜、皮带/联轴器/油位照片；拿到型号后再按对应系列追问树继续。"
        safety = "安全提示：风机异常声/过热/振动先停机断电，电气和转向由合格电工查；禁止反转运行。"
    elif device.startswith("潜水排污泵"):
        checks = pump_checks(sym)
        media = "还需要：拍铭牌（品牌/系列/型号/功率/电压/频率）、控制柜、吊出后的叶轮/蜗壳照片；拿到型号后再按对应系列追问树继续。"
        safety = SAFETY_STOP + "\n" + SAFETY_LIFT
    else:
        checks = pump_checks("generic")
        media = "还需要：先确认装在哪个位置、长什么样；拍铭牌/设备外观照片后再定位设备大类。"
        safety = "安全提示：不确定设备类型时不要带电拆检；涉及有限空间、吊装或电气检查按现场规程并由合格人员执行。"
    print("\n先查这几项：")
    for i, item in enumerate(checks, 1):
        print(f"{i}. {item}")
    print("\n" + media)
    print("\n" + safety)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())