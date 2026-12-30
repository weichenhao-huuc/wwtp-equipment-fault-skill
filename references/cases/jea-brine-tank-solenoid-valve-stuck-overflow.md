# 案例：美国 JEA 次氯酸钠盐水储罐软水补给电磁阀腐蚀卡开致储罐溢流（跨品牌、跨罐体、低置信弱旁证）

- 作者：Mike Johnson（Harrington Industrial Plastics, Jacksonville）。
- 标题：`Case History: Water Utility Problems Solved in Florida`
- 来源：Plast-O-Matic Valves, Inc. 官网 `Technical Articles` 栏目（`Case History` 页）。
- 来源性质：**vendor_case_history**（阀门厂商/分销商撰写的客户案例，商业宣传性质，非独立第三方；页面未标注发布日期）。
- 原文：https://plastomatic.com/technical-article/case-history-3
- 摘录日期：2026-12-30
- 对象：美国佛罗里达州 Jackson Electric Authority（Jacksonville Electric Authority，文中称 `Jacksonville Electric Authority`，简称 JEA；供电、供水、污水公用事业）；在其多处水厂用海水盐 + 软水制盐水，再电解现场制次氯酸钠（原文未写发生器品牌/型号/系列，也未写储罐容积）。
- 故障/现象：原建设时，玻璃钢盐水储罐（fiberglass brine tanks）的软水补水管线使用普通金属电磁阀（common metal solenoid valves）。仅运行 6 个月后，其中一只金属阀严重腐蚀，卡在通电开启位置（stuck in the energized open position），造成盐水储罐溢流（tank overflow）。
- 原因/检查：阀门材质不耐腐蚀（原文称 `badly corroded metal valve`）→阀卡在开启位→软水持续补入→盐水储罐溢流；现场维护人员联系 Harrington Industrial Plastics 协助。
- 处置：建议采用非金属 EASMT 直动电磁阀（`Plast-O-Matic non-metallic EASMT direct acting solenoid valves`）；随后将全部 4 个玻璃钢储罐的软水补水阀更换为 Plast-O-Matic 阀。另发现：稀释盐水水平管线上的 PVC 球式止回阀（PVC ball check valves）在管线泄压时不能止回；由于管网空间小、难以原位重装，保留原阀体（取掉小球），在其下游垂直安装 Plast-O-Matic CKM 单向阀，随后每个发生器撬装（generator skids）都改造加装 CKM。
- 结果：4 个盐水储罐的软水补水阀已全部更换为耐腐蚀非金属电磁阀；原文称问题得到解决（`to solve the problem`），未给改造后运行时长或故障率。稀释盐水管线加装 CKM 后原文称 `working great!`，并在每个发生器撬装推广；未给定量结果。
- **挂载建议**（仅跨品牌、跨罐体、低置信弱旁证）：
  - `13-r9`（`外部产品储罐高液位` 下的 `通过电磁阀` → `检查阀座或隔膜上是否有切屑或磨损`）：低置信支持“次氯酸钠发生系统的电磁阀因腐蚀/内漏卡在开启位 → 补液不断 → 储罐溢流 → 检查并更换耐腐蚀阀”的定性机理。**必须注明差异**：JEA 是**玻璃钢盐水储罐的软水补给金属电磁阀**腐蚀卡开，EASYCHLORGEN `13-r9` 是**外部产品储罐高液位**对应的电磁阀（阀座/隔膜切屑或磨损）；两者罐体、阀位、阀故障机理（腐蚀卡开 vs 阀座/隔膜切屑或磨损）均不同，只借“电磁阀失效开启→储罐溢流”的上位机理，不当作 EASYCHLORGEN 外部产品储罐的型号级/同结构案例。
- **不建议挂载**：
  - `13-r10`（`外部产品储罐高液位` 下的 `通过加药系统倒填入` → `检查并清洗加药系统单向阀`）：JEA 文中另有稀释盐水水平管线 PVC 球式止回阀在泄压时不止回；但该阀位于**稀释盐水管线**（diluted brine solution），不是加药系统单向阀，也没有造成产品储罐高液位/倒灌的证据，不能挂 `13-r10`。
  - `13-r28`–`13-r32`（电解槽盐度/结垢/电压/盐度异常）：原文只写盐水由海水盐+软水配制并电解，未写电解槽盐度、结垢、槽电压或电源/继电器故障，不挂。
  - `13-r35`–`13-r43`（水压低/流量/空气/鼓风机/传感器）：原文未涉及，不挂。
  - 其余 `13-r1`–`13-r8`、`13-r11`–`13-r27`、`13-r33`、`13-r34`：原文未涉及，不挂。
- **边界**：对象为 JEA 水厂现场制次氯酸钠的**盐水配制罐**（不是成品次氯酸钠储罐），原阀为普通金属电磁阀，非 EASYCHLORGEN 的 `通过电磁阀` 外部产品储罐高液位情形；来源为阀门厂商自述案例、无发布日期、无独立验证、无定量结果；只借“电磁阀卡开→储罐溢流→更换耐腐蚀电磁阀”的定性机理，挂 `13-r9` 低置信，不计型号级覆盖，不套 6 个月寿命、4 个罐数量或 EASMT/CKM 型号。

## 原文摘录（Plast-O-Matic, `Case History: Water Utility Problems Solved in Florida`）

> The Jacksonville Electric Authority provides electric, water, and sewer utility services. The city uses sodium hypochlorite in lieu of traditional gas chlorination to disinfect the water supply.

> In several applications, they use a brine solution to generate their own sodium hypochlorite. This generator process involves mixing sea salt with soft water to create a brine solution, which is then electrolyzed and produces a dilute chlorine solution.

> The original construction used common metal solenoid valves for the soft water make-up lines to the fiberglass brine tanks. After just six months of operation, one badly corroded metal valve stuck in the energized open position which caused a tank overflow.

> When the plant maintenance crew called Harrington Industrial Plastics for help, we recommended Plast-O-Matic non-metallic EASMT direct acting solenoid valves to solve the problem. They have since replaced the water make up valves on all four tanks with Plast-O-Matic.

> While working in the plant we were approached with another challenge. They had PVC ball check valves in a horizontal line of diluted brine solution which would not check when the line depressurized. Due to the close tolerances of the piping system, it would prove difficult to re-install another type check valve in the same position without doing substantial re-piping. Enter the Plast-O-Matic Series CKM. Because of the CKM’s unique design, it could be installed downstream in a vertical, north to south flow orientation and still provide reliable checking. The original check valve was left in position (minus the ball) and the newly installed Plast-O-Matic check valve is working great! The CKM was soon retrofitted on each of the generator skids.

## 使用边界（非原文）

- 本案例只借“电磁阀腐蚀/失效卡开 → 补液不止 → 储罐溢流 → 更换耐腐蚀电磁阀”的定性机理，挂 `13-r9` 低置信；JEA 的阀是盐水储罐软水补给阀，EASYCHLORGEN `13-r9` 是外部产品储罐高液位对应的电磁阀，罐体与阀故障机理不同，不写成同结构/型号级覆盖。
- 稀释盐水管线 PVC 球式止回阀不止回仅作 `13-r10` 边界，不挂；不借 6 个月、4 个罐、EASMT/CKM 型号；来源为厂商案例、无日期、无独立验证，只作 L2 低置信弱旁证，不新增原因。