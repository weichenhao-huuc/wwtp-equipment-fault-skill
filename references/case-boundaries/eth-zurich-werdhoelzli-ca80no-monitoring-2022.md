# C3 边界，不挂载、不计覆盖：苏黎世 Werdhölzli 污水厂 CA80NO 在线亚硝酸盐正向监测（同型号、无故障四要素）

- 作者：Nicolas Walpen、Adriano Joss、Urs von Gunten
- 标题：Application of UV absorbance and electron-donating capacity as surrogates for micropollutant abatement during full-scale ozonation of secondary-treated wastewater
- 期刊：Water Research 209 (2022) 117858；DOI 10.1016/j.watres.2021.117858；ETH Zurich Research Collection 永久链接 https://doi.org/10.3929/ethz-b-000518961
- 发布日期：2022-02-01（ETH Research Collection 记录；期刊卷 209）
- 原文 URL：https://www.research-collection.ethz.ch/bitstream/20.500.11850/518961/3/1-s2.0-S0043135421010526-main.pdf
- 摘录日期：2027-01-02
- 来源性质：开放获取同行评议期刊论文（`journal_article`）
- 对象：瑞士苏黎世市政污水处理厂 Werdhölzli（设计规模 670,000 人口当量）臭氧反应器进水在线亚硝酸盐监测，使用 Endress+Hauser CA80NO 在线亚硝酸盐分析仪（同型号）。该分析仪与 CAS51D 光谱吸收传感器一起用于臭氧投加的前馈/反馈控制；论文报告在线亚硝酸盐浓度 0.06–0.33 mgN/L 并呈日变化，未报告分析仪发生任何故障或维修。

## 原文摘录

> The EDC analyzer was installed at the ozonation reactors of the municipal wastewater treatment plant Werdh¨olzli in Zurich, Switzerland. The treatment plant has a capacity of 670′000 person equivalents.

（注：PDF 抽取将“Werdhölzli”的“ö”显示为“¨o”，本文件书名/标题与正文统一写作 Werdhölzli；引文保留抽取原样。）

> The ozonation process was monitored by measuring (i) the absorption at 254 nm (a254 nm) of the unfiltered in- and effluent using a flow-through spectrophotometer equipped with a flash lamp (CAS51D, Endress+Hauser, Switzerland) and (ii) the nitrite concentration in the influent using a nitrite analyzer (CA80NO, Endress+Hauser, Switzerland).

> Nitrite concentrations measured on-line ranged from 0.06 to 0.33 mgN L−1 in agreement with values for similar nitrifying wastewater treatment plants (Schindler Wildhaber et al., 2015) and also followed a diurnal pattern with maximum daily values typically reached between 17:00 and 19:00.

## 对象判断

- 原文明确给出同型号 `CA80NO, Endress+Hauser, Switzerland`，并给出具体厂名/地点：瑞士苏黎世市政污水处理厂 Werdhölzli（670,000 PE）。
- 该分析仪在论文中作为臭氧工艺在线监测设备正常运行：在线亚硝酸盐 0.06–0.33 mgN/L，呈日变化，用于臭氧投加控制。文中没有出现标定失败、比色皿污染、光度计故障、无样品/液体不足、泵管/过滤垫寿命、泄漏检测、温度报警、电子模块故障或任何诊断代码。
- 论文研究对象是 UV 吸光度与电子供体容量（EDC）作为微污染物削减替代指标，不是 CA80NO 的故障诊断或维修；没有故障现象、检查原因、处置结果和修后验证。

## 为何不能硬挂 / 借用边界

- **同型号但无故障事件**：同型号 CA80NO 只能证明该型号在大型市政污水厂臭氧工段有现场应用，不能挂接到本线 21 条故障/61 条原因中的任何一条。
- **无四要素**：具体厂/站/机明确（Werdhölzli，CA80NO），但无故障现象、无检查原因、无处置结果；仅报告正常测量浓度和日变化。
- **不套数值/不借论文数据**：论文中的 0.06–0.33 mgN/L、日变化时段、670,000 PE、取样/预处理细节（该论文使用 EDC analyzer 的取样系统）、臭氧投加控制方式均不得写成 CA80NO 故障阈值、维护周期或处置判据；论文中 CAS51D、EDC analyzer、臭氧工艺不属本线分析仪本体。
- **仅作 C3 边界保留**：用于证明同型号 CA80NO 有公开、可溯源的污水厂现场运行记录，但无故障四要素；不进入任何 fault YAML，不计型号级覆盖。

## 四要素核对

- 具体厂/站/机：明确（瑞士苏黎世市政污水处理厂 Werdhölzli，Endress+Hauser CA80NO 在线亚硝酸盐分析仪）。
- 故障现象：无（论文仅报告在线亚硝酸盐正常测量 0.06–0.33 mgN/L 与日变化）。
- 检查原因：无（无故障检查与原因诊断）。
- 处置结果：无（无维修/更换/校验处置）。
- 结论：同型号正向现场应用、无故障四要素，只能作 C3 边界，不挂载。
