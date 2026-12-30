# 案例：苏格兰 Savalbeg WTW Dynasand 2 气举泵密封/接头破损致差压报警、水质异常——更换并清砂后恢复

- 作者/发布方：Drinking Water Quality Regulator for Scotland（DWQR，苏格兰饮用水水质监管局；Inspector: Moira Malcolm）
- 标题：Incident Summary: Savalbeg WTW — Aluminium failure — October 2018（Event No. 9742；Event Category: Significant）
- 文献/案例编号：Event No. 9742；审计报告编号 A16985561；PDF 2 页
- 原文：https://dwqr.scot/media/sqcdjrmu/dwqr-incident-assessment-savalbeg-wtw-9742-october-2018.pdf
- 摘录日期：2026-12-30
- 来源性质：`official_public`（苏格兰政府监管机构 DWQR 官网公开事件调查摘要，含 Scottish Water 调查/根因分析与监管评估，非厂商宣传）
- 设备边界：Savalbeg Water Treatment Works（WTW），Dynasand Filter 1 & 2。报告只写 `Dynasand`，**未写制造厂/型号/是 Parkson 还是 Nordic Water/Sulzer**；欧洲/英国 DynaSand 常见为 Nordic Water（Sulzer）产品线，不能确认是 Parkson DSF-50 DBTF，**跨品牌/未具名系列、非型号级**。连续上向流砂滤器本体（气举泵、砂床/滤料）——弱旁证只用于“气举泵供气异常/泄漏”方向，不覆盖 Parkson DSF-50 型号级结论。

## 原文摘录

> On Monday 24 September 2018 the operator attended Savalbeg Water Treatment Works (WTW) following an alarm callout from the Intelligent Control Centre (ICC) for differential pressure from Dynasand Filter 2. Adjustments to the airlift system were made and investigations continued over the following three days where more sand was added to Dynasand Filter 1, and a perished seal was discovered and replaced in the Dynasand 2 airlift pump. Tankering was undertaken to support the Clear Water Tank (CWT) due to high demand and precautionary periods of run to waste during this period.

> Water quality and hydraulic performance issues with Dynasand 2 continued on Saturday 29 September, and it was decided to run the plant to waste until improvements could be made, with tankering arrangements in place to support this. The Process Scientist checked the process chemistry and found this to be satisfactory, but a cracked connection in the Dynasand 2 airlift pump was discovered and replaced. Run to waste continued until Monday 1 October when the performance of Dynasand 2 had sufficiently recovered, with satisfactory bench testing, however subsequent laboratory samples taken on 1 and 3 October from Savalbeg WTW final water sample tap showed aluminium levels above the Prescribed Concentration or Value (PCV).

> Dynasand 2 had its media removed and cleaned and the pipework and static mixer between Dynasands 1 & 2 was also cleaned. The cleaning operation found significant aluminium deposits at all stages, and following the cleaning the hydraulic performance improved considerably. Scottish Water’s investigation and root cause analysis showed the cause of this incident to be a combination of issues with the airlift pump in Dynasand 2 and also the condition of the media in Dynasand 2, with the build-up of aluminium deposits then being displaced during the tankering operation when the CWT was at a low level and flushed into supply.

## 对象与现场

- **具体厂**：Savalbeg WTW（苏格兰）；单流程水厂，采用 Dynasand Filter 1 & 2；事故发生时新水厂在建、旧厂长期维护不足（DWQR 指出根因还包括对拟建新厂的预期导致维护/投资不足）。
- **故障/异常现象**：2018-09-24 ICC 报 Dynasand Filter 2 差压（differential pressure）报警；调整气举系统并调查三天；继续出现水质与水力性能问题；9/29 起停产排废（run to waste）并罐车补水；出水铝在 10/1、10/3 超 PCV。
- **检查/原因**：发现 Dynasand 2 气举泵密封老化破损并更换；继续调查发现气举泵连接裂开并更换；Scottish Water 根因分析为气举泵问题 + Dynasand 2 滤料状况（各段大量铝沉积）组合，铝沉积在 Clear Water Tank 低液位罐车作业时被扰动冲入供水。
- **处置/结果**：更换气举泵密封与开裂连接；停产排废/罐车供水；取出 Dynasand 2 滤料清洗，并清洗两台 Dynasand 间管道与静态混合器；清洗后水力性能明显改善；10/8、10/12 采样铝降至 PCV 以下。DWQR 将事件定为 Significant，Scottish Water 提出 15 项整改。
- **原文未给**：Dynasand 型号/制造厂、滤料级配/体积、气举空气流量/压力、修复具体天数、铝浓度具体数值（仅称高于/低于 PCV）。

## 对应手册原因、C2 挂载建议与主审裁定

| case_id | 文件 | cause_key | 理由 | 来源性质 | 是否型号级 | 不确定点 |
|---|---|---|---|---|---|---|
| `savalbeg-wtw-dynasand-airlift-pump-2018` | `references/cases/savalbeg-wtw-dynasand-airlift-pump-2018.md` | `7.3-r2`（entry `continuous-sand-filter-parkson-dsf50-airlift-abnormal`） | 报告明确气举泵密封老化破损、气举泵连接裂开→更换后恢复，直接对应 7.3.2“检查所需气流是否流至气举……确定问题是出现在气举本身还是供气元件”：气举泵本体密封/接头漏气属“供气未有效到达气举”的现场子情形 | `official_public`（DWQR 监管事件调查摘要） | 否：仅写 Dynasand，未写 Parkson/DSF-50；欧洲 DynaSand 可能为 Nordic Water，按跨品牌/未具名弱旁证 | 报告未写气举空气流量/压力读数，未确认具体漏点流量；不是 Parkson DSF-50；不把“铝沉积/滤料清洗”挂到 7.1/7.2（手册未把铝沉积列为独立原因） |

- **主审裁定**：采纳为 **7.3-r2 低-中置信跨品牌弱旁证**，计 1 次引用；不挂 7.1-r2/7.2-r5（虽有差压报警与水力问题，但报告未给压头损失表读数/气举输砂检查，无法直接落入手册 7.2 各原因），不挂 7.1-r1～7.1-r4（铝超标源于气举泵+铝沉积组合，未涉及废料流率/进水量/SS 超设计/化学预处理），不挂 7.3-r1/r3/r4/r5、7.4/7.5/7.6。不套用 18,000 等任何数值（本报告本无此类数值）；不计型号级覆盖。

## 使用边界（非原文）

- 仅借“气举泵密封/接头漏气→气举不能正常送砂→差压/水质异常→更换修复”的机理方向，不能证明 Parkson DSF-50 的具体密封件型号、O 形圈规格、空气流量或维修周期。
- 报告同时存在滤料铝沉积与长期维护不足，是多因素事件；不得写成“仅更换气举泵密封即完全恢复”，也不能把清洗滤料挂成手册 7.4-r1 洗沙机废物堵塞。

## C3 边界与未挂候选（备查）

- 本报告自身为 C 区采纳主案例；同事件 DWQR 无第二份独立报告（仅本 2 页摘要）。
- 报告未提及 Parkson、DSF-50、DBTF 或项目 150667，无同品牌同型号证据。
- 检索渠道：DWQR 官网（dwqr.scot）事件报告；Scottish Water 公开资料；Google/Bing/通用搜索 `DynaSand airlift repair`、`Dynasand filter differential pressure`；未找到 Scottish Water 独立事故报告全文。
