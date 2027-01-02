# C3 边界，不挂载、不计覆盖：Texas TCEQ TU5300 sc 膜过滤浊度替代方法澄清函（监管性能比对、无故障四要素）

- 作者：Texas Commission on Environmental Quality（TCEQ）；文件落款 Mr. Richard E. Leggett
- 标题：Clarification for the Use of an Alternative Technology to Monitor the Turbidity in Drinking Water Produced by Membrane Units at Public Water Systems in Texas, Hach TU5300 Turbidimeter
- 发布日期：2024-05-08
- 原文 URL：https://www.tceq.texas.gov/downloads/drinking-water/plan-technical-review/challenge-studies/pws-cg_travis_co_20240508_clarification.pdf
- 摘录日期：2027-01-02
- 来源性质：美国得克萨斯州 TCEQ 政府监管公开技术审查/澄清函（`official_public`）
- 对象：得克萨斯州公共供水系统膜处理单元浊度监测替代方法/技术审查，涉及 Hach TU5300 sc 与参比 Hach FT 660 浊度仪在多个设施（Facility 2M/3M/7M 等）的比对研究；文件结论认为比对数据表明 Hach TU5300 sc 浊度仪可满足 30 TAC §290.111(f)(2)(D)(v) 对膜单元直接完整性测试 0.15 NTU 范围读数要求（配合 Hach Method 10258 Rev.1.0/2.0）。

## 原文摘录

> The spike recovery comparisons at 0.00164 and 0.10144 NTU demonstrate that at turbidity levels below 0.15 NTU, the Hach TU5300 sc turbidimeter produces comparable results to a Hach FT 660 turbidimeter. The maximum NTU difference documented in the 0.00164 and 0.10144 NTU comparisons is 0.00488 NTU, which is well below the 0.05 NTU turbidimetric comparison criteria stated in Figure 1 for this study. Additionally, the review of the study notes that %recoveries outside of 90 – 110% were obtained at the 0.00164 NTU comparison, with differences that meet the comparison criteria stated in Figure 1 for results <1.0 NTU. The TCEQ review also notes the downward trend in %Recovery for the 0.00164 NTU spikes, with Spike No. 15 having an average spike recovery of 72.8%. Spike recoveries greater than ±25% can be avoided by a water system establishing standard recovery criteria as well as adhering to the ±0.05 NTU criteria stated in Figure 1 for results (<1.0 NTU).

> All of the verification standards in Table 16 met the ±10% study protocol criteria.

> Conclusion: The comparability studies data indicate that the Hach TU5300 sc turbidimeter is adequate for meeting the requirements in 30 TAC §290.111(f)(2)(D)(v) for reading turbidity levels in the 0.15 NTU range for direct integrity testing of a membrane unit when using Hach Method 10258, Revision 1.0 (January, 2016) and Revision 2.0 (March, 2018).

## 对象判断

- 具体厂/站/机：文件为得州监管澄清函/挑战性研究审查，涉及公共供水系统膜处理单元（Facility 2M/3M/7M 等匿名设施编号）与同型号 TU5300 sc；未给出具体水厂全名/运行故障、没有仪表位号、故障发生日期或维修记录。
- 故障现象：无。文件讨论的是方法比对、加标回收率（spike recovery）和校准验证标准符合性；某些加标回收率超出 90–110%（如 Spike No.15 平均 72.8%）属于方法/加标试验数据偏差，并非分析仪故障、报警或诊断代码，也没有故障排查过程。
- 检查原因：无分析仪故障检查或原因诊断；只有监管对比对试验数据的审查。
- 处置结果：无维修/更换/清洗/校准/验证处置及修后验证；只有方法获批结论。

## 为何不能硬挂 / 借用边界

- **监管性能澄清非故障案例**：文件是 TCEQ 对 TU5300 sc 作为膜过滤替代浊度监测方法的批准/澄清，不是分析仪现场故障报告；无四要素。
- **加标回收率偏差不是本线故障**：不能把 spike recovery 超 90–110% 或 72.8%、138.0% 等数值写成 `turbidity-too-high`、`calibration-due`、`verification-due`、`contamination-alarm` 或任何 cause 的故障现象；文中验证标准满足 ±10% 的结论也不能写成校准/验证到期或故障处置。
- **不套数值/不套监管限值**：不引用其 0.00164/0.10144/0.49174/0.50101 NTU、610 个读数、±0.05 NTU、±10%、0.15 NTU、30 TAC §290.111 等数值/法规限值作为本线量程、精度、校准/验证或处置判据；本线阈值仅以 TU5300 sc/TU5400 sc 手册为准。
- **仅作 C3 边界保留**：用于记录政府监管公开文件中有 TU5300 sc 性能/合规审查材料，但无故障四要素；不进入任何 fault YAML，不计型号级覆盖。

## 四要素核对

- 具体厂/站/机：部分（得州公共供水系统膜处理设施，以 Facility 编号表示；同型号 TU5300 sc；无具体水厂名称、位号或故障日期）。
- 故障现象：无分析仪故障/报警；仅有加标回收率数据偏差的方法审查内容。
- 检查原因：无故障检查与原因诊断。
- 处置结果：无故障维修/更换/校准/验证处置及修后验证。
- 结论：监管性能比对/澄清函、无故障四要素，只能作 C3 边界，不挂载。
