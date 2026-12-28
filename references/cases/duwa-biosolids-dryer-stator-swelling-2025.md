# 案例：美国 DUWA 生物固体干化设施 SEEPEX dosing pump 聚氨酯定子膨胀、电机高电流、无法启动/运转（同品牌跨系列弱旁证）

- 作者 / 发布方：Downriver Utility Wastewater Authority（DUWA，美国密歇根州泰勒市）董事会会议纪要
- 标题：`DOWNRIVER UTILITY WASTEWATER AUTHORITY — JANUARY 9, 2025 MEETING MINUTES`（并结合 2023-08、2024-05 纪要上下文）
- 收录方 / 来源：DUWA 官网公开董事会会议纪要 PDF / 网页
- 年份：2025（2025-01-09 会议纪要）；背景 2023-08、2024-05
- 原文（2025-01-09）：https://duwauthority.org/wp-content/uploads/2025/02/DUWA-Meeting-Minutes-20250109_Final.pdf
- 背景（2023-08，确认 Seepex 为 dosing pump 制造商）：https://duwauthority.org/2023/09/aug2023/
- 背景（2024-05，聚氨酯定子仅 75% 设计能力）：https://duwauthority.org/2024/07/may2024/
- 摘录日期：2026-12-28
- 来源性质：公用事业管理机构官网公开会议纪要（官方原始记录，非期刊、非厂商宣传）。
- 对象：美国密歇根州 DUWA **Biosolids Dryer Facility（生物固体干化设施）** 的 **dosing pumps**；2023-08 纪要称 `Seepex, the pump manufacturer`（SEEPEX 为泵制造商），但 **未写系列、型号、规格、定子材质代号或运行参数**；不能确认是 BN 系列还是其他 SEEPEX 系列。
- 故障现象：
  - 2025-01-09：干化机重启后出现 RTD 故障与 dosing pump 电机高电流；仅用水测试电流仍高。原文：`Upon restarting the dryers, issues arose with failures of RTDs and high amps on the motors of the dosing pumps.`；`Tests were completed yesterday with water only and the amps were still high.`
  - 南干化机新定子（2024-10 安装）只能达到所需能力的约 75%；至 2025-01 已“即使泵内是水也不能运转”。原文：`new stators are on the north dryer now, and the stators on the south dryer were installed in October. These could operate about 75% of where they needed to. Veolia believes that they expanded and noted that they don’t run now even with water in them. The expansion rate may be dependent on the chemical strength of the material.`
  - 2024-05 背景：10 台 dosing pumps 更换转子/定子后，其中 2 台复用聚氨酯（urethane）定子，仅达到 75% 设计能力，需再更换。原文：`On two of the dosing pumps, the urethane stators were reused, but these pumps only operated at 75% of their design capacity, so these urethane stators will need replacement as well.`
- 检查/原因：排水公司/Veolia 将情况发给 Seepex；怀疑 **定子材料与聚氨酯不相容（stators are not compatible with urethane）**，随后确认/判断定子发生**膨胀（expanded）**；膨胀程度可能与介质化学强度有关。原文：`Information was sent to Seepex yesterday, and Veolia will wait for more information back from them but thinks it could be that the stators are not compatible with urethane.`；`Veolia believes that they expanded`。
- 处置与结果：向 Seepex 寻求材料意见；董事会讨论请材料工程公司验证聚氨酯与介质/化学品的相容性；截至该次纪要，问题未闭环（`will wait for more information back`；`don't run now even with water`）。未见最终更换/修复完成记录。
- 备注：同日纪要另记 RTD 故障，但 RTD 是温度测量元件故障，不是“输送液体温度过高”；不据此挂 r18。

## 对应 BN 手册原因（建议挂载）

- **8-r23 `Stator swollen and unable to withstand conveying product.`**（P5、P6、P8、P9）：纪要明确定子膨胀（`expanded`）、与聚氨酯/介质相容性存疑；现象对应电机高电流（P8）、无法启动/运转（P5/P6）、定子能力下降/失效（P9）；与 r23“定子溶胀、不能耐受输送介质”直接对应。
- 不挂 8-r18：RTD 故障是测温元件失效，不是输送液体温度过高；纪要未给介质温度。
- 不挂 8-r8：未给出口/进口压力或压力头数据。
- 不挂 8-r24：未写轴承损坏。
- 不挂 8-r25：未写机械密封泄漏；2025-06 纪要虽提到机械密封/轴抱死，但对象是 cake pumps（料斗/螺杆泵结构），不是本 dosing pump 的同一事件，不能合并挂载。
- 不挂 8-r14/8-r20：2023-08 纪要提到污泥杂物、0.5 inch 筛网和 grinder 后仍有碎屑，但那是干化机系统/其他时段的磨损背景，未与本 2025-01 定子膨胀事件直接因果绑定，不硬挂。

## 使用边界

- **同品牌 SEEPEX、系列/型号不明**：2023-08 纪要明确 `Seepex, the pump manufacturer`，但未写系列、型号、规格；**不能确认是 BN 2-12S–17-12S**，对本 line **不是型号级覆盖**，只作同品牌跨系列/跨结构 L2 弱旁证。
- **会议纪要而非维修报告**：没有拆检测量、定子膨胀率、材质牌号、轴封型式、运行小时数、介质成分/浓度；结论为现场判断（`Veolia believes`）且截至纪要未闭环，只作 r23 的机理旁证。
- **不套数值**：75% 能力、2024-10 安装、10 台 dosing pumps、0.5 inch 筛网等均是该设施信息，不是 BN 2-12S–17-12S 阈值或配置要求；不把“聚氨酯定子”写成 BN 系列标准材质。
- **不新增原因**：案例只旁证 r23，不新增“聚氨酯不相容”为手册外原因；不把其他 SEEPEX 系列/料斗泵的故障混入 BN。

## 原文摘录（2025-01-09 纪要）

> For the month of December the dryers operated 32.6% of the time. There was significant downtime starting at the beginning of the month with the south dryer cake pump 4 failing and then rebuilds that occurred on the north dryer. The dryers were completely down from December 9th through the 19th. Upon restarting the dryers, issues arose with failures of RTDs and high amps on the motors of the dosing pumps. Veolia continues to work through these issues. Tests were completed yesterday with water only and the amps were still high. Information was sent to Seepex yesterday, and Veolia will wait for more information back from them but thinks it could be that the stators are not compatible with urethane. Urethane is not typically used in the wastewater industry but Veolia is trying it out.

> Mr. Nash added that they followed the recommendation of Seepex but moving forward they will work with a materials engineering firm to verify that they won’t see some type of adverse reaction from working with certain chemicals.

> Kerry Morgan noted that the pump’s stators were changed to urethane for it’s wear resistance quality. Could the urethane stators be machined to the correct diameters? Mr. Nash noted that new stators are on the north dryer now, and the stators on the south dryer were installed in October. These could operate about 75% of where they needed to. Veolia believes that they expanded and noted that they don’t run now even with water in them. The expansion rate may be dependent on the chemical strength of the material.

## 背景原文摘录

> One dosing pump on the North dryer had operational issues, potentially due to a damaged stator, so it was sent to Seepex, the pump manufacturer, for evaluation. A spare dosing pump was installed in its place.（2023-08 纪要）

> After replacement of the rotors and stators on the ten dosing pumps, additional bucket tests were performed on the North Dryer. Results from the bucket tests showed that the dosing pumps were now running at or above their design flows with the new rotors and stators. On two of the dosing pumps, the urethane stators were reused, but these pumps only operated at 75% of their design capacity, so these urethane stators will need replacement as well.（2024-05 纪要）