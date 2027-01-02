# C3 边界，不挂载、不计覆盖：MPW Industrial Services 选用 CA80SI 替代他厂硅表（同型号正向应用；他厂故障非 CA80SI 故障）

- 作者：Endress+Hauser（客户案例研究，未署个人作者）
- 标题：MPW Industrial Services optimizes water treatment with Endress+Hauser Liquiline System CA80SI silica analyzer — Company boosts reliability and efficiency by standardizing on liquid analysis instrumentation
- 文档号/版本：CS01947C24EN012400（文件名；2024-12，PDF 未另标具体日期）
- 原文 URL（英文 PDF）：https://www.us.endress.com/_storage/asset/10172170/storage/master/file/53872443/download/CS01947C24EN012400%20-%20MPW%20CA80SI%20Case%20Study.pdf
- 中文案例页 URL：https://www.endress.com.cn/zh/Endress-Hauser-group/Case-studies-application-notes/MPW-CA80SI-Case-Study
- 摘录日期：2027-01-02
- 来源性质：厂商官方案例研究（`manufacturer_article`）
- 对象：北美工业清洗与工业水处理服务商 MPW Industrial Services，其美国俄亥俄州 Hebron 设施及移动式超滤/反渗透（UF/RO）水处理系统；先使用某他厂硅分析仪遇到可靠性问题，后在美国率先试用 Endress+Hauser Liquiline System CA80SI 硅酸盐分析仪并推广。

## 原文摘录

> Challenge: MPW Industrial Services faced several significant challenges with another manufacturer’s silica analyzers.

> Design drawbacks, such as tubing that could leak process water onto the main circuit board, led to frequent failures and reliability issues. MPW’s operational model, which involves frequent starts and stops, was incompatible with the previous analyzers, causing reagent wastage and staining in the reaction chambers. This staining compromised measurement accuracy, as the colorimetric process used by the analyzers was highly sensitive to any discoloration or deformities in the chamber.

> Solution: Endress+Hauser and George E. Booth, Co. introduced the Liquiline System CA80SI silica analyzer, which MPW piloted first in the United States.

> The CA80SI’s robust design eliminated the risk of water damage to electronics, significantly improving reliability.

> Endress+Hauser’s Liquiline System CA80SI silica analyzer on-site at MPW’s Hebron, Ohio facility

## 四要素核对

- 具体厂/站/机：部分有。美国俄亥俄州 Hebron 的 MPW Industrial Services 设施与移动式 UF/RO 水处理系统；CA80SI 同型号。但发生故障的是“another manufacturer’s silica analyzers”，原文未给该他厂品牌、型号、位号或数量；CA80SI 是替代后的新机，不是故障机。
- 故障现象：有他厂设备现象，无 CA80SI 故障现象。原文称他厂硅分析仪“管路可能将工艺水泄漏到主电路板上，导致频繁故障”“频繁启停与旧分析仪不兼容，造成试剂浪费和反应池染色，染色影响比色测量准确度”；CA80SI 侧只有“提高可靠性、降低维护、消除电子部件进水损坏风险”等正向结果，未报告 CA80SI 自身任何报警、诊断代码、故障现象或数据异常。
- 检查原因：仅他厂设备有设计原因概括（管路设计缺陷、旧机不适应频繁启停）；无 CA80SI 故障检查与原因判定；无维修拆检、测量、验证记录。
- 处置结果：非故障维修处置。MPW 的处置是用 CA80SI 替换他厂硅分析仪并标准化 E+H 仪表，未给出故障机维修/换件/清洗后的复测结果；CA80SI 自身无故障处置。

## 为何不能硬挂 / 借用边界

- **故障主体不是 CA80SI**：原文明确故障对象是“another manufacturer’s silica analyzers”（他厂、无品牌无型号），“漏工艺水到主电路板→频繁故障”和“频繁启停→反应池染色→影响比色准确度”均不能记到 CA80SI 账上，也不能反推 CA80SI 会发生同样故障。
- **同型号但 CA80SI 无故障事件**：CA80SI 只作为替换后的正向方案出现（远程 Web 访问、自动启停、降低试剂消耗/染色、与 Allen-Bradley 控制兼容、低 ppb 标定读数更一致）；无 CA80SI 的报警、诊断代码、检查原因和维修处置，四要素不成立。
- **不作跨品牌弱旁证**：他厂硅分析仪虽同属比色法硅表，但原文未给品牌/型号，无故障机的检查过程、处置动作与修后验证（仅整机替换），不满足四要素证据链；不能挂到本线 `unreasonable-measurement-value` c4（比色皿脏污）、`photometer-fault`、`electronic-module-fault`、`display-not-lit`、`no-sample`、`leak-detection` 或任何其他原因，也不作“他厂故障”泛化旁证。
- **不套数值/不借结论**：文中“低 ppb 范围读数更一致”、远程诊断、自动启停减少试剂消耗/染色等为厂商案例结论；不得写成 CA80SI 量程、标定周期、维护周期、控制逻辑或故障处置判据；移动式 UF/RO 系统、Allen-Bradley 控制系统、George E. Booth 服务商均不属本线分析仪本体。
- **仅作 C3 边界保留**：证明同型号 CA80SI 在美国工业水处理/移动 UF/RO 场景有公开、可溯源的具名应用与 2024 年供应商案例，但无 CA80SI 故障四要素；不进入任何 fault YAML，不进入 references/cases，不计型号级覆盖。
