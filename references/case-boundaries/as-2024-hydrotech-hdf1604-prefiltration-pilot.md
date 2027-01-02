# C3 边界，不挂载、不计覆盖：《Prefiltration pilot study with drum filters》（Hydrotech HDF1604 中试，旁路事件非液位控制故障）

- 作者：Tobias Asp、Joana Nunes、Susanne Tumlin（Gryaab AB，瑞典哥德堡）
- 标题：Prefiltration pilot study with drum filters
- 来源：《Water Practice and Technology》2024 年第 19 卷第 5 期，第 1836–1848 页，DOI 10.2166/wpt.2024.094（IWA Publishing 开放获取）
- 日期：2024-05-01（在线发表 2024-04-17）
- 链接：https://iwaponline.com/wpt/article/19/5/1836/101699/Prefiltration-pilot-study-with-drum-filters
- 摘录日期：2027-01-02
- 来源性质：`journal_oa`（IWA 开放获取期刊论文）
- 对象：瑞典 Rya 污水处理厂中试的 Hydrotech Veolia HDF1604 转鼓微滤机（试验面积 2.4 m²，100/300 μm 滤元），用于预过滤中试；文中未写 HDF12/16/20/24 系列铭牌或本线手册型号命名。

## 原文摘录

> The drum filter pilot was a HDF1604 (Hydrotech Veolia) and the total tested surface area was 2.4 m².

> The drum rotation and backwashing start when the level inside the drum reaches the level sensor.

> Bypass of the drum filter happens automatically when the level inside the drum rises above the maximum level, 490 mm. Such bypass events can happen due to two main reasons: One of the reasons is that the influent flow becomes too large, and the filter is not able filtrate water fast enough so the level inside the drum rises too fast. The other reason is that the filter elements become too clogged due to high influent SS concentrations forcing the level to rise faster than what the drum filter can filtrate even if the influent flow is lower.

> Each sensor was cleaned weekly my manual wiping and spraying with mild detergent. The backwash strainer was removed and cleaned weekly or more often based on need. The backwash nozzles were visually inspected weekly and cleaned when needed.

## 四要素核对

- 具体厂/站/机：Rya 污水处理厂中试，设备为 HDF1604（Hydrotech Veolia）；不是本线手册明确覆盖的 HDF12/16/20/24 系列铭牌（HDF1604 是否对应 HDF16 变体未在原文说明），且无具体故障仪表位号。
- 故障现象：记录的是中试期间多次“旁路（bypass）”事件（高进水流量或高 SS 导致滤元堵塞、鼓内水位超过 490 mm 自动旁路），不是本线两条条目“水位到液位传感器仍不启动”或“时间继电器设定时间到后仍不停机”。
- 检查原因：旁路原因归为进水流量过大或进水 SS 过高使滤元堵塞，以及例行维护中的液位/浊度传感器清洁、反洗水过滤器和喷嘴检查；未检查电导率低、传感器未接地、FILL/EMPTY 选择开关、液位继电器/时间继电器损坏、继电器灵敏度或传感器生物附着持续接触等 8 条现有原因。
- 处置结果：中试按周清洁传感器、清洗反洗过滤器与喷嘴、按月高压清洗滤元、每 3 个月化学清洗（4–5% HCl 后 1–2% NaClO，由 Hydrotech Veolia 服务技师执行）；没有针对本线任一 cause 的故障诊断与修复结果。

## 为何不能硬挂

- 事件类型是“高流量/高 SS 导致滤元堵塞→自动旁路”，与本线 8 条原因（液位传感器/液位继电器/时间继电器/选择开关/电导率）不同；原文未报告“不启动”或“不停机”故障。
- 型号写作 HDF1604，不是本线手册明确列出的 HDF12/16/20/24 铭牌；且 HDF1604 的确切系列归属原文未说明，不能据此认定同系列四要素案例，也不能作为型号级覆盖。
- 文中 490 mm 最大水位、390 mm 设定水位、75 m³/h 流量、7–9 bar、4–5% HCl/1–2% NaClO 等为 Rya 中试/论文条件，不写成 HDF12/16/20/24 通用阈值或维护参数。
- 只留作 C3 审计链，不计案例覆盖，不进入 faults/unknown-trees。
