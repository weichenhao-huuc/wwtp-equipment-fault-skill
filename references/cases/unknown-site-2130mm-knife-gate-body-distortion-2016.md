# 案例：2130 mm（84 in）大口径刀闸阀因安装螺栓张力/垫片压缩力矩致阀体弯曲变形、整体密封环闭合（跨品牌/未知型号/未具名厂低置信弱旁证）

- 案例 id：`unknown-site-2130mm-knife-gate-body-distortion-2016`
- 作者：Christopher Trautner（University of California, San Diego；P.E., S.E.）、Rasko Ojdrovic（Simpson Gumpertz & Heger；Ph.D., P.E.）
- 标题：Forensic Analysis of a Large-Diameter Knife Gate Valve Performance
- 来源：ASCE, *Pipelines 2016: Out of Sight, Out of Mind, Not Out of Risk*（Kansas City, Missouri, USA, 17–20 July 2016），Pages 1072–1082；2016-07-14 在线出版
- DOI / 原文 URL：https://doi.org/10.1061/9780784479957.100 ；https://ascelibrary.org/doi/10.1061/9780784479957.100
- 会议主办方/作者单位项目页：https://www.sgh.com/insight/forensic-analysis-of-a-large-diameter-knife-gate-valve-performance/
- 来源性质：ASCE 会议论文（Pipelines 2016；同 `references/provenance.yaml` 的 `journal_article` 口径：期刊/会议论文）；非厂家 IOM、非厂商宣传。摘要与作者/会议/页码题录经 ASCE Library 页面核对，SGH 项目页有相同摘要；正文关键段经公开检索片段核对（全文为付费墙，未下载完整 PDF，未声称读遍全文）。
- 摘录日期：2026-12-30
- 适用边界：对象为 **2,130 mm（84 in）大口径刀闸阀（KGVs）**，原文未写阀门品牌、型号、水厂/项目名称，也未写具体管道压力、螺栓力矩、口径除 2,130 mm 外的其他尺寸；结构为“钢板闸板在阀体整体式密封环（integral seal rings）之间升降”，**不是** WEY MF/MG/MH 的两片阀体、横向密封/chest、连接叉/行程结构。只作 WEY 手册 `6-r7`“Valve distorted during mounting（安装时阀门变形）→ 松开法兰螺栓按说明重新拧紧”的**跨品牌、未知型号、未知结构、未具名厂低置信机理弱旁证**：借“安装法兰螺栓张力/垫片压缩力矩使大口径刀闸阀阀体弯曲变形、密封环间隙改变”的机理方向；不借其结构、原因范围、处置（焊短管延伸法兰）、84 in 数值、材质/螺栓力矩/变形量，不计 WEY MF/MG/MH 型号级覆盖；不挂 `6-r8`（两片阀体间密封胶损坏）及其他 16 条原因。

## 1. 设备与场景

- 对象：2,130 mm（84 in）直径刀闸阀（KGVs），用于管线系统作为开/关阀及隔离/检修其他系统部件。原文未写明所属水厂/泵站/工程名称、品牌与型号。
- 结构要点（原文摘要）：刀闸阀通过将钢板闸板降入阀体上两个整体式密封环（seal rings integral to the valve body）之间来工作。阀体连接侧含碳钢侧与不锈钢（SS）/Vanstone 法兰侧；法兰与相邻管道之间设橡胶垫片，连接螺栓穿过阀体/法兰盲孔并产生预紧与垫片压缩载荷。

## 2. 故障现象、检查原因与处置结果

- **故障现象**：2,130 mm 刀闸阀出现运行/性能问题，包括密封环间隙（seal-ring clearance）与开启公差/动作容差（opening tolerance）问题。
- **检查/分析方法**：对阀体、管道法兰、橡胶垫片接触做非线性有限元分析（含自重力、内部水压、连接螺栓张力、垫片压缩载荷），并与实测变形对比；结果表明**螺栓扭矩加载步产生的变形最显著**，螺栓盲孔剪切力与垫片压缩反力形成绕阀体圆周的弯矩，使阀体外壳向内弯曲、整体密封环显著闭合；碳钢侧垫片压力更均匀、压缩合力距拉伸合力更远，因而弯矩与弯曲变形更大；SS 侧虽有较大螺栓扭矩，但 Vanstone 法兰转动使垫片压力集中在较大半径处，整体弯矩反而较小。
- **处置与结果**：判定修改阀/管接口比单纯调整安装更彻底；修改方案为在阀体上焊接短“cans”（短法兰短管延伸段），把与相邻管道的连接移离密封环。分析显示修改后螺栓张力会使密封环略微张开，并可能被内部水压放大，但计算变形量下 O 形圈仍可保持水密；若干阀门修改后在场外进行了运行与泄漏试验，试验成功，剩余阀门也被修改并成功安装。原文未写修改是否同步更换密封件/螺栓，也未给出具体泄漏量或试验压力数值。

