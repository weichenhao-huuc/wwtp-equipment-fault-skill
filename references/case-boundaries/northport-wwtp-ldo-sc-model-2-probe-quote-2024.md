# C3 边界，不挂载、不计覆盖：美国 Northport/Leelanau Township 污水厂 DO 探头失效、旧型号与 SC4500 不兼容，询价更换 Hach LDO sc Model 2（采购报价，不属六类报警原因）

- 作者：Northport/Leelanau Township Utilities Authority（NLTUA，美国密歇根州北港/利拉瑙镇公用事业局）
- 标题：Northport/Leelanau Township Utilities Authority Board Packet May 2024（含备忘录 “DO Probe Replacement to Reinstate Auto Air Controls” 与 Hach Quote Q719128）
- 来源：Village of Northport 官网公开会议资料 PDF
- 报价日期：2024-04-18；会议资料包：2024 年 5 月
- 原文 URL：https://villageofnorthport.net/wp-content/uploads/2024/08/NLTUA-PACKET-MAY-2024-1.pdf
- 摘录日期：2027-01-02
- 来源性质：美国地方公用事业局官网公开会议资料与采购报价（`official_public`）
- 对象：Northport/Leelanau Township Utilities Authority 污水处理设施 MBBR 曝气区在用的溶解氧探头；报价拟更换为 Hach LDO sc Model 2（PN 9020000）及传感器帽套件（PN 9021100）
- 边界结论：**不挂载、不计覆盖，仅作 C3 边界记录。**

## 原文摘录

> “Currently there is a probe in place that has failed, and a direct replacement has become obsolete. The quoted probe is the appropriate upgraded version that will then be able to integrate into our current controller head and logic programming.”

> “We currently have an outdated probe that will not work with our SC4500 controller. This is expected to replace our current (non-working) probe with our current head to reinstate automated controls via DO outputs.”

> Quote Details: “Hach LDO sc Model 2, DO Probe with Luminescent Dissolved Oxygen Technology 9020000” / “Replacement Sensor Cap Kit for LDO 2 sc Dissolved Oxygen Sensor 9021100”

## 中文翻译（由本岗据英文原文翻译，仅供理解，不替代原文）

“目前现场有一支探头已经失效，而直接替换的同型号已经停产（obsolete）。报价中的探头是合适的升级版本，可以接入现有控制器头及逻辑程序。”

“我们现有一支旧探头无法与 SC4500 控制器配合工作。拟用该探头替换现有（不工作的）探头并接入现有控制器头，以通过溶解氧输出恢复自动控制。”

报价明细：“Hach LDO sc Model 2 荧光法溶解氧探头 9020000” / “LDO 2 sc 溶解氧传感器替换传感器帽套件 9021100”。

## 对象与事件判断

- 对象：具名 Northport/Leelanau Township Utilities Authority 污水处理设施 MBBR 曝气区在用 DO 探头；拟更换为同型号 Hach LDO sc Model 2（9020000）。
- 现象：在用 DO 探头失效（failed / non-working），且旧型号与 SC4500 控制器不兼容（outdated probe that will not work with our SC4500 controller）；因此影响曝气自动控制。
- 检查原因：原文只判断旧探头已淘汰且无法接入 SC4500，属于旧型号/控制器兼容性问题；没有给出传感器帽、红光/蓝光幅值、LED、EEPROM、帽代码或温度读数的检查记录。
- 处置结果：仅提供更换报价（Quote Q719128，含探头 9020000 与帽套件 9021100），会议资料包中未见采购批准后的安装、调试验收或恢复运行记录；不能确认已实施更换。

## 为什么不能挂载

- **故障现象不属现有 6 条故障**：本线现有条目是红/蓝光幅值过低、幅值过高、CAP CODE FAULT、EE SETUP ERR / EE RSRVD ERR、TEMP > 50 C、TEMP < 0 C；原文是“探头失效 + 旧型号与 SC4500 不兼容”，不是上述任一报警。不得仅因为拟更换的是 LDO sc Model 2 就把“旧探头失效/不兼容”改写成低幅值（如“传感器未正确运行”）或 EEPROM 故障。
- **无六类报警的确认证据**：原文无 AMPL DIAG 红光/蓝光幅值数值、无 LED 是否闪烁、无 CAP CODE FAULT、无 EEPROM 报警、无 TEMP > 50 C / <0 C、无过程温度异常；不满足任一 cause 的 confirm 条件。
- **仅采购报价，无处置结果**：这是询价/报价和会议说明，不是维修完成记录；没有安装后读数、报警消除或验收结果，不满足“处置结果”四要素；按规则仅采购/询价公告不挂。
- **不套型号数值/备件号**：报价中的 9020000、9021100 只能作为该笔采购的型号说明，不能据此把“不兼容旧控制器”写成 LDO sc Model 2 的故障原因或通用更换周期。

## 四要素核对

| 对象 | 故障现象 | 检查原因 | 处置结果 |
| --- | --- | --- | --- |
| 具名 Northport/Leelanau Township 污水厂 MBBR 曝气区旧 DO 探头（品牌型号未写）；拟换 Hach LDO sc Model 2 | 有：探头失效、旧探头无法与 SC4500 配合工作 | 仅说明旧型号停产/不兼容控制器；无六类报警及传感器侧检查 | 仅报价拟更换 9020000 + 9021100；无安装/验收/恢复结果 |
