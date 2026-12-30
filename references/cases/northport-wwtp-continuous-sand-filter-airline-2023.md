# 案例：美国密歇根 Northport WWTP 连续上向流砂滤器气举供气管断裂→砂床压实→高废料室液位，气冲松砂恢复

- 作者/发布方：Mark Huggard, Jacobs（为 Northport Leelanau Township Utilities Authority, NLTUA 编制的月度运行报告）
- 标题：NLTUA Operations Report – September 2023
- 文献/案例编号：无编号；报告日期 2023-10-18，PDF 5 页；另以 Village of Northport 公开的 2026-05-20 能力评估报告核对工艺为连续上向流砂滤
- 原文：https://villageofnorthport.net/wp-content/uploads/2023/10/NLTUA-Monthly-Operations-Report-September-2023.pdf
- 补充（工艺核对）：https://villageofnorthport.net/wp-content/uploads/2026/08/NLTUA_Capacity-Analysis-Study_TM_2026-05-20.pdf（§2.6 Polishing Filters：`These filters are continuous backwash, up flow sand filters`）
- 摘录日期：2026-12-30
- 来源性质：`official_public`（Northport 村政府官网公开的运营商月度报告，运营方 Jacobs 署名；非厂商宣传、非独立事故调查）
- 设备边界：Northport WWTP（Michigan, Leelanau County）polishing filters，连续反冲洗上向流砂滤器（continuous backwash, up flow sand filters）；报告**未写品牌/型号/制造厂**，无法确认是否 Parkson DynaSand、更非 DSF-50 DBTF，**无品牌/无型号跨品牌弱旁证**；仅用于连续上向流移动床砂滤器本体气举供气/砂床压实方向。

## 原文摘录

> On September 16th, we encountered a high reject chamber level alarm at the treatment plant. The reject chamber, a pump well consisting of two pumps, receives, and transfers the solids "reject" water from the sand filters to the solids holding basin for settling and storage. Typically, a high reject level is triggered by one of two factors. First, it can be caused by an issue with one or both of the reject pumps or their controls, but this wasn't the problem in this specific instance. Second, it can result from an excessive discharge of reject flow from the sand filters, which was indeed the issue on this occasion.

> The root cause of the problem was a broken air lift air supply line that eliminated the air source needed to lift the sand to the sand washer unit. This caused compaction of the sand bed that was impeding the flow through the sand, causing the flow to bypass the regular route and short-circuit through the airlift, ultimately leading to the high reject chamber level. To resolve this issue, we had to use air blasting to break up the compacted solids within the sand bed. It's worth noting that this process can require multiple attempts before achieving success, as was the case here.

> To prevent future occurrences, we have implemented a proactive measure by adding a high-level float switch upstream of the sand filter. This switch will promptly notify us of any issues, allowing us to address them earlier and mitigate the severity of compaction-related problems.

## 对象与现场

- **具体厂**：Northport Wastewater Treatment Plant（Northport Leelanau Township Utilities Authority, Michigan；NLTUA；运营方 Jacobs）。
- **故障/异常现象**：2023-09-16 出现高废料室液位（high reject chamber level）报警；先排除废料泵/控制器故障，确认是砂滤器废料流量过大。
- **检查/原因**：根因是气举供气管断裂，气举失去把砂提升到洗砂机所需的空气源；砂床压实（compaction），水流受阻并绕过正常路径、经气举短路，废料流量过大→废料室高液位。
- **处置/结果**：用空气吹扫/气冲（air blasting）打散砂床内压实的固体，可能需多次尝试（本案例即需多次）；结果处理成功（后续运行恢复；报告未给恢复日期/出水数值）。预防措施：在砂滤器上游增设高液位浮球开关，提前报警。
- **原文未给**：砂滤器品牌/型号/制造厂、滤床深度/砂粒径、气举空气压力/流量、废料室高液位设定值、恢复具体日期、出水水质数据。

## 对应手册原因、C2 挂载建议与主审裁定

| case_id | 文件 | cause_key | 理由 | 来源性质 | 是否型号级 | 不确定点 |
|---|---|---|---|---|---|---|
| `northport-wwtp-continuous-sand-filter-airline-2023` | `references/cases/northport-wwtp-continuous-sand-filter-airline-2023.md` | `7.3-r2`（entry `continuous-sand-filter-parkson-dsf50-airlift-abnormal`） | 原文直接写 broken air lift air supply line eliminated the air source needed to lift sand → 7.3.2“检查所需气流是否流至气举。如果不能，请从气举顶部卸下空气软管，以确定问题是出现在气举本身还是供气元件”完全对应供气未到达气举 | `official_public`（村政府官网公开、Jacobs 月报） | 否：无品牌/无型号；仅由 2026 工程报告确认工艺为 continuous backwash upflow sand filter | 报告未给牌号/型号、空气流量读数；原文未写“完全堵塞过滤器”，不能挂 7.5-r1；压实的直接原因写的是断气而非过载/错误操作，不能挂 7.3-r1；高废料室液位非手册 7.6 空气回压高 |

- **主审裁定**：采纳为 **7.3-r2 低-中置信跨品牌/无品牌弱旁证**，计 1 次引用；不挂 7.3-r1（手册限定原因“过载或错误操作”，本案例根因是供气管断裂，不硬套）、不挂 7.5-r1（原文未说过滤器完全阻塞/流量极大降低，而是水流短路使废料室高液位）、不挂 7.4-r1～7.4-r3 或 7.6-r1。报告“air blasting”对应 7.5.2 的疏通操作思路，但本案例症状不是 7.5，故不把处置当原因挂载；不套用任何数值，不计型号级覆盖。

## 使用边界（非原文）

- 仅借“气举供气管断裂/无气源→砂不能提升到洗砂机→砂床压实→水流短路/废料异常→气冲松砂”的连续上向流砂滤器同机理链。
- 不能证明 Parkson DSF-50 的气举管路材质、接头位置、O 形圈、供气压力或空气流量，也不能证明新增高液位浮球开关是 Parkson 原厂要求。
- 报告将“reject pump or controls”列为首要排除项，但确认本案例不是泵/控制故障，故不建任何泵/控制原因。

## C3 边界与未挂候选（备查）

- 同一 NLTUA 的 2020/2022 年度报告（villageofnorthport.net）提到砂滤器滤料老化/性能下降→更换滤料+更换洗砂机（2020），以及 2022 年两个砂滤器换砂/清洗检查；这些只说明滤料老化与换砂，未对应手册 7.1～7.6 具体原因条目，且无品牌型号，仅 C3 背景，不挂。
- 本报告未写品牌/型号，已检索 Jacobs/NLTUA 其他公开文件仍未找到设备铭牌/厂家；不推断为 Parkson。
- 检索渠道：Village of Northport 官网公开报告、NLTUA 年度报告、Jacobs 项目文件；通用搜索 `Northport sand filter airlift`、`NLTUA DynaSand`（无命中）、连续反冲洗砂滤。
