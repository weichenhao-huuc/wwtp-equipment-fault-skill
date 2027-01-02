# C3 边界，不挂载、不计覆盖：Falls Creek（Spektron 250e）2021-22 饮用水年度报告停电停 UV 事件

- 作者/发布单位：Falls Creek Alpine Resort Management Board（FCARMB，现 Alpine Resorts Victoria）
- 标题：Falls Creek Alpine Resort Management Board Water Quality Annual Report 2021 - 2022
- 来源：Alpine Resorts Victoria 官网公开 PDF
- 日期：2021-22 合规年度报告（事件 2021-12-31）
- 链接：https://www.alpineresorts.vic.gov.au/__data/assets/pdf_file/0031/680179/Falls-Creek-2021-22-Drinking-Water-Report.pdf
- 摘录日期：2027-01-02
- 来源性质：`official_public`（澳大利亚 Alpine Resorts 法定机构饮用水年度公开报告）
- 对象：Falls Creek Alpine Resort 饮用水处理厂，装 2 台 Xylem/WEDECO Spektron 250e UV 消毒单元（2016 年新装，2 台轮换运行）；与本线闭式管道 UV 反应器同系列/型号。

## 原文摘录

> The water supply system is comprised of the following elements: Three separate ground water sources ... 2 x 1.5 ML water storage tanks located above the village 2 x Wedeco Spektron 250e UV Disinfection units 4km (approx.) DICL reticulation pipework.

> There were two immediate failures that occurred with the backup systems when the power initially went out: Failure of the backup generator to start in the water supply building ... The backup uninterruptable power supply (UPS) in the water supply building operated for 80 minutes as per its design capacity. At 7:13pm the UPS in the water supply building expired, and the UV disinfection system shutdown.

> On 31St December 2021 a power outage at Falls Creek Alpine Resort resulted in loss of the water supply final treatment barrier for a period of 57 minutes, resulting in the supply of 8000L of untreated water to the village network.

> The reinstatement plan consisted of 13 action items ... Reinstatement of disinfection system • Activation of hypochlorite dosing system ... • Electrical fault investigation and rectification • SCADA fault investigation and rectification • Server fault investigation and rectification • Two consecutive days water quality testing.

## 四要素核对

- 具体厂/站/机：Falls Creek 饮用水处理厂，2 台 WEDECO Spektron 250e UV 单元；具名厂站和明确型号。
- 故障现象：2021-12-31 停电，备用发电机未启动，UPS 80 分钟后耗尽，UV 消毒系统停机 57 分钟，向管网输送约 8,000 L 未处理水，发布煮沸水通告 3 天。
- 检查原因：直接原因是外部停电 + 备用发电机未启动 + UPS 电量耗尽；报告同时列出电气故障调查、SCADA 故障调查、服务器故障调查，但未把原因归到 UV 反应器/控制器本身的任何一条报警原因。
- 处置结果：恢复 UV 消毒系统、启用次氯酸钠投加、完成电气/SCADA/服务器故障排查整改、连续两天水质检测后解除通告；未涉及 UV 机组部件维修。

## 为何不能硬挂

- 事件是外部供电中断与备用电源失效导致 UV 停机，不属于本线 57 条零案例原因中的任何一条：不是 `power-signal-fault-warning` c1/c2/c3（电缆故障、功率计未接/接线不正确、PLC 通信受扰），不是流量/温度/UVT/通信/空调/擦拭器等报警原因；不能因为出现“UV shutdown”就硬挂。
- 报告未写 EcoTouch 的任何报警代码/原文、未写 UV 反应器故障或部件失效；停机和恢复由供电及水厂应急措施造成，不符合本线 cause 的诊断机理。
- 不把 57 分钟、8,000 L、80 分钟 UPS、3 天通告等写成该线数值或处置要求。
- 只留作 C3 审计链，不计案例覆盖，不进入 faults/unknown-trees。
