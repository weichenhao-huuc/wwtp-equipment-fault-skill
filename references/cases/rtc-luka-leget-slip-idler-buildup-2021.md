# 塞尔维亚 RTC Luka Leget 河港带式输送机配重过轻打滑与托辊粘料跑偏

- 案例 id：`rtc-luka-leget-slip-idler-buildup-2021`
- 来源：Dragan Živanić、Atila Zelić、Mirko Katona《Problems and Solutions in the Operation of Belt Conveyors in the River Port RTC Luka Leget》，IMK-14 – Research & Development in Heavy Machinery，27(2021)1，EN 1–8
- 页面时间：2021
- 原文 URL：https://scispace.com/pdf/problems-and-solutions-in-the-operation-of-belt-conveyors-in-v26sayh9wg.pdf
- 来源性质：公开期刊论文（IMK-14，2021 年第 27 卷第 1 期，EN 1–8）
- 来源级别：L2 公开案例，**跨行业、跨品牌、无型号，弱旁证；不计型号级覆盖**
- 抓取日期：2026-12-29
- 适用设备边界：塞尔维亚 RTC Luka Leget 河港 3 条散货带式输送机（含 55.5 m、20° 倾斜移动带机），不是 Martin Sprocket & Gear CEMA 带式输送机；只取“配重 700 kg 不足→所需 1450 kg→驱动滚筒打滑”和“回程托辊粘料不均→胶带横向跑偏”的机理旁证，不套带宽、带速、张紧力等数值。

## 1. 设备与场景
- 塞尔维亚 Sremska Mitrovica 河港 RTC Luka Leget，3 条砾石转运带式输送机：倾斜移动带机（长 55.5 m、倾角 20°、带速 1.63 m/s、配重张紧、30 kW）、可逆带机（33.7 m、1.58 m/s、螺杆张紧、7.5 kW）等。
- 带机原缺少回程清扫器，部分托辊不转、导料板贴带，现场存在张紧配重不足和回程积料。

## 2. 故障现象
- 倾斜带机输送湿砾石时，驱动滚筒处胶带打滑；返程物料在胶带上向后滑。
- 3 条输送机胶带均出现横向跑偏/偏移。
- 张紧滚筒与轴连接焊缝多次断裂；回程托辊粘料、部分支承托辊不转、胶带磨损。

## 3. 检查/原因
- 计算得倾斜带机所需张力 11.2 kN；计入导料板等附加阻力后需配重 1450 kg；现场称得配重仅 700 kg（混凝土密度换算），因此判定驱动滚筒打滑的原因为配重过轻，需要增加 750 kg 混凝土板才能达到所需张力。
- 回程侧未清带，物料粘在回程托辊上且粘附不均，是胶带横向跑偏的原因之一；另有托辊转阻不一致、缺纠偏托辊、导辊损坏等原因。

## 4. 处置与结果
- 建议增加混凝土配重 750 kg、安装弹簧刀型/刷式清扫器、加装纠偏托辊、更换损坏托辊并统一托辊新旧，以降低阻力、恢复张紧力。
- 论文为现场检测+计算+改进建议，未报告改造后运行时间或量化效果；原文配重调整数值来自设计计算，尚未见改造后复测。

## 5. 与手册的对应与不套用
- 可旁证机理：配重质量低于张力计算所需，胶带与驱动滚筒之间张力不足导致打滑，对应 `belt-slip` 的“配重过轻”（`72-r6-c7`）；回程托辊上物料粘附不均使胶带横向移动，对应 `specific-idlers-runoff` 的“物料粘结积料”（`72-r5-c21`）。只作 B 级低置信机理旁证。
- 不套用：原文为河港砾石转运带机，不是 Martin CEMA 带机；不套 55.5 m、20°、1.63 m/s、11.2 kN、700/750/1450 kg 等数值；原文未将跑偏定位到单个特定托辊，只描述 3 条带机整体横向移动，故 `specific-idlers-runoff` 仅作机理旁证；不计型号级覆盖。

## 6. 原文关键句
- “By calculating the inclined conveyor, it was found that the required tensile force is 11,2 kN. Taking into account the additional resistances that occur with weight guides, it was concluded that a weight of 1450 kg is required for the conveyor to function properly.”
- “As a weight of 700 kg was placed on the inclined conveyor, it was determined that the cause of the belt slip on the drive pulley was a light weight and that it was necessary to add concrete plates with a total mass of 750 kg in order for the conveyor tensile force to be at the required level.”
- “The lack of cleaning of the belt on the return side is a big problem because the material sticks to return idlers. The material does not stick evenly to idlers, which additionally causes the belt to move sideways. Figure 18.”
- “The belt moves sideways on all three conveyors.”
