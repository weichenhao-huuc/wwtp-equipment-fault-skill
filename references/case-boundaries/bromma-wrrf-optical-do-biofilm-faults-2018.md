# C3 边界，不挂载、不计覆盖：Bromma WRRF 光学 DO 传感器生物膜/划伤偏倚试验（跨品牌通用 OPT 传感器、机制非本线六类故障）

- 作者：Oscar Samuelsson, Anders Björk, Jesús Zambrano, Bengt Carlsson
- 标题：Fault signatures and bias progression in dissolved oxygen sensors
- 来源：Water Science & Technology, 2018, 78(5): 1034–1044（IWA Publishing）
- 发表年份：2018
- 原文 URL：https://iwaponline.com/wst/article-pdf/78/5/1034/494808/wst078051034.pdf
- 摘录日期：2027-01-02
- 来源性质：同行评议期刊论文（`journal_article`）
- 对象：瑞典 Bromma WRRF（污水资源回收厂）真实生物膜污堵试验及人工损伤试验中的通用光学溶解氧传感器（OPT）与膜式传感器（MEC）；**原文未写 Hach、LDO sc Model 2 或任何具体品牌型号**
- 边界结论：**不挂载、不计覆盖，仅作 C3 边界记录。**

## 原文摘录

> “Experiment 2 – real biofilm fouling experiments in Bromma WRRF”

> “Firstly, the OPT-sensor had an increasing bias in all six periods in contrast to the MEC-sensor, which mainly had a decreasing bias (period 1, 2, and 5). Secondly, the bias magnitude was larger for the OPT-sensor compared to the MEC-sensor. Lastly, the OPT-sensor showed a transition in bias progression from linear to exponential increasing after 10–14 days during period 1–3 and after 28 days during period 4–5.”

> “For the OPT-sensor, the IRs maintained a one-peak shape characterised by decreasing response time values with increasing amount of scratches. The first scratches did not result in any bias change although the following scratches, which removed >50% of the fluorophore coating, resulted in a large negative bias (before scratching 0.54 mg/L, after first scratching 0.51 mg/L, and after second scratching 1.54 mg/L).”

## 中文翻译（由本岗据英文原文翻译，仅供理解，不替代原文）

“试验 2——在 Bromma 污水资源回收厂开展的真实生物膜污堵试验。”

“首先，光学传感器（OPT）在全部 6 个周期均表现为偏倚增大，而膜式传感器（MEC）主要在周期 1、2、5 偏倚减小。其次，OPT 的偏倚幅度大于 MEC。最后，OPT 的偏倚进展在第 1–3 周期的 10–14 天后、第 4–5 周期的 28 天后由线性增长转为指数增长。”

“对 OPT 而言，响应曲线保持单峰形态，其响应时间随划痕增加而缩短。最初的划痕未引起偏倚变化，但后续划痕去除了 >50% 的荧光涂层，造成较大负偏倚（划伤前 0.54 mg/L，第一次划伤后 0.51 mg/L，第二次划伤后 1.54 mg/L）。”

## 对象与事件判断

- 对象：Bromma WRRF 试验中的通用光学 DO 传感器（OPT）与膜式传感器（MEC）；论文未写品牌/型号，无法确认是否为 Hach LDO sc Model 2。
- 现象：真实生物膜生长导致 OPT 偏倚逐步增大（线性→指数），外部生物膜污堵是主要原因；另用铁刷人为划伤 OPT 荧光涂层，去除 >50% 荧光涂层后出现明显负偏倚。
- 检查原因：原文将生物膜污堵与人工机械划伤作为受控试验变量，并用响应时间/脉冲响应指标分析；不是现场报警排查，也没有传感器帽未安装、帽内光路受阻、LED 不闪、帽代码或 EEPROM 检查。
- 处置结果：论文为试验研究，比较清洗/换膜等维护对偏倚的影响，未给出具体污水厂故障排除、换帽或恢复验收结果；不是维修案例。

## 为什么不能挂载

- **跨品牌且无型号**：摘要和正文只称 OPT/MEC，无 Hach、LDO sc Model 2 或具体型号；不能当作本线型号级证据，也不能把结论外推为 LDO sc Model 2 的性能。
- **机理不属现有 8 条 cause**：论文是“外部生物膜污堵”及“人工刮伤去除荧光涂层”造成的测量偏倚，不是本线六类故障（红/蓝光幅值低/高、CAP CODE FAULT、EEPROM、温度超限）的任何一条；外部生物膜污堵也不同于 c2“传感器帽内光路受阻”。不得把“生物膜污堵”硬写成 c2 或低幅值 c1，也不得把“荧光涂层划伤”写成幅值过高/低。
- **试验损伤 ≠ 现场故障案例**：人为铁刷划伤属于实验性破坏，且无现场故障对象、无维修处置与恢复结果；不满足“具体厂/站/机 + 故障现象 + 检查原因 + 处置结果”四要素。
- **不套数值**：偏倚 >2–3 mg/L、10–14 天/28 天转折、>50% 涂层去除、0.54/0.51/1.54 mg/L 等均为试验结果，不得写成 LDO sc Model 2 的故障阈值或维护周期。

## 四要素核对

| 对象 | 故障现象 | 检查原因 | 处置结果 |
| --- | --- | --- | --- |
| Bromma WRRF 试验用通用 OPT 光学 DO 传感器（无品牌型号；另有 MEC 对照） | 生物膜污堵导致偏倚随时间增大；人工划伤去除 >50% 荧光涂层后出现大负偏倚 | 试验变量为生物膜生长与人工机械划伤；非现场报警排查 | 试验性维护比较，无具体污水厂故障维修/验收结果 |
