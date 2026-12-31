# C3 边界，不挂载、不计覆盖：Husky 1050e 替代两台蠕动泵输送石灰浆（异型号电动隔膜泵，无 Husky 1050 故障）

- 作者：Jeffrey Shaffer（Graco 流体处理产品市场经理）
- 原文标题：Weighing the Options for Pumping Lime Slurry in Large Waste Water Applications
- 来源：Empowering Pumps & Equipment，2016-10-11
- 原文：https://empoweringpumps.com/weighing-options-pumping-lime-slurry-large-waste-water-applications-graco/
- 摘录日期：2026-12-31
- 来源性质：行业媒体发布的厂商应用案例（`industry_media`）
- 对象：某能源服务公司（未具名）废水处理设施石灰浆投加；Graco Husky 1050e 电动双隔膜泵（非气动 Husky 1050）

## 原文摘录

> Peristaltic pumps have a longstanding tradition of being used to supply lime slurry for waste water pH adjustment. … the company’s high flow rates of lime slurry for the treatment of large volumes of waste water was causing them to take a second look at their two peristaltic pumps in operation and seek alternative solutions. … the hose pumps were putting on just under 2 million cycles per month. This is a significant number for any hose and they were repairing the pump by replacing the hose once every 6 to 8 weeks during production.

> The industrial company came to Graco seeking a solution to their waste water treatment needs. … they discovered the Husky 1050e, an electrically operated double diaphragm pump. … one Husky 1050e was installed on one of the high volume lines to replace two of the 19mm peristaltic pumps.

> The Husky 1050e electric double diaphragm pump was installed for a 14 month trial period and did not need any maintenance for the entirety of this period. … when compared to peristaltic options, in which they previously replaced hoses every 6 to 8 weeks.

## 对象判断

- 对象是 Husky 1050e（电动/电驱双隔膜泵），不是目标线 `air-operated-diaphragm-pump-graco-husky-1050` 的气动隔膜泵；两个型号不能混用。
- 原文里的故障/维护对象是原有 29 mm（中文版写 29 毫米，英文摘要此处写 19 mm，参数表述不一致）蠕动泵：每 6–8 周更换软管、月运行约 200 万循环；Husky 1050e 是为替代该泵而新装，14 个月试用期内未维护，不是维修对象。
- 未写具名工厂/污水厂，也没有 Husky 1050e 或 Husky 1050 的故障现象、检查原因、处置结果。

## 为何不能硬挂 / 借用边界

- 跨型号（1050e 电动 vs 1050 气动），不能作为 Husky 1050 气动隔膜泵案例。
- 故障主体是蠕动泵软管，不能挂到 Husky 1050 的隔膜破裂、空气阀脏堵、止回阀磨损等任何 cause；原文的“14 个月免维护”“6–8 周更换软管”“200 万循环/月”也不能移植为 Husky 1050 的寿命或维护周期。
- 仅作 C3 边界，说明“检索到的同类案例是异型号且无目标泵故障”。

## 四要素核对

| 对象 | 故障现象 | 检查原因 | 处置结果 |
| --- | --- | --- | --- |
| Husky 1050e（异型号，匿名能源服务公司废水设施） | 无 1050e/1050 故障；原蠕动泵软管 6–8 周更换 | 蠕动泵软管高循环磨损 | 更换为 1050e，14 个月未维护；非 Husky 1050 气动泵故障 |
