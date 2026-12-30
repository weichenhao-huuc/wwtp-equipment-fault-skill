# KSB Etanorm 单级端吸蜗壳泵安装/操作说明书摘录（英文原文 + 项目中文翻译）

- 文档：`Installation/Operating Manual Etanorm — Standardised Water Pump`
- 编制 / 发布：`KSB SE & Co. KGaA`（封面与版权页标明）
- 主源文档号 / 版本：`1311.8/08-EN`；PDF 元数据创建日期 `2023-02-14`；**88 页**；英文；文档首页标注 `Etanorm`、`1311.8/08-EN`。
- 主源 URL：https://www.bluetec.com.tr/wp-content/uploads/2024/03/KSB-Etanorm-Isletme-Talimati.pdf
- 对照旧版（仅版本交叉核对，未作主源）：`1311.8/05_EN`，PDF 元数据创建日期 `2018-06-04`，84 页；URL：https://www.ks-co.net/catalog/standard-catalog-etanorm.pdf
- 下载 / 摘录日期：2026-12-30
- 来源性质：原厂完整安装/操作说明书 PDF（Original operating manual），由第三方经销商网站 `bluetec.com.tr` 托管；文件封面、版权页、页眉均标 KSB / Etanorm / `1311.8/08-EN`，不是产品样本、报价单、摘要或论坛附件。`bluetec.com.tr` 不是 KSB 官方域名，故 provenance 记 `third_party_copy`。
- 说明：本文件只摘录项目引用的条文与故障表，非全文。`quote` 一律取 2023 英文主源原文；中文为**项目翻译**，不是官方中文版。`validate.py` 校验的 quote 以本文件英文原文为准。
- 覆盖边界：只收 **KSB Etanorm 标准ised water pump 系列 ETN / 消防变型 ETNF**，以手册 `1311.8/08-EN` 第 8 章 Table 31 及其适用型号为准；具体尺寸、材质代号（B/C/G/S 等）、密封型式（机械密封/填料密封）、轴承架、润滑方式、电机与隔爆配置必须按铭牌和数据表核对。不并入 KSB Amarex、Amaprop、Amamix、Sewabloc、Multitec、Movitec、Etaline 等其他系列，也不把本手册的 Table 31 套到其他厂家或双吸中开泵、自吸泵上。

## 1. 产品识别与覆盖型号

- 封面：`Standardised Water Pump` / `Etanorm` / `Installation/Operating Manual`；页眉：`Etanorm`、`1311.8/08-EN`。
- 第 4.3 节 Type designation（型号代码）：`ETN` = Etanorm 标准水型；`ETNF` = 消防泵变型。型号示例 `050-032-160/250`；尺寸字段依次为吸入口、排出口、叶轮名义直径等，材质代号列 `B`、`C`、`G`、`S`；轴承架代号列 `WS_25`、`WS_35`、`WS_50`、`WS_55`、`WS_60`；润滑代号 `G`（grease）或 `O`（oil）。
- 第 9.1 节 尺寸表/总图所列规格覆盖从 `040-025-160` 到 `200-150-400` 等 EN 733 标准尺寸；具体某一台泵的尺寸、材质、密封、轴承架和电机以铭牌、订单和随机数据表为准。不能仅凭本摘录判定某一非标尺寸或材质变体。
- 第 4.5 节 Design details：单级、卧式、端吸、蜗壳泵；后开门（back pull-out）结构；径向封闭式叶轮；径向剖分蜗壳；可选可更换口环；轴封可为填料密封（gland packing）或单/双端面机械密封（EN 12756）；轴承为深沟球轴承，可脂润滑或油润滑。
- 第 4.6 节：轴向吸入，径向排出。
- 第 5.9 节 旋向：`The correct direction of rotation of the motor and pump is clockwise (seen from the drive end).`（从驱动端看，电机和泵正确旋向为顺时针）。严禁在未充液时启动，严禁拆下联轴器来确认旋向。

## 2. 结构与现场识别要点

