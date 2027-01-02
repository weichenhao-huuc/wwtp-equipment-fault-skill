# C3 边界，不挂载、不计覆盖：Yarra Valley Water 9 座污水厂 TSS/MLSS 传感器读数失准（跨 4 厂商、无 Hach TSS sc、校准曲线问题）

- 作者：James Portlock（Maintenance Operator, Yarra Valley Water）
- 标题：Improving Reliability and Operator Confidence in Total Suspended Solids Sensors
- 会议：WIOA Victoria Conference 2022（URL 文件名 `2022_VIC_WIOA_Conf_James_Portlock.pdf`）
- 年份：2022（按会议文件名；PDF 正文未印年份）
- 原文 URL：https://wioa.org.au/wp-content/uploads/2025/01/2022_VIC_WIOA_Conf_James_Portlock.pdf
- 摘录日期：2027-01-02
- 来源性质：行业协会会议论文（`journal_article`，WIOA 网站公开 PDF；非厂商宣传稿、非期刊）
- 对象：Yarra Valley Water 在墨尔本北部和东部 9 座污水处理厂（STP）的约 20 台在线 TSS/MLSS 传感器，跨 4 家厂商、2 种测量原理；参考文献列出 WTW、Endress+Hauser、Cerlic 手册，未出现 Hach，也不是 Hach TSS sc 系列。

## 原文摘录

> A regular discussion point at weekly operations toolbox meetings and monthly team meetings was the dissatisfaction and mistrust in the performance of the total suspended solids (TSS) sensors used to measure the suspended solids of the mixed liquor (MLSS) in the aeration basins at 9 sewage treatment plants (STP) located throughout the northern and eastern Melbourne metropolitan region.

> It was a common issue at all treatment plants, spanned 4 instrument manufacturers and 2different measuring techniques and lead to an increase in operator stress levels due to the extra operational and contract labour costs required for process rehabilitation, higher plant running costs and increased licence excursions.

> One example includes a plant where the instrument's reading, in between calibrations, rose from 5000 to 6300mg/l whereas the actual measured MLSS levels had risen from 5000 to 8500 mg/l.

> In YVW's case, all instruments were set to use a one-point adjustment of the straight-line factory calibration and it can be seen in Figure 3., against internal moisture analysis test results, the application of a one-point adjustment to a multi-sloped `curve' would provide more consistent correlation between instrument reading and sample test results.

> Changing to use of the multi-sloped curve at the Whittlesea pilot site reduced error between instrument readings and sample results to less than 10% error in over 80% of the results.It was then implemented at the other 8 sites with similar positive results.

> TSS sensor operation manuals of the following manufacturers: WTW, Endress + Hauser and Cerlic.

## 对象判断

- 论文记录的是 Yarra Valley Water 9 座污水厂约 20 台 TSS/MLSS 在线传感器读数置信度低（低于 20%）、校准间漂移大于 10% 的问题；以 Whittlesea 污水厂为试点，将单点直线校准调整为多斜率曲线后，80% 以上结果误差小于 10%，随后推广至其余 8 座厂。
- 涉及 4 家厂商、2 种测量原理；参考文献只有 WTW、Endress+Hauser、Cerlic 三家手册，未写 Hach，未写 TSS sc 系列或任何 TSS sc 控制器错误/警告代码。
- 问题是“单点/直线工厂校准曲线不适合混合液基质”，属于测量代表性与校准曲线配置问题，不是 TSS sc 手册表 1/表 2 所列的 7 类故障/告警（CAL. INSUFF.、ZERO、CAL REQUIRED、MEAS OVERRANGE、EE RSRVD ERR/探头错误、LED FAILURE、更换擦拭器片、GASKET、TEST/MAINT）。

## 为何不能硬挂 / 借用边界

- 对象不是 Hach TSS sc 系列（甚至不能确认含 Hach 产品），属于跨品牌/跨型号/跨结构材料；无法满足同型号四要素，也不能计型号级覆盖。
- 现象与原因不在本线 11 条现有原因内：论文未出现 CAL. INSUFF. --/+/ZERO/CAL REQUIRED 报警，也未确认探头电子部件、LED、擦拭器、垫片、计数器或安装位置超量程等任一原因；把“读数漂移/校准曲线不合适”硬映射到 `calibration-fault` 会凭空新增原因并违背原文。
- 可作为“TSS/MLSS 在线传感器读数漂移不一定是探头硬件故障，校准曲线/取样代表性也会造成系统性偏差”的 C3 背景边界，但不挂载、不计覆盖，不把文中单点/多斜率做法、误差限值或校准周期套到 TSS sc 系列。

## 四要素核对

- 具体厂/站/机：部分（Yarra Valley Water 及 9 座 STP、Whittlesea 试点具名到公用事业和厂级；但未写单台设备编号/具体型号，且非 Hach TSS sc）。
- 故障现象：有（在线 TSS/MLSS 读数失准、校准间漂移、运维人员置信度低）。
- 检查原因：有，但为校准曲线/取样代表性问题，不在本线原因表。
- 处置结果：有（改用多斜率曲线后 80% 以上结果误差 <10%，推广至其余 8 厂）。
- 结论：现象—原因—处置链完整，但跨品牌且无 Hach TSS sc、原因不在本线 cause 表，只能作 C3 边界，不挂载。
