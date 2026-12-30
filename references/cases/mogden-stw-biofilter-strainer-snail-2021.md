# 案例：英国 Thames Water Mogden STW OCU12 生物滤池喷淋水蜗牛幼虫堵塞 Y 型过滤器（跨品牌、低置信弱旁证）

- 作者：Thames Water（业主）委托；OSIL（Odour Services International Ltd）编制。PDF 元数据作者 Bill Thompson，PDF 生成日期 2021-07-20；文档未单列个人署名。
- 标题：`Thames Water, Mogden STW — OCU REFURBISHMENTS 2021 CASE STUDY`
- 来源性质：**service_provider_case**（承包商 OSIL 自发布项目案例，非独立第三方检测/同行评议）
- 原文：https://www.osiltd.com/wp-content/uploads/2021/07/Mogden-STW-OCU-Refurbishments-Thames-Water-Case-Study.pdf
- 摘录日期：2026-12-30
- 对象：英国 Thames Water 的 Mogden STW（Mogden 污水处理厂）OCU 12（臭气控制单元 12）及其 8 台生物滤池（Biofilters）的灌溉/进水过滤器；项目为 2021 年 OCU 翻新工程。原文未写生物滤池制造厂/型号；不是 CleanTeQ Caswell St 装置。
- 故障/问题：OCU12 生物滤池的灌溉水（FE irrigation stream，处理后出水）中持续带有蜗牛幼虫（snail larvae）；8 台生物滤池现有的 Y 型过滤器（Y-strainers）清洗后几乎数小时内就再次堵塞，导致 FE 灌溉连续性差。另：化学清洗期间发现 OCU12 的 FE 供水压力偏低且不稳定，原因是 Bollfilter 持续清洗并向排水排放，导致来水压力较大比例损失。
- 原因/检查：蜗牛幼虫随生物滤池灌溉水进入 Y 型过滤器；原 Y 型过滤器容量小（原文称约 25 ml），很快被蜗牛/生物截留物堵满；检查还发现 Bollfilter 持续反洗/排导致 FE 供水压力低且不稳定。
- 处置：OSIL 将原有在线过滤器升级为 1½ 英寸篮式过滤器（basket strainer）；原文称新篮式过滤器容量大（约可容纳 100 倍蜗牛），预期把数小时堵塞延长到数百小时，由 Thames Water 每周清洗一次以保证 FE 灌溉连续性；同时安排 Bollfilter 服务商对 OCU12 的 Bollfilter 做维护（2021-02-26 完成），恢复 FE 供水压力/连续性。另更换 4 台滤器废活性炭约 43 m³、Thickening OCU 两台 CuCarb 废炭约 14 m³，以及 PS14 风机电机/控制柜过热烧毁后的电机、接触器、热过载继电器、熔断器更换等（这些属其他单元/计划性翻新，不挂本案例）。
- 结果：原文把“数小时堵塞→数百小时/数天”和“每周清洗可保证 FE 灌溉连续性”表述为选型逻辑/预期效果（`hours now become days`）；未给出改造后连续运行监测、压差或去除率数据。整体项目结论为：现场所有 OCU 已翻新至较高标准，运行和维护改善；收到口头正面反馈，但**没有客户正式证明/第三方测试报告**。
- **挂载建议**（仅跨品牌低置信弱旁证）：
  - `4-r7`（`Media completely dry, No spray on filter bed` → 检查 `Check water supply is ON` / `Check strainer is clean` / `Check pressure reducing valve is set up to the required pressure` / `Check spray solenoid` / `Check water flow switch`）：原文明确喷淋/灌溉水中的蜗牛幼虫堵塞 Y 型过滤器，清洗后数小时再堵；处置是升级大容量篮式过滤器、恢复供水过滤连续性，并维修 Bollfilter 改善 FE 供水压力低/不稳定。低置信支持“喷淋/灌溉水带入杂质→在线过滤器堵塞/供水压力流量不足→喷淋连续性受影响→检查并清洗/更换过滤器、恢复供水”的机理方向，对应 CleanTeQ 4-r7 的 `Check strainer is clean`、`Check water supply is ON` 等检查方向。**不证明** CleanTeQ 的“滤床完全干燥/完全无喷淋”或压差 <200 Pa；原文没有 CleanTeQ 减压阀/电磁阀/水流量开关，也没有水流量数值；改造后的效果是承包商预期/设计目标，不是连续实测结果，不能写成保证效果。
