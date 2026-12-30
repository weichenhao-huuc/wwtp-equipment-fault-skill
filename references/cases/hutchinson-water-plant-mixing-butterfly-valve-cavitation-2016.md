# 案例：美国堪萨斯州 Hutchinson 水厂混合蝶阀按夏季选型、冬季低负荷超设计压差汽蚀，加装抗汽蚀减压阀（跨品牌弱旁证）

- 案例 id：`hutchinson-water-plant-mixing-butterfly-valve-cavitation-2016`
- 作者：未署名（WaterWorld 页面未署作者；文中引述 Hutchinson 水务主管 Don Koci 与 Singer Valve 方案）
- 标题：Anti-Cav Control Valves Stop Cavitation Caused by Varying Summer, Winter Demand
- 来源：WaterWorld（水行业媒体）“Drinking Water > Treatment”
- 原文 URL：https://www.waterworld.com/drinking-water/treatment/article/16191380/anti-cav-control-valves-stop-cavitation-caused-by-varying-summer-winter-demand
- 发布日期：2016-05-01
- 来源性质：水行业媒体报道（具体水厂、设备、工况、故障、处置和结果齐全；文中涉及阀门厂商方案，非独立检测报告；L2 公开案例，跨品牌/跨行业/无型号，低置信弱旁证）
- 摘录日期：2026-12-30
- 适用边界：对象为美国堪萨斯州 Hutchinson 水厂（Kansas Water Plant）混合用蝶阀（mixing butterfly valves），供水规模 10 MGD，原水经 20 口井进入反渗透装置后与井水混合；对象不是 AVK Serie 756，也不是污水处理厂；原文未给蝶阀品牌、型号、口径、材质；仅作 AVK 手册 `8-r9`/`8-r10`“汽蚀/超出设计限值、运行数据改变 → 该蝶阀不适合作控制阀，换更合适阀型”的低置信弱旁证；不套用 90–50 psi/10 psi、10 MGD、2 年、20 英寸 Singer S106-PR-AC、41,000 用户等数值，不计型号级覆盖。

## 1. 设备与场景

Hutchinson 水厂从 20 口井抽水，送入反渗透水处理中心净化，再与井水混合以降低总溶解固体；水厂处理能力 10 MGD，服务约 41,000 居民和商业用户。水厂 2008 年建成，设计主要针对夏季高水需求，未针对冬季低水需求。

## 2. 故障现象、检查与处置

- 故障现象：原有混合蝶阀按夏季需求选型正确，但冬季低需求时会在阀上产生过大压降；进水压力在 90–50 psi 变化、出口压力约 10 psi，蝶阀发生严重汽蚀，结果是极大噪声和阀门仅使用 2 年就失效。
- 原因：水厂设计主要按夏季高需求，未按冬季低需求选型；低冬季流量下阀门前后压差过大，超出蝶阀设计工况，产生严重汽蚀。
- 处置：考虑过增设一套较小口径的冬季混合蝶阀，但需要改管道；最终选择在厂前设置带抗汽蚀内件的降压阀（PRV），由 PRV 承担主要压降，混合蝶阀仅用于流量微调；实际选用 20 英寸 Singer 减压阀（S106-PR-AC）。
- 结果：新 PRV 投用后，汽蚀产生的难以忍受噪声消失，流量和压力稳定可靠；城市不再需要每年或每两年更换阀门。

## 3. 与 AVK 756 手册的对应与不套用

- 可旁证 `8-r9`“Válvula operando más allá de sus límites de diseño（阀门运行超出设计限值）→ 蝶阀不适合作为控制阀，应更换为更合适的阀门类型”：原文明确水厂按夏季高需求设计、冬季低需求时蝶阀压降过大、严重汽蚀、2 年失效，属于运行工况超出设计范围导致汽蚀。
- 可旁证 `8-r10`“Cambio de los datos de funcionamiento（运行数据改变）”：原文明确原阀按夏季需求选型，冬季低需求工况改变后造成过大压降和汽蚀，属于运行数据/工况变化。
- 不挂 `8-r2`“阀门有异响—运行超出限值”：原文噪声是汽蚀引起的“extreme noise”，已归入汽蚀组 `8-r9`/`8-r10`；不重复拆到通用噪声组。
- 不挂 `8-r8`“阀座劣化/损坏”：原文只说阀门运行 2 年后失效、汽蚀严重，未明确拆检发现阀座磨损/损坏或更换密封件，不硬挂。
- 不挂 `8-r1`“安装位置不利导致阀内流动不良”：原文未指向弯头/安装位置问题，根因是冬季低负荷压差过大。
- 不挂 `8-r7`“阀门未完全关闭”：原文未提关闭不到位。
- 不套用：不得把 90–50 psi/10 psi、10 MGD、20 口井、41,000 用户、2 年失效、20 英寸 Singer S106-PR-AC、加装 PRV 的具体方案写成 AVK 756 的参数、处置或选型方案；跨品牌/跨行业/无型号，不计型号级覆盖。
- 处置差异：AVK 手册原文是“该蝶阀不适合作控制阀，应换更合适的阀门类型”；本案例并未再换一台蝶阀，而是加装抗汽蚀 PRV 承担主要压降、原蝶阀改作流量微调；只能旁证“工况超出蝶阀设计范围导致汽蚀、需改系统/阀型”，不能写成“换同型蝶阀即可”。

## 4. 原文关键句

- “When the plant was built in 2008, it was designed primarily for the high summer water demand and not the low winter demand.”
- “The original mixing butterfly valves were sized correctly for the summer demands, but in the low winter demand, it would drop too much pressure across these valves.”
- “With inlet pressure varying from 90 to 50 psi and outlet pressure at approximately 10 psi, the butterfly valves had severe cavitation.”
- “The result was extreme noise and failing valves after just two years.”
- “The simplest, most reliable, cost-effective solution was a Pressure Reducing Valve (PRV) with Anti-Cavitation trim in front of the plant. In this case, the PRV would take the main pressure drop while the mixing butterfly valves would be used for trimming the flow.”
- “Once the new PRV was put in place, the unbearable sound from cavitation was no longer present, and we now have consistent, reliable flow and pressure.”