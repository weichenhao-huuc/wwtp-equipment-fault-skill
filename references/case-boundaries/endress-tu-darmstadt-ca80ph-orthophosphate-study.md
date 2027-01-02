# C3 边界，不挂载、不计覆盖：TU Darmstadt 试验污水处理厂 CA80PH 正磷酸盐长期比对（同型号，正向方法比对，无故障四要素）

- 作者：Dr Petra Gahr（Application specialist, Endress+Hauser Conducta GmbH+Co.KG）
- 标题：On the trail of orthophosphate — Measurement of orthophosphate in municipal wastewater treatment plants
- 文档号/版本：WP01112C_EN_1.19（Endress+Hauser 白皮书，共 19 页；PDF 正文未标具体发布日期）
- 原文 URL：https://bdih-download.endress.com/files/DLA/005056A500261EEA97D95F030A66C620/WP01112C_EN_1.19_On_the_trail_of_orthophosphate.pdf
- 摘录日期：2027-01-02
- 来源性质：厂商官方技术白皮书（`manufacturer_article`）
- 对象：德国达姆施塔特工业大学（TU Darmstadt）试验污水处理厂（trial treatment plant），测点为生物反应器出水（Bioreactor output）；使用一台 Endress+Hauser Liquiline System CA80PH 在线正磷酸盐分析仪进行约四个月长期测量，并与实验室按 DIN EN ISO 6878 钼蓝法测定的正磷酸盐结果进行统计比对。

## 原文摘录

> As an example of this kind of application, a long-term measurement was conducted in a trial treatment plant of TU Darmstadt (measuring point: Bioreactor output) and orthophosphate concentrations ≤0.2 mg / L (o-PO4-P) were monitored by means of a CA80PH online analyzer. As a reference measurement, the molybdenum blue method was carried out to DIN EN ISO 6878 in the laboratory.

> Over a period of four months, samples were taken at regular intervals from a container (Figure 7 “Laboratory”) and measured in the lab in accordance with the DIN blue method. At the same location, a ceramic membrane filter took samples for an online analyzer (Figure 7 “CA80PH”).

> It was possible to show that the results of the online analyzer tally with the results of the laboratory measurements. While measured value fluctuations were observed with the CA80PH and in the laboratory tests, the differences in the respective means were not significant.

## 四要素核对

- 具体厂/站/机：有。德国 TU Darmstadt 试验污水处理厂，生物反应器出水测点；Endress+Hauser CA80PH 在线正磷酸盐分析仪（同型号）。
- 故障现象：无。原文所述“measured value fluctuations”是长期比对中在线仪与实验室平行测定的测量值波动，结论是两者均值差异不显著、结果吻合；不是 CA80PH 的故障报警、诊断代码、标定失败、光度计故障或过程值超范围事件。
- 检查原因：无。没有针对故障的检查步骤与原因判定；实验室 DIN 钼蓝法是比对基准，不是对分析仪故障的排查。
- 处置结果：无。没有维修、换件、清洗、标定纠错或修后验证；结论为在线仪与实验室结果一致。

## 为何不能硬挂 / 借用边界

- **同型号但无故障事件**：原文明确写 CA80PH 同型号及具名试验厂/测点，但属于方法比对与正向性能验证，不能挂接到本线 26 条故障/61 条原因中的任何一条。
- **“波动”不是故障现象**：原文的测量值波动同时出现在 CA80PH 与实验室测试中，且均值差异不显著；不得把该表述硬挂到“不合理测量值”“过程值超出规格”“比色皿污染”“标定失败”等任何原因，也不得据此推断发生了标定/清洗/维修。
- **不套数值/不借论文数据**：原文 0.2 mg/L（o-PO4-P）、四个月、八个测量区间、TU Darmstadt 试验厂、陶瓷膜过滤器取样等信息属该研究背景，不得写成 CA80PH 故障阈值、量程、维护/校准周期或处置判据；陶瓷膜过滤器不属本线分析仪本体。
- **仅作 C3 边界保留**：用于证明同型号 CA80PH 有公开、可溯源的具名试验厂长期运行与实验室比对记录，但无故障四要素；不进入任何 fault YAML，不进入 references/cases，不计型号级覆盖。