- 第 4.1 节：`Standardised water pump with shaft seal`；适用于 `Handling clean or aggressive fluids not chemically and mechanically aggressive to the pump materials.`（输送对泵材质无化学和机械侵蚀性的清洁或腐蚀性液体；污水厂现场用于清水、反冲洗水、循环水或与材质相容的工艺水，具体介质相容性按铭牌/数据表核对）。
- 地面安装，泵与电机分开，现场能看到底座、联轴器护罩、泵壳、吸入口和排出口；不能把它与潜水泵（泡在液下）、双吸中开泵（两侧吸水）、立式多级泵、自吸泵混用。
- 第 6.1.3 节 充液/排气：启动前必须给泵和吸入管灌液并排尽气体；若液体温度较高或介质易汽化，应按手册和现场规程采取相应排气/防汽化措施。
- 第 6.1.6 节 轴封泄漏检查：机械密封允许极微渗漏/几乎看不到泄漏；填料密封需要保持微滴泄漏，纯石墨填料有规定泄漏量（手册列 `10–20 cm³/min`）；若填料密封完全无泄漏，应立即停机处理，避免干磨/烧毁。
- 第 6.2.1 节：最高允许环境温度 `40 °C`（随泵/材质配置变化时以铭牌和订单为准）。
- 第 6.2.2 节 启动频率表：叶轮材质 `G` 为 `15 次/h`，`B` 为 `6 次/h`，`C` 为 `6 次/h`；不得超出允许启停频率。
- 第 6.2.3.1 节 流量边界：介质温度 `-30 ~ +80 °C` 时最低流量约 `15% QOpt`；`>80 ~ +140 °C` 时最低流量约 `25% QOpt`（具体以手册曲线和订单为准）。
- 第 6.2.3.2 节：输送液体密度高于订单规定时可能导致电机过载，必须核算并联系厂家。
- 第 6.2.3.3 节 磨蚀介质：手册给出的最大磨蚀性介质含量为 `5 g/dm³`、最大粒径 `0.5 mm`；超出范围不得直接按本手册选型运行。
- 第 6.1.7 节：停机时按手册操作，防止倒流和水击；长期停机或低温环境需按手册排空/防冻。
- 手册未给出统一的振动烈度报警值、轴承温度停机值、绝缘电阻值或变频器参数；本库不编造这些数值，现场按 CJJ 60、设备铭牌和随机文件执行。

## 3. 第 8 章 Trouble-shooting 原文与项目翻译

### 3.1 章节警告与兜底说明

- `WARNING`
  `Improper work to remedy faults`
  `Risk of injury!`
  `For any work performed to remedy faults, observe the relevant information given in this operating manual and/or in the product literature provided by the accessories manufacturer.`
- `If problems occur that are not described in the following table, consultation with the service is required.`
- 脚注：`Pump pressure must be released before attempting to remedy faults on parts which are subjected to pressure.`
- 脚注：`Contact the manufacturer.`

### 3.2 表 31 现象列（A–H）

- `A: Pump delivers insufficient flow rate`（泵流量不足）
- `B: Motor is overloaded`（电机过载）
- `C: Excessive discharge pressure`（排出压力过高）
- `D: Increased bearing temperature`（轴承温度升高）
- `E: Leakage at the pump`（泵体泄漏）
- `F: Excessive leakage at the shaft seal`（轴封泄漏量过大）
- `G: Vibrations during pump operation`（泵运行振动）
- `H: Impermissible temperature increase in the pump`（泵温升不可允许）

### 3.3 表 31 原因与处置（逐行照录；✘ 为对应现象列）

