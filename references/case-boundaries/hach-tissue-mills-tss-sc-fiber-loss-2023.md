# C3 边界，不挂载、不计覆盖：Hach TSS sc 纸巾厂纤维流失应用案例（匿名纸厂、无传感器故障四要素）

- 作者：Hach Company（厂商案例文，未署名个人作者）
- 标题：Fiber Loss Challenges at Tissue Mills: Reducing Fiber Loss and Wastewater Discharge with TSS Sensors from Hach
- 文档号/日期：DOC043.53.30773.Aug23（页面标注 ©Hach Company, 2023；按文档号为 2023-08）
- 原文 URL：https://cdn.bfldr.com/7FYZVWYB/at/fhfhzwbw6mcpwxqp5gcst6h/DOC0435330773.pdf
- 摘录日期：2027-01-02
- 来源性质：Hach 官方 CDN 公开的厂商应用案例（`manufacturer_article`）
- 对象：美国东南部一家匿名纸巾厂；安装 6 台带擦拭器的 Hach TSS sc 传感器，配 SC200 控制器，浸入式安装在每台纸机废水收集流及重力排水沟拦截筛前。

## 原文摘录

> A tissue mill in the southeastern United States was struggling with high rates of fiber loss, resulting in excessive wastewater generation, raw material waste, unscheduled maintenance and high sludge removal and haul-off expenses. High solids concentration, foam content and ‘sticky’ nature of fibers prevented other analytical approaches from providing reliable data due to sample line clogs and unreliable calibrations.

> Six Hach® Total Suspended Solids (TSS) sc sensors with wiper were immersion-mounted in effluent collection streams for each tissue machine as well as in front of two collection screens inside a trench which carried effluent into a gravity sewer. Sensor wiper frequency was set at every four hours, with an instrument service agreement covering replacement of wear consumables including wipers and seals.

> The previous challenges of foam presence and sample line clogs resulting in accurate readings were avoided due to TSS sc sensor differentiated design features which enable reliable measurements even in harsh environments.

> Flow to gravity drain decreased from 75 gallons per minute to 40 gallons per minute; about 660,000 gallons per year water savings.

> Additionally, fiber loss decreased by 0.2%, or about 0.5 tons/day, reducing raw material production losses and waste haul-off expenses.

## 对象判断

- 案例讲的是纸巾厂为降低纤维流失，将原先不可靠的“循环采样管路 + 管道式变送器”方案改为 6 台浸入式 Hach TSS sc（带擦拭器）+ SC200，属于正向应用改造案例，无 TSS sc 传感器故障事件。
- 原文提到的“sample line clogs and unreliable calibrations”“pump clogs and excessive foam formation”是旧循环采样方案的测量困难，不是 TSS sc 探头故障，也未写任何 TSS sc 控制器错误/警告代码、报警或现场检修过程。
- “instrument service agreement covering replacement of wear consumables including wipers and seals”只是服务协议范围，未写擦拭器片计数器到期、垫片计数器到期、LED 故障、探头电子部件出错等实际故障或更换处置记录。

## 为何不能硬挂 / 借用边界

- 不满足四要素：无具体厂名（仅“美国东南部一家纸巾厂”）、无 TSS sc 故障现象、无针对 TSS sc 的检查原因与维修处置结果；只有安装方案与运行收益。
- 不能挂到 `replace-wiper-blade`：原文没有“擦拭器片计数器为零/更换擦拭器片并重置计数器”的故障事件，只写服务协议覆盖耗材更换。
- 不能挂到 `gasket-counter`、`test-maintenance-counter`、`led-failure`、`probe-electronics-fault`、`calibration-fault`、`measurement-overrange`：原文没有对应报警、检查或处置。
- 只能作为“TSS sc 在纸厂纤维废水中的正向应用与耗材服务背景”的 C3 边界，不挂载、不计覆盖；不套用文中 4 小时擦拭频率、75→40 gpm、0.2%/0.5 t/d 等数值。

## 四要素核对

- 具体厂/站/机：部分（设备写 Hach TSS sc + SC200，共 6 台；厂名匿名，未写地点/设备编号）。
- 故障现象：无 TSS sc 传感器故障现象（仅纸巾厂纤维流失和旧采样方案失效）。
- 检查原因：无 TSS sc 故障检查与原因（旧方案问题是采样管堵塞/泡沫，不是本线原因）。
- 处置结果：有应用结果（安装 TSS sc 后降低排水量和纤维流失），但不是故障处置结果。
- 结论：无传感器故障四要素，只能作 C3 边界，不挂载。
