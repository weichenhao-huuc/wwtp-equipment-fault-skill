# 案例：美国 Wayne Township Mountain View WWTP 的 CA80TP 取样管堵塞与空试剂瓶（同型号、厂商与用户合著）

- 作者：Howard Breder（Township of Wayne 实验室经理）、Mark Schwind（Township of Wayne 运营主管）、Chris Garaffa（PCS 客户经理）、Endress+Hauser
- 标题：Advances in Online Colorimetric Analyzer Technology
- 来源：Endress+Hauser 白皮书（Water Online 以 “Case Study / Source: Endress+Hauser, Inc.” 同步刊载）；原文未标注发布日期，运行数据截至 2017-10
- 来源性质：厂商与用户合著白皮书/案例（`manufacturer_article`，厂商自述案例，非独立第三方核验）
- 原文：https://images.cx.endress.com/Web/EndressHauserInfoserveGmbhCo/%7B32bdf73e-31c3-4c2c-a3cc-b0a76ad6af19%7D_Endress_Hauser_-_Whitepaper_-Online_Colorimetric_Analyzer_Technology.pdf
- 交叉转述：Control Global, “Process monitoring, analysis gain intelligence, but still need acceptance”, 2019-04-25, https://www.controlglobal.com/measure/analyzers/article/11301874/process-monitoring-analysis-gain-intelligence-but-still-need-acceptance （仅复述安装与运行结果，未给出下述故障事件原文）
- 摘录日期：2027-01-01
- 备注：对象为美国新泽西州 Wayne Township 的 Mountain View Wastewater Treatment Facility（13.5 MGD），2017-08 安装 Endress+Hauser Liquiline System CA80TP 总磷分析仪，并配 Y 型过滤器/取样管。原文记录投运前四个月两类现场事件：① process conditions 导致 sample tube plugging，被系统快速检测并由维护人员几乎立即解决；② 空试剂瓶也被系统检测并由操作员纠正，仅造成测量短时中断。只旁证 CA80TP 取样/吸液管道堵塞（对应 `total-phosphorus-analyzer-eh-ca80tp-no-sample` c1 的“吸液管道堵塞”分支）这类原因及“系统检测→维护处理→恢复”的处置方向；原文未写诊断代码（未确认 930 或 726/727）、未写具体维护步骤/更换部件/恢复用时，也未写二次核查方式，不套用 13.5 MGD、45 分钟、PAC 加药量等数值，不计独立第三方，不把空试剂瓶事件硬挂到未区分 726/727 的 cause。

## 原文摘录

The Township of Wayne decided to purchase and install the Liquiline System CA80TP Total Phosphorus analyzer based in part on assurances that the system would provide results consistent with the lab method.

“The Liquiline System CA80TP was easy to install compared to some of the other analyzers we tested,” said Breder. “The samples are taken automatically every 45 minutes and because of the unique Y strainer (Figure 2) sampling approach large solids are automatically filtered out and doesn’t result in the clogging challenges we were experiencing prior.”

## Results

The Liquiline System CA80TP Total Phosphorus analyzer was installed in August 2017 and the Township of Wayne is pleased with results thus far. During the first four months of operation, process conditions did lead to plugging of the sample tube which was quickly detected by the system and resolved by maintenance personnel almost immediately. This quick recovery was the result of the straightforward alarm messaging provided by the analyzer. Empty reagent bottles were also detected by the system and corrected by operators with only a minor interruption of the measurement. The plant is now able to rely on the measurement, adjust the PAC dosing in near real-time, and see total phosphorus trends which are in close agreement with laboratory grab-sample analysis. None of these benefits were achieved with the previous analyzers they evaluated. The Township of Wayne is now confident that the analyzer will provide useful predictive alarms to warn of low reagent conditions and when faults are present they can be resolved quickly, resulting in minimal loss of measurement time.

## 四要素核对

- 具体厂/机：美国新泽西州 Wayne Township，Mountain View WWTP（13.5 MGD）；Endress+Hauser Liquiline System CA80TP，2017-08 安装。
- 故障现象：投运前四个月出现 sample tube plugging，被分析仪系统检测到；另有 empty reagent bottles 被系统检测。
- 检查原因：原文将取样管堵塞归因于 process conditions；空试剂瓶属试剂液位低/耗尽。原文未进一步写明具体颗粒物、管段位置或诊断代码。
- 处置结果：取样管堵塞由维护人员 resolved almost immediately，原文称归功于 straightforward alarm messaging；空试剂瓶由操作员纠正，仅造成 minor interruption of measurement。

## 挂载边界

- 同型号、具名污水厂，但来源为厂商与用户合著白皮书（`manufacturer_article`），非独立第三方；只作同型号旁证，不标为独立第三方结论。
- 取样管堵塞可旁证 `total-phosphorus-analyzer-eh-ca80tp-no-sample` c1 的“吸液管道堵塞”及“检查吸液管道/粗过滤、检查进样”的处置方向；不能确认现场显示就是“无样品（930）”或报警级别 F/M。
- 空试剂瓶事件虽与 `liquid-supply-low` 的“液体液位低、排空或更换液体”机理相近，但原文未区分警告 726 与报警 727，未挂载到 c1/c2 任一具体代码。
- 不套用原文项目规模、测量周期、PAC 投加量、除磷限值等数值；不外推到 CA80TN 或其他分析仪。
