# 案例：美国 Clean Water Services Rock Creek WRRF 进水泵站活性炭除臭系统出口 H2S 穿透与换炭（跨设备、低置信弱旁证）

- 编制/业主：Clean Water Services（CWS，公用事业业主）；Carollo Engineers（咨询编制）。PDF 元数据作者字段为 Michelle Mattox（未在封面/页眉署名，正文未列个人作者，不按个人作者引用）。
- 标题：`TM 7 - Rock Creek WRRF Odor Control Evaluation`（West Basin Facility Plan, Project 7054）
- 来源：Clean Water Services 公开的 Final 技术备忘录，封面 `FINAL / June 2025`，页眉 `SEPTEMBER 2025 / FINAL / CAROLLO`，共 12 页；第 7.2.1 节 Influent Pump Station，第 7-1 页。
- 来源性质：**utility_report**（公用事业公司公开技术备忘录，受聘咨询方编制，非同行评议）
- 原文：https://cleanwaterservices.org/wp-content/uploads/2025/10/04-TM07_RockCreekWRRFOdorControlEvaluation.pdf
- 摘录日期：2026-12-30
- 对象：美国 Oregon Clean Water Services 的 Rock Creek Water Resource Recovery Facility（Rock Creek WRRF）进水泵站（IPS）湿井/进水井臭气处理系统，一台 **Calgon Carbon Phoenix** 活性炭吸附系统（约 8,000 cfm，服务寿命 >20 年）；不含生物滤池。不是 CleanTeQ Caswell St 的“生物滤池+活性炭抛光罐”装置，只作跨设备、未知同型号、低置信的活性炭段机理旁证。
- 故障/现象：由排出口 H2S 传感器监测穿透；每 9–12 个月观察到臭气穿透（odor breakthrough），出口 H2S 浓度 5–30 ppm。系统总体运行良好，处理能力约 8,000 cfm；两台 14,000 cfm 风机（VFD，一用一备）近期升级、状态良好。
- 原因/检查：出口 H2S 传感器用于监测穿透开始；观察到 5–30 ppm 的出口 H2S 升高/穿透，说明活性炭介质已耗尽（media is spent），必须更换。原文未写入口 H2S 突然升高、风量过大或进气异常；仅以出口 H2S 穿透判定换炭。
- 处置：更换所有炭罐（all cannisters）的废活性炭；在两次换炭之间进行自动反洗（automated backwashing）以恢复/再生炭并延长使用寿命。原文写当前全部炭罐换炭成本约 $20,000。
- 结果：系统总体性能良好，服务寿命 >20 年；出口 H2S 穿透每 9–12 个月出现一次并按此周期换炭；风机近期升级且状态良好。原文未给出换炭前后出口 H2S 连续对比或去除率，只把“出口 H2S 升高→介质耗尽→换炭”作为 O&M 事实与成本依据。
- **挂载建议**（仅跨设备低置信弱旁证）：
  - `4-r21`（`Carbon is consumed` → `Consider replacing carbon.`）：原文明确出口 H2S 传感器监测到穿透、H2S 浓度 5–30 ppm，并明确“这些现象表明介质已耗尽，必须更换”，处置为更换全部炭罐活性炭。低置信支持“出口 H2S 升高/穿透→活性炭消耗/耗尽→更换活性炭”的机理方向。**不借**其 5–30 ppm 作为 CleanTeQ 的出口阈值（CleanTeQ 4-r21 的 P6 原文是出口 >1 ppm）、不借 9–12 个月换炭周期、$20,000、8,000 cfm、40 个炭罐、自动反洗等作为 CleanTeQ 参数/处置；CleanTeQ 4-r21 Action 是 `Consider replacing carbon.`，并未写自动反洗，不能把自动反洗写成 CleanTeQ 步骤。
- **不建议挂载**：
  - `4-r19`（`Calibration` → `Check calibration is up-to-date`）：原文未写出口 H2S 分析仪校准核查，不挂。
  - `4-r20`（`Carbon tank is bypassed` → `Check butterfly valves handles are in the right position`）：原文未写活性炭罐被旁通或蝶阀位置异常，不挂。
  - `4-r11`（`Carbon bed is blocked`）：原文未写炭床堵塞/压差高，不挂。
  - `4-r9`、`4-r10`、`4-r12`（活性炭床压差高/突然升高/压差无变化）：原文未涉及，不挂。
  - `4-r1`–`4-r8`、`4-r13`–`4-r18`、`4-r22`：原文未涉及生物滤池、风机电流、pH 等，不挂。
- **边界**：Rock Creek 是 IPS 臭气活性炭吸附系统（Calgon Carbon Phoenix），不是生物除臭滤池，也不是 CleanTeQ 的活性炭抛光罐；原文为公用事业技术备忘录中的现状/方案评估，不是故障维修记录，换炭为按出口穿透触发的周期性 O&M，而非突发故障抢修。只作跨设备 L2 低置信旁证，不计型号级覆盖，不套数值/周期/成本/风量，不新增原因。

## 原文摘录（CWS/Carollo, TM 7, September 2025 Final, Section 7.2.1, p.7-1）

> Odorous air is pulled from the IPS wet wells and inlet box by fans that convey the air to a Calgon Carbon Phoenix system shown in Figure 7.1.

> In general, the system performs well with an approximate treatment capacity of 8,000 cubic feet per minute (cfm) despite a service life greater than 20 years.

> Performance is monitored by an hydrogen sulfide (H2S) sensor on the discharge of the unit, which is used to monitor when breakthrough begins to occur.

> Odor breakthroughs, with H2S concentrations of 5 to 30 parts per million (ppm), are observed once every 9 to 12 months. These occurrences indicate the media is spent and must be replaced. Automated backwashing occurs between media replacements to recharge the carbon and extend useful life. The current cost of media replacement is approximately $20,000 for all cannisters.

> Two 14,000 cfm fans operated on variable frequency drives (VFD) provide redundant capacity for the odorous air treatment system.

## 使用边界（非原文）

- 本案例只借“出口 H2S 传感器测到穿透/出口 H2S 升高 → 判定活性炭耗尽 → 更换活性炭”的定性方向，挂 `4-r21` 低置信；不把 5–30 ppm 当作 CleanTeQ 的 >1 ppm，不把 9–12 个月、$20,000、8,000/14,000 cfm、40 个炭罐当作 CleanTeQ 参数，不把自动反洗写成 CleanTeQ 的 4-r21 处置。
- Calgon Carbon Phoenix 是独立活性炭吸附系统，非 CleanTeQ 生物滤池+活性炭抛光罐；只作跨设备弱旁证，不计型号级覆盖。
- 原文未写入口 H2S 升高、风量异常、炭床堵塞或压差，也未写分析仪校准核查、活性炭罐旁通；不能挂 `4-r19`（校准）/`4-r20`（炭罐旁通）/`4-r11` 等；不能将本文的“系统运行良好”写成 CleanTeQ 整机性能证明。