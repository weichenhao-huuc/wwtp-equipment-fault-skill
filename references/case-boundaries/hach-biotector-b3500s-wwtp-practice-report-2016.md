# C3 边界，不挂载、不计覆盖：BioTector B3500s 在市政污水厂出水 TOC 监测的实践报告（更换旧机/比对，非 B3500s 故障）

- 来源/原文标题：PRACTICE REPORT: TOC ANALYSIS（Hach/BioTector 实践报告，第三方代理商 PT Detagg Presical Indonesia 托管 PDF）
- 发布/更新：2016-07（第三方托管 PDF 标注）
- 原文：https://www.detagg.com/media/documents/catalog/hach-hach-biotector-b3500e-online-toc-analyser-0-250-mg-l-c-1-stream-230-v-ac-bebaaa152aab2/004-8e26d08a0b4f9924.pdf
- 摘录日期：2026-12-31
- 来源性质：厂商实践报告第三方副本（`third_party_copy`）
- 对象：某市政污水处理厂（未具名，处理规模设计 320,000 PE、实际平均约 150,000 PE）出水 TOC 监测；Biotector B3500s + Sigmatax 2

## 原文摘录

> According to the regional authority requirements, the TOC content must be continuously monitored in the effluent of wastewater treatment plants that handle ≥ 100,000 PE. Since part of the organically bound carbon exists in undissolved form, the measurement of TOC concentration requires the introduction of a representative solid fraction, and the sample must be homogenised by ultrasonic digestion in accordance with ISO/CEN EN 1484. Analysis of a filtered or sedimented sample would lead to incorrect measurement results.

> Until 2013, the TOC content of water in the plant effluent was measured by a Toctax analyser in combination with the Sigmatax ultrasonic homogeniser. While this instrument combination was robust and easily maintained, it had become outdated and was replaced by the Biotector B3500s analyser and the Sigmatax 2 homogeniser, which had already demonstrated reliability in combination with other analysers. Following a trial installation, in which the measurement data of the Biotector B3500s (fig. 2) was compared with laboratory measurement values and the measured values from the old instrument over a period of four weeks, the system was seamlessly transitioned to permanent operation.

> Figure 3 shows the results of the hourly online measurements performed from 6 November to 23 December, compared to the laboratory measurements performed on a two-hour mixed sample. In this figure, a relatively constant difference of approx. 2 mg/L TOC can be detected between the laboratory values and the online measurements. The primary cause of this difference is the hard water in the intake area of the treatment plant, i.e. a high concentration of inorganic carbon (TIC, Total Inorganic Carbon). The degree of hardness of 18 °dH corresponds to approximately 38 mg/L TIC. Before each actual TOC measurement, the inorganic carbon must be removed by acid treatment and extraction of the resulting carbon dioxide. In this laboratory test, neither the amount of acid used nor the exposure time is sufficient to fully remove the large quantity of inorganic carbon.

## 对象判断

- 这是 B3500s 在市政污水厂出水监测中的安装/比对实践报告，涉及旧 Toctax 分析仪更新为 B3500s + Sigmatax 2，以及 6 Nov–23 Dec 的在线与实验室比对。
- 图中约 2 mg/L 的差异被原文归因于实验室手工酸化吹扫对高 TIC（18 °dH 对应约 38 mg/L TIC）去除不完全，属于实验室比对差异，不是 B3500s 故障或报警事件。
- 原文未给出污水厂名称，也没有“故障现象 → 检查原因 → 更换/维修 → 恢复结果”的设备事件。

## 为何不能硬挂 / 借用边界

- 四要素缺少故障现象、检查原因、处置结果；不能把“旧机 Toctax 过时被替换”写成 B3500s 的故障维修案例。
- 原文的 TIC 差异（约 2 mg/L、18 °dH、38 mg/L TIC）是实验室方法差异，不能挂到 `reaction-error`、`calibration-fault`、`concentration-overflow` 等 cause，也不能当作分析仪故障阈值。
- 厂名匿名且属厂商实践报告，按规则只入 C3 边界，不计型号级覆盖。

## 四要素核对

| 对象 | 故障现象 | 检查原因 | 处置结果 |
| --- | --- | --- | --- |
| 有（B3500s，匿名市政污水厂） | 无 B3500s 故障；仅旧机过时与实验室比对差约 2 mg/L | 差异归因于实验室 TIC 酸化吹扫不完全 | 旧机更换为 B3500s + Sigmatax 2，四周边比对后转永久运行；非故障维修 |