- **不建议挂载**：
  - `4-r21`（`Carbon is consumed` → `Consider replacing carbon`）：原文只写更换 4 台滤器废活性炭约 43 m³、Thickening OCU 两台 CuCarb 废炭约 14 m³，属于翻新项目中的计划性更换/再生（spent carbon media），未写出口 H2S >1 ppm、吸附穿透或饱和诊断，不挂。
  - `4-r16`（`Fan drawing over 6 A` → 检查风机/轴承/叶轮/复位）：原文 PS14 风机电机和控制面板热损坏/烧毁，更换电机、接触器、热过载继电器、熔断器；未写运行电流 >6 A、轴承/叶轮故障或 CleanTeQ 的 6 A 阈值，不挂。
  - `4-r17`（`Overload trip in fan contactor cabinet`）：原文有热过载继电器更换，但未写“跳闸”故障现象或复位过程，不挂。
  - 其余 `4-r1`–`4-r6`、`4-r8`–`4-r15`、`4-r18`–`4-r22`：原文未涉及对应现象/原因，不挂。
- **边界**：Mogden STW 为大型市政污水厂，OCU12 生物滤池及 8 台 Y 型过滤器品牌/型号未知；OSIL 是承包商而非滤池制造商，原文自发布且无第三方监测；只作跨品牌、未知型号 L2 低置信机理旁证，不计型号级覆盖，不套原文的蜗牛幼虫、25 ml、100 倍、43 m³、14 m³、每周清洗或任何数值/频次，不新增原因。

## 原文摘录（OSIL, 2021, 27 页 PDF）

### 第 14 页：升级生物滤池在线过滤器

> Since OCU 12 was initially installed at Mogden the effluent feeding the Biofilters has consistently had issues with snail larvae within the irrigation stream which resulted in the existing Y-strainers in the 8-off Biofilters becoming blocked almost always within a few hours after cleaning.

> OSIL therefore upgraded the existing in-line filter setup, the logic for our selection of the 1½” basket strainer is that the existing y-strainers have a capacity of around 25ml whereas the new basket strainers have a capacity around 2,500mm i.e. will hold around 100 times as many snails and extend the couple of hours to clog to couple of hundred hours so maybe a weekly clean by Thames would ensure continuity of FE irrigation (and hence bio-filter performance) i.e. hours now become days.

（注：原文 `2,500mm` 单位照录，疑似原文笔误；本案例不引用该容量数值作为设计依据。）

### 第 17 页：OCU12 的 Bollfilter 维护

> During our chemical cleaning works of the OCU 12 scrubber & Quench Towers, OSIL found that the FE supply pressure for OCU12 was low and not consistent and this was down to the boll filter being sat constantly cleaning and dumping to drain (so a significant percentage of the incoming pressure was being lost to drain).

> Due to the submersible pumps staying on the Thickener system, it was agreed to use these budgeted works to undertake a Bollfilter service on OCU 12 to resolve the reported issues, this was completed on Friday 26th February with Bollfilter service engineer Liam Fitzpatrick.

### 第 27 页：结果与限制

> All OCU’s onsite have been refurbished to a high standard to allow for improved operation and reduced maintenance.

> No formal testimonial was received from client. However, positive feedback was received throughout the project.

## 使用边界（非原文）

- 本案例仅借“喷淋/灌溉水杂质（蜗牛幼虫）→在线 Y 型过滤器数小时内堵塞→升级大容量篮式过滤器、恢复过滤/供水连续性；Bollfilter 持续排导致供水压力低→检修恢复供水压力”的机理，挂 `4-r7` 低置信；原文没有 CleanTeQ 的“滤床完全干燥/无喷淋”或压差 <200 Pa 读数，不能把那两句原因原文写成该厂实际现象。
- 原文没有给出改造后连续监测数据，`hours now become days` 是承包商预期；不能当已验证的效果承诺。原文无活性炭穿透/H2S 数据，不能挂 `4-r21`；PS14 电机烧毁不能当 `4-r16`/`4-r17` 的“过流/过载跳闸”旁证。
- 原文未写滤池品牌/型号，OSIL 为翻新承包商，非设备原厂；只作跨品牌 L2 低置信旁证，不计型号级覆盖，不套用 8 台、25 ml、100 倍、43 m³、14 m³、每周清洗等数值或频次。