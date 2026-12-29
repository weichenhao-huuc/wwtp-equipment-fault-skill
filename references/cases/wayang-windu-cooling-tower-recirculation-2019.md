# 案例：印尼 Wayang Windu 地热电站 1 号冷却塔——塔高不足致排风回流、进塔湿球温度升高，加高风筒后逼近温度下降

- 案例 id：`wayang-windu-cooling-tower-recirculation-2019`
- 作者：Amri Zein、Mahendra Kuntoaji（Star Energy Geothermal (Wayang Windu) Ltd., Pangalengan, Bandung, West Java, Indonesia）
- 标题：Modification of Unit 1 Cooling Tower (CT) to Improve the CT Performance in Star Energy Geothermal (Wayang Windu) Ltd
- 会议：Proceedings 41st New Zealand Geothermal Workshop, Auckland, New Zealand, 25-27 November 2019（6 页）
- 年份：2019
- 原文 URL：https://worldgeothermal.org/pdf/IGAstandard/NZGW/2019/008.pdf
- 抓取日期：2026-12-29
- 来源性质：行业学术会议论文（新西兰地热研讨会，公开 PDF）
- 来源级别：L2 公开案例，**跨品牌、跨结构（地热电站机械通风冷却塔，原文 1 号塔品牌/型号未明）弱旁证；不计 Marley NC 型号级覆盖**
- 对象边界：印尼西爪哇 Wayang Windu 地热电站 1 号机组冷却塔（2000 年投运）；1 号塔风筒仅 6 ft 高、直竖面板，位于山区多雾/乱风环境，排出的湿热空气被乱风压回塔内形成羽流回流（plume recirculation）。原文比较齿轮箱时提到 Marley 4000（作为备选齿轮箱之一），1 号塔本体/风机品牌型号未写，不能据此认定 1 号塔为 Marley NC。

## 1. 设备与场景
- Wayang Windu 地热电站 1 号机组冷却塔，2000 年投运；厂址位于山区，冷却塔受山区乱风影响。
- 1 号塔原设计风筒高度仅 6 ft，直竖面板，速度恢复不足；排出的热羽流易被乱风下压回塔内，造成回流。

## 2. 故障现象
- 羽流回流使进入冷却塔的湿球温度升高（entering wet bulb temperature increases），降低冷却塔性能（CT performance 下降）。
- 2 号机组冷却塔 2009 年投运，1 号塔冷却性能受回流影响明显。

## 3. 检查/原因
- 原文 1.1 节明确：山区乱风把冷却塔排出的热空气（exiting plume/hot air）压回塔内，增加进塔湿球温度，这一现象称为 recirculation；进塔湿球温度升高又降低冷却塔性能。
- 2011 年将 1 号塔风筒更换为更高版本，并优化风筒设计以提高风机叶片效率；性能试验显示逼近温度降低最多 1.44°C、冷却幅高增加最多 1.92°C、冷却塔效率提高最多 5.17%。

## 4. 处置与结果
- 2011 年加高 1 号塔风筒并优化风筒设计；性能试验显示冷却塔热性能改善。
- 2014—2017 年另实施齿轮箱更换与增加风机叶片数改造（齿轮箱问题另述，不在本轮挂载）。

## 5. 与 Marley NC 手册的对应与不套用
- 可旁证 `cooling-tower-marley-nc-cold-water-overheat` c1 / `31-r13`（进塔湿球温度超过设计值）：原文明确乱风把排风压回塔内“increases the entering wet bulb temperature”，且“The increase of wet bulb temperature has the impact of decreasing of CT performance.”；手册该行修理提示“周围建筑是否会导致排放空气回流”，机理与原文羽流回流一致。仅作跨品牌、跨结构弱旁证。
- 不挂 `31-r14`（设计湿球温度过低）：原文未说设计选型湿球温度偏低，而是运行中回流使实际进塔湿球温度升高。
- 不挂 `31-r15`（实际运行负荷大于设计负荷）、`31-r16`（泵抽量过大）：原文未写冷负荷超标或循环水泵流量过大。
- 不挂 `31-r17`（塔内风量不足）：原文主因是羽流回流与风筒设计，未测塔内风量不足；加高风筒同时改善风速恢复，但不能改写成“塔内风量不足”的原因。
- 不挂 `31-r1`/`31-r2`（减速器轴承/齿轮）：原文 1.2 节另述 Sumitomo PX8065R2Y-RRV 齿轮箱热服务系数低、H2S 等导致齿面失效，已由既有 `sinopec-shanghai-ethylene-sl98-reducer-gear-2012` 覆盖 31-r2；本案例只挂 31-r13，不重复挂齿轮。
- 不套用：不得把 1.44°C、1.92°C、5.17%、6 ft、1.44 MW 等数值写成 Marley NC 的性能保证值或改造阈值。

## 6. 原文关键句
- “The Unit 1 CT fan stack was designed with a height of 6 feet only and had relatively straight vertical panels which did not produce significant velocity recovery.”
- “These types of winds can force down the exiting plume (hot air) from the CT and it may be drawn back into the CT which increases the entering wet bulb temperature. This phenomenon is called recirculation. The increase of wet bulb temperature has the impact of decreasing of CT performance.”
- “In order to reduce the effect of plume recirculation, a new design with a higher fan stack was proposed.”
- “Data from a Unit 1 CT performance test revealed a decrease of approach temperature by as much as 1.44°C, an increase of range temperature by as much as 1.92°C, and an increase of CT efficiency by as much as 5.17%.”