# C3 边界，不挂载、不计覆盖：捷克原水厂 TU5300 sc+ACM 四个月评估（同型号、无故障四要素）

- 作者：Vadim B. Malkov、Vladimir Pavlita（Hach）
- 标题：New TU5 Series Process Turbidimeter for Raw Water Monitoring
- 文档号/日期：DOC043.52.30427，April 19（2019-04）
- 原文 URL：https://cdn.hach.com/7FYZVWYB/at/5488f48rc5wpk8htm5ts9n/DOC0435230427.pdf
- 摘录日期：2027-01-02
- 来源性质：Hach 厂商应用研究文（`manufacturer_article`）
- 对象：捷克共和国某地表水处理厂（surface water treatment plant）水库原水浊度监测，原水浊度通常 2–5 FNU、偶发峰值 25 FNU；对配备自动清洗模块（ACM，纤维擦拭器）的 TU5300 sc 进行约 4 个月评估，与既有 Hach Ultraturb sc 参比分析仪对比（每 5 分钟记录，32,106 个对比点，浊度跨度 0.4–35 FNU）；原文称样品瓶 115 天后仍清洁，ACM 每 12 小时清洗一次。

## 原文摘录

> A water treatment plant in the Czech Republic required permanent raw water turbidity monitoring. This plant uses source water from a reservoir, with turbidity between 2-5 FNU and occasional peaks of 25 FNU. The high turbidity increases the fouling risk for any optical measuring cell.

> The treatment plant ran a 4-month evaluation of the TU5300 sc turbidimeter equipped with the Automated Cleaning Module (ACM). The evaluation verified the performance of the TU5300 sc with ACM against a reference analyser, the Hach® Ultraturb sc, which was a proven solution for this application.

> As seen in Figure 1, readings between the two analysers trended well during the test on reservoir water within a turbidity span of 0.4 to 35 FNU. The chart also shows readings of the TU5300 sc’s flow sensor. Sample loss during the plant maintenance made it more challenging to maintain consistent sample flow. The sample flow to the TU5300 sc was regulated using two regular ¼” (6 mm tubing OD) ball valves.

> During the test, all data were collected and analysed biweekly on average. The numerical test results in Table 1 confirmed consistent performance of the TU5300 sc when applied to challenging sample conditions. Additionally, the ACM with fibre wiper eliminated any need for manual interaction with the sample vial – it was clean after the 4-month test, see Figure 3.

> The greatest difficulty was to maintain sample flow within the specifications after the frequent sample losses during plant maintenance events. While it presents a manual step, it takes only a few seconds to turn the ball valves off/on twice and then readjust the flow (displayed on the controller screen) to an acceptable value between 0.2 and 0.8 L/min by partially closing the outflow valve.

> The new TU5300sc analyser may be used for measuring raw water successfully, given the turbidity and other major parameters are within specified range and with several conditions: • The ACM with fibre wiper is implemented. • The supplied outlet needle valve is replaced with a standard ¼” (6 mm) ball valve (Hach PN 5743700). • The flow is closely monitored and restored as needed.

## 对象判断

- 具体厂/站/机：有国家、厂类型与同型号 TU5300 sc + ACM（纤维擦拭器），以及参比 Ultraturb sc；厂名匿名，未给出具体厂/站名、仪表位号或安装日期；试验小瓶 2017-10 安装、测试 115 天（见 Figure 3 图注），论文/应用文 DOC043.52.30427 April 19。
- 故障现象：无本线故障/报警/错误。原文提到原水高浊度增加光学测量池污染风险，但 ACM+纤维擦拭器在 4 个月测试中保持小瓶清洁；提到“plant maintenance events”造成“frequent sample losses”，需要频繁把流量重新调到 0.2–0.8 L/min，这是工厂检修导致样品损失后的流量恢复操作，不是 TU5300 sc 的低流量（<75 mL/min）、高流量（>1250 mL/min）或无气流（<10 mL/min）报警，也不是管子堵塞或流量调节器故障的诊断记录。
- 检查原因：无。未对分析仪进行故障检查、拆检或原因诊断；未说明流量损失属于传感器故障、管路堵塞或调节器故障。
- 处置结果：无维修/更换记录；仅有更换出口针阀为标准球阀的安装调整（为保持正压，基于初步测试）和定期手动调节球阀恢复流量；不是故障维修验证。

## 为何不能硬挂 / 借用边界

- **同型号但无故障事件**：同型号 TU5300 sc 的 4 个月原水评估，证明其在带 ACM 时可用于高污染风险原水监测；没有本线 35 条原因中任何故障的“现象→检查→原因→处置→结果”链。
- **流量内容不是 LOW FLOW/NO FLOW 原因**：文中流量波动源于厂内检修期间样品损失和手动球阀调节，未出现低流量/无气流报警，未诊断管子堵塞或流量调节器故障，也未给出维修处置结果；不能挂到 `low-flow`、`high-flow` 或 `no-air-flow` 的任一原因。
- **污染内容不是污染警报故障**：原文报告 ACM+纤维擦拭器保持小瓶清洁的正向结果，没有“污染警报”发生、检查或清洁处置记录；不能挂到 `contamination-alarm`，也不重复替代既有 BASF/WTW 弱旁证。
- **不套数值**：不引用其 2–5 FNU / 峰值 25 FNU、0.4–35 FNU、32,106 点、4 个月/115 天、每 12 小时清洗、0.2–0.8 L/min、球阀/针阀料号等作为本线量程、流量阈值、校准/清洗/擦拭器/干燥剂周期或维修判据；仅记录为 C3 边界。
- **仅作 C3 边界保留**：不进入任何 fault YAML，不计型号级覆盖。

## 四要素核对

- 具体厂/站/机：部分明确（捷克某地表水处理厂，匿名；TU5300 sc + ACM，参比 Ultraturb sc；未给具体厂名/位号）。
- 故障现象：无分析仪故障/报警；仅有厂内检修导致样品损失、需手动恢复流量的运行挑战。
- 检查原因：无分析仪故障检查与原因诊断。
- 处置结果：无故障维修/更换/校准处置及修后验证。
- 结论：同型号正向应用评估、无故障四要素，只能作 C3 边界，不挂载。
