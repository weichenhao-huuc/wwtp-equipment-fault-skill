# 案例：美国某现场 Marley 27T 冷却塔风机——传动轴与轮毂匹配标记错装导致 1X 振动偏高，重新匹配找正后消失

- 案例 id：`allied-marley-27t-driveshaft-2018`
- 作者：ALLIED Reliability（公司案例研究，未署个人作者）
- 标题：Case Study: Marley Model 27T Cooling Tower Fans
- 来源：ALLIED Reliability 公开案例 PDF（© 2018 ALLIED RELIABILITY；5 页）
- 年份：2018（原文未给具体事故事件日期，版权 2018）
- 原文 URL：https://cdn2.hubspot.net/hubfs/2515281/Resources/ALLIED~1.pdf
- 抓取日期：2026-12-29
- 来源性质：第三方可靠性/振动检测服务商应用案例（企业技术案例，非期刊、非业主公开报告；现场业主名称未写）
- 来源级别：L2 公开案例，**同品牌 Marley 但不同型号（27T，非 NC 系列）、现场匿名弱旁证；不计 Marley NC 型号级覆盖**
- 对象边界：美国某现场 Marley Model 27T 冷却塔风机：192 in 风扇、5 叶片、约 227 CPM；7.71/1 减速器（Geareducer）；4 极 60 HP、364TS 电机；Marley Series 175 Twin-Flex 传动轴/轮毂。不是任务 107 的 Marley NC 系列钢结构开式冷却塔，原文未写业主厂名/地点。

## 1. 设备与场景
- 现场多台 Marley Model 27T 冷却塔风机长期存在较高的 1X 电机转速频率（1800 CPM）振动峰值。
- 过去曾怀疑结构缺陷、轴弯曲或对中不良；因 1X 峰值反复出现，决定对电机、联轴器、传动轴做专项检查。

## 2. 故障现象
- Marley 27T 冷却塔风机历史振动数据持续出现高 1X 电机转速峰值（原文东塔约 0.368 in/s、南塔约 0.203 in/s；仅原文事件数值，不套用）。
- 振动突出在电机转频 1X，现场怀疑联轴器轮毂/传动轴安装不当。

## 3. 检查/原因
- 检查联轴器、传动轴和对中；传动轴和联轴器本体未发现损伤，但维护人员发现轮毂匹配标记错装（hubs were improperly matched）。
- 传动轴与轮毂是工厂平衡、匹配的一套组件；必须按匹配标记（match marks）对齐安装，才能保持轮毂和轴作为一个整体平衡。
- 第一台风机重新匹配轮毂并对中后，1X 振动峰值大幅下降；第二台（南塔）也发现相同轮毂匹配标记错装，重新匹配后 1X 峰值几乎消失。
- 现场还排查了另外 2 台同型风机。

## 4. 处置与结果
- 按匹配标记重新安装轮毂并对中；修改作业计划，要求 Marley Series 175 Twin-Flex 传动轴轮毂必须按匹配标记安装，并在做对中/平衡前先检查匹配标记。
- 建议对维护人员培训该安装错误模式。

## 5. 与 Marley NC 手册的对应与不套用
- 可旁证 `cooling-tower-marley-nc-fan-drive-vibration` c2 / `31-r4`（传动轴失衡或者轴联器磨损）：原文“high 1x motor running speed peaks”“the hubs were improperly matched”“The driveshaft and hubs are a balanced, matched set and must be installed with the match marks lined up to ensure that the hubs and the shaft remain a balanced unit.”；轮毂匹配标记错装导致传动轴—轮毂组件失衡，重新匹配后 1X 峰值大幅下降/消失；与手册“传动轴失衡”机理一致（手册修理也要求确保马达与减速机同轴、匹配标记对上）。**同品牌跨型号**（Marley 27T 非 NC），仅作弱旁证。
- 不挂 `31-r8`（减速器轴弯曲）：原文明确“no damage was found on either the shaft or the coupling”，仅轮毂匹配标记错装，不是轴弯曲。
- 不挂 `31-r6`（减速器轴承磨损）：原文未拆检减速器轴承，未报告轴承磨损。
- 不挂 `31-r3`（螺栓和帽螺栓松动）：原文未报告地脚/帽螺栓松动。
- 不挂 `31-r7`（马达失衡）：原文高 1X 峰值定位在传动轴—轮毂匹配错误，重新匹配后消失；未做电机空转再平衡。
- 不套用：不得把 192 in、5 叶片、227 CPM、7.71/1、60 HP、0.368/0.023/0.203/0.039 in/s 等数值写成 Marley NC 的风机规格或振动阈值；原文明说传动轴和联轴器无损伤，不能写成“联轴器磨损”。

## 6. 原文关键句
- “The Marley cooling tower fans onsite have historically shown high 1x motor running speed peaks at 1800 CPM.”
- “During the inspection, no damage was found on either the shaft or the coupling; however, the maintenance personnel did find that the hubs were improperly matched.”
- “The driveshaft and hubs are a balanced, matched set and must be installed with the match marks lined up to ensure that the hubs and the shaft remain a balanced unit.”
- “As before, the coupling hub match marks were found to be mismatched (Figure 5) and when corrected, the 1x motor running speed peak almost completely disappeared.”