| 行号 | 可能原因（英文原文） | 原因中文翻译（项目翻译） | 处置（英文原文） | 勾选列 |
|---:|---|---|---|---|
| 1 | `Pump delivers against an excessively high pressure.` | 泵在过高的排出压力下运行。 | `Re-adjust to duty point. Check system for impurities. Fit a larger impeller.22) Increase the speed (turbine, I.C. engine).` | A |
| 2 | `Pump or piping are not completely vented or primed.` | 泵或管路未完全排气/灌液。 | `Vent and/or prime.` | A, G, H |
| 3 | `Supply line or impeller clogged` | 吸入管路或叶轮堵塞。 | `Remove deposits in the pump and/or piping.` | A |
| 4 | `Formation of air pockets in the piping` | 管路内形成气囊。 | `Alter piping layout. Fit vent valve.` | A |
| 5 | `Suction lift is too high/NPSHavailable (positive suction head) is too low.` | 吸上高度过高／有效汽蚀余量 NPSHavailable 过低。 | `Check/alter fluid level. Install pump at a lower level. Fully open the shut-off element in the suction line. Change suction line, if the friction losses in the suction line are too high. Check any strainers installed/suction opening. Observe permissible speed of pressure fall.` | A, G, H |
| 6 | `Air intake at the shaft seal` | 轴封处吸入空气。 | `Supply external barrier fluid, if necessary, or increase barrier fluid pressure. Replace shaft seal.` | A |
| 7 | `Wrong direction of rotation` | 旋向错误。 | `Check the electrical connection of the motor and the control system, if any.` | A |
| 8 | `Speed is too low.`（下分 `- Operation with frequency inverter` / `- Operation without frequency inverter`） | 转速过低（分变频器运行和工频运行）。 | `- Increase voltage/frequency at the frequency inverter in the permissible range. - Check voltage.` | A |
| 9 | `Wear of internal components` | 内部部件磨损。 | `Replace worn components by new ones.` | A, G |
| 10 | `Pump back pressure is lower than specified in the purchase order.` | 泵出口背压低于采购订单规定值。 | `Re-adjust to duty point. In the case of persistent overloading, turn down impeller.22)` | B, G |
| 11 | `Density or viscosity of fluid handled higher than stated in purchase order` | 输送液体密度或黏度高于采购订单规定。 | `Contact the manufacturer.` | B |
| 12 | `Use of unsuitable shaft seal materials` | 使用了不合适的轴封材料。 | `Change the material combination. 22)` | F |
| 13 | `Gland follower over-tightened or cocked` | 填料压盖过紧或压偏。 | `Adjust.` | B, F |
| 14 | `Speed is too high.` | 转速过高。 | `Reduce speed.22)` | B, C |
| 15 | `Tie bolts/sealing element defective` | 连接螺栓/密封元件损坏。 | `Fit new sealing element between volute casing and casing cover. Re-tighten the bolts.` | E |
| 16 | `Worn shaft seal` | 轴封磨损。 | `Fit new shaft seal. Check flushing liquid/barrier fluid.` | F |
| 17 | `Score marks or roughness on shaft protecting sleeve / shaft sleeve` | 轴保护套/轴套有划痕或粗糙。 | `Replace shaft protecting sleeve/shaft sleeve. Fit new shaft seal.` | A, F |
| 18 | `Dismantle to find out.` | 需拆检确定。 | `Correct. Fit new shaft seal, if required.` | F |
| 19 | `Vibrations during pump operation` | 泵运行中振动。 | `Correct the suction conditions. Re-align the pump set. Re-balance the impeller. Increase pressure at the pump suction nozzle.` | F |
| 20 | `Pump set is misaligned.` | 泵机组对中不良。 | `Re-align pump set.` | D, F, G |
| 21 | `Pump is warped or sympathetic vibrations in the piping.` | 泵变形或管路产生共振/牵连振动。 | `Check the piping connections and secure fixing of pump; if required, reduce distances between the pipe clamps. Fix the pipelines using anti-vibration material.` | D, F, G |
| 22 | `Increased axial thrust22)` | 轴向推力增大。 | `Clean balancing holes in the impeller. Replace the casing wear rings.` | D |
| 23 | `Insufficient or excessive quantity of lubricant or unsuitable lubricant.` | 润滑剂量不足或过多，或润滑剂不适用。 | `Top up, reduce or change lubricant.` | D |
| 24 | `Non-compliance with specified coupling distance` | 未按规定的联轴器间距安装。 | `Correct the distance according to general arrangement drawing.` | D |
| 25 | `Motor is running on two phases only.` | 电机仅两相运行（缺相）。 | `Replace the defective fuse. Check the electric cable connections.` | A, B |
| 26 | `Rotor out of balance` | 转子不平衡。 | `Clean the impeller. Re-balance the impeller.` | G |
| 27 | `Defective bearing(s)` | 轴承损坏。 | `Replace.` | G |
| 28 | `Flow rate is too low.` | 流量过低。 | `Increase the minimum flow rate.` | D, G, H |
| 29 | `Incorrect inflow of circulation liquid` | 循环/冲洗液体流入不正确。 | `Increase the free cross-section.` | F |

- 行号规则：本表按 Table 31 自上而下编号为 `r1–r29`，cause_key 记为 `8-r<行号>`；同一原因勾选多个现象列时，分别进入对应现象条目，但 cause 原文、quote 与物理含义保持一致。
- 表内“Contact the manufacturer”（联系厂家）和脚注 22 的处理：现场不得擅自扩大叶轮、切割叶轮、提高转速或改变材质组合；应由 KSB 或其授权服务人员确认。