# Thuddungra 矿 PS25 输送机湿黏矿堵溜槽、速度传感器未接入 PLC

- 案例 id：`thuddungra-ps25-chute-blockage-2023`
- 来源：NSW Resources（新南威尔士州资源监管局）《Investigation report - serious injury of a worker at Thuddungra Mine》
- 页面时间：2023-05（初报 2021-11）；事故时间：2021-08-10
- 原文 URL：https://www.resources.nsw.gov.au/sites/default/files/2023-05/investigation-report-into-the-serious-injury-of-a-worker-at-thuddungra-mine.pdf
- 初报 URL：https://www.resources.nsw.gov.au/sites/default/files/2021-11/DOC21-800084-IIR-Worker-suffers-serious-injuries-after-falling-into-conveyor-chute_F.pdf
- 来源性质：政府矿业安全监管机构事故调查报告
- 来源级别：L2 公开案例，**跨品牌、跨行业（菱镁矿）、无型号，弱旁证；不计型号级覆盖**
- 抓取日期：2026-12-29
- 适用设备边界：菱镁矿 PS25 带式输送机/PS24 往复给料机，不是 Martin Sprocket & Gear 自家 Belt Conveyor；只作“湿黏物料堵溜槽+速度监测/急停失效”的机理旁证。
- 说明：以下为检索页摘要复述，非逐字原文；挂载前应回原报告核对英文原句。

## 1. 设备与场景
- Thuddungra Mine（Young NSW，magnesite）PS25 输送机/PS24 往复给料机。

## 2. 故障现象
- 持续降雨使产品变湿变粘，料斗/溜槽堵塞常见；PS25 电机转但皮带不动，物料夹在尾轮与皮带内侧、头轮打滑；皮带速度传感器未编入 PLC，皮带不动时电机和给料机仍运行；急停拉绳张紧不足，拉下未能停止给料机；尾轮被散料部分掩埋；工人落入溜槽被物料掩埋，肋骨骨折、内伤。

## 3. 检查/原因
- 物料性质变化（湿黏）→溜槽/料斗堵塞；速度传感器未接入 PLC/联锁失效→皮带停转而给料机继续供料；急停拉绳未有效动作；尾轮积料。

## 4. 处置与结果
- 调查报告提出安全建议（原文未给定量阈值）；未在现有摘要中见处置参数。

## 5. 与手册的对应与不套用
- 可旁证机理：物料性质变化（湿黏）造成溜槽堵塞（`plugged-chutes` 的“散料物料性质发生变化”原因）；速度监测/保护失效（`plugged-chutes` 的“监测装置失效”原因；`lumps-spillage` 的“监测装置失效”同机理）。只作弱旁证。
- 不套用：不得把该矿设备尺寸、速度、给料量等写成 Martin 参数。

## 6. 原文关键句与摘要要点
- 事故时间 2021-08-10 15:00；地点 Thuddungra Mine（Young NSW，magnesite）PS25 输送机/PS24 往复给料机。
- 持续降雨使产品变湿变粘，料斗/溜槽堵塞常见；PS25 电机转但皮带不动，物料夹在尾轮与皮带内侧、头轮打滑。
- 皮带速度传感器未编入 PLC，皮带不动时电机和给料机仍运行；急停拉绳张紧不足，拉下未能停止给料机；尾轮被散料部分掩埋。
- 工人落入溜槽被物料掩埋，肋骨骨折、内伤。
- “Continued production during wet periods caused product processed in the plant to become sticky - leading to blockages.”
- “In addition to the weight of the product, it was common for the belt to stop moving as a result of: • material becoming caught between the tail pulley and the inside of the belt, and • slippage occurring between the belt and head pulley. This was most common when the product was wet, making it heavier and stickier.”
- “At the time of the incident, the sensor on the conveyor was not programmed into the PLC.”