## 3. 与 WEY 手册 `6-r7` 的对应与不套用

- **可旁证 `6-r7`**：WEY `6-r7` 的故障现象为 `Leakage through valve body halves`，可能原因为 `Valve distorted during mounting`，处置为 `Untighten flange bolts and re-tighten according to instructions`。本案原文直接指出，连接相邻管道的螺栓张力（tension from the bolts connecting the valve to the adjacent pipe）与垫片压缩载荷（gasket compression loads）形成弯矩，导致阀体弯曲变形并改变整体密封环间隙/密封状态；其“安装螺栓/垫片载荷 → 大口径刀闸阀阀体变形 → 密封环配合改变”的机理方向与 `6-r7` 的“安装时阀门变形”同源，可作为**低置信机理旁证**。本案不改变 `6-r7` 的手册处置，不新增原因。
- **不挂 `6-r8`**：本案为整体式阀体上的 integral seal rings 受弯曲闭合，并非“两片阀体之间密封胶（sealant between body halves）损坏”，不能借为 `6-r8`。
- **不借什么**：不借“两片阀体之间泄漏”的现象表述（本案是密封环间隙/开启公差问题）；不借其整体式密封环、碳钢/SS Vanstone 法兰、盲孔螺栓等结构；不借其设计修改处置（焊接短管延伸段）写成 WEY 的现场处置；不借 2,130 mm/84 in、螺栓扭矩、垫片压缩载荷、变形量、O 形圈等任何数值或密封材料；不把该案例写成“按说明书复紧法兰螺栓即可解决安装变形”的证明（本案处置是修改阀/管接口）。
- **残余不确定点**：原文未写品牌/型号、具体水厂/项目、是否发生外漏或内漏及泄漏量；未给出实测变形数值的正文页；付费墙限制下仅核对摘要、SGH 项目页摘要和公开正文片段，未读完整全文图表与结论页。

## 4. 原文关键句

- 摘要（ASCE Library / SGH 两处一致）：“This type of valve operates by lowering a steel plate between two seal rings that are integral to the valve body. This paper presents an evaluation of performance problems with 2,130 mm (84 in) diameter KGVs, including seal-ring clearance and opening tolerance issues. Loads that act on the knife gate valve include self-weight, internal water pressure, tension from the bolts connecting the valve to the adjacent pipe, and gasket compression loads.”
- 摘要：“The model was used to evaluate valve deformation and determine the root cause of the observed performance issues. A favorable comparison of the model results and measured deformations is presented. We show how modeling was used to guide the design of a modification which resulted in satisfactory valve performance and provide some recommendations about design of valves of this type.”
- 正文：“The model was run for several different levels of bolt torque corresponding to the installation types listed in Table 1. In all cases, the deformations corresponding to the bolt torque load step were the most significant.”
- 正文：“It is evident that there is significant closure of the seal rings, driven mostly by deformation on the carbon steel side. The reason for this deformation of the valve is the moment that is caused by the shear traction in the blind bolt holes and the compressive reaction from the gasket (Figure 7, right). This moment acts essentially uniformly around the circumference of the valve, causing inward motion on both sides of the valve.”
- 正文（修改方案）：“The valve alteration involved welding short "cans" -- short, flanged pipe extensions -- to the valve body. The connection to the adjacent pipe was then made away from the seal rings.”
- 正文（试验与安装结果）：“Analysis of the proposed modification (Figure 10, right) indicated that bolt tension caused a slight opening of the seal rings, which was intensified by internal water pressure. However, it was determined that a watertight seal could still be achieved by the O-rings provided for the magnitude of deformations calculated. ... several valves were modified and underwent operational and leak testing off-site. The testing was successful, and the remaining valves were modified and successfully installed.”
- 正文（根因与修改判断）：“Modifying the valve was judged to be the most attractive option, due to the fact that the root cause of the problem (the bolt-tension/gasket compression moment) could only be completely eliminated by modifying the valve/pipe interface.”