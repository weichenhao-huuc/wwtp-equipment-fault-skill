# 案例：Eastman Chemical Company 田纳西运营区工业污水处理厂——高带速、高张力导致辊轴轴承过早损坏/卡死（跨行业弱旁证，非龙粤型号级）

- 作者：C. Michael Bullard, PE（Hazen and Sawyer, PC）；John B. Barber, PhD（Eastman Chemical Company, Waste Disposal Services）
- 标题：Improving Belt Filter Press Performance Using Reliability Centered Maintenance
- 会议：WEFTEC 2000（Water Environment Federation）
- 年份：2000
- 原文 / 全文页：https://dacemirror.sci-hub.st/journal-article/30b53a021ff439d634d2e5ef91eb9257/bullard2000.pdf
- 摘录日期：2026-12-27
- 来源性质：WEFTEC 2000 会议论文；RCM 项目总结，作者之一来自 Eastman Chemical Company，属企业参与的项目报告，非独立第三方。
- 备注：对象为 **Eastman Chemical Company 位于田纳西州 Kingsport 的 Tennessee Operations 工业污水处理厂**（有机化学、塑料、合成纤维 OCPSF 综合装置，常规活性污泥处理，约 4,740 m³/h、30 MGD）。污泥脱水单元运行 **7 台 1.5 m 带宽 + 2 台 2.0 m 带宽带式压滤机**（1.5 m 为双带、1978–1979 年安装；2.0 m 为三带、带独立重力带浓缩段、1990–1991 年安装）；原文**未写设备品牌和型号**。该厂不是广州市龙粤环保机械设备有限公司，也不是市政污水厂污泥项目；本案例只作带式压滤机轴承损坏的**跨行业弱旁证**，不计入龙粤型号级覆盖。
- 与本轮 7 条零原因的关系：**仅建议挂 `10-r5`**。原文把“提高带速＋提高带张力”的补偿运行方式判定为轴承过早失效的主要原因之一，并指出轴承失效-卡死（bearing failures – seizures）是多数辊、驱动电机和滤带撕裂的根因；通过限制每台压滤机固体负荷、改变运行范式后，轴承失效从 95 次/年降到 32 次/年（-64%），总失效从 247 次/年降到 127 次/年（-49%），运行维护成本下降超过 50%。与龙粤 10-r5“轴承损坏”可作机制层面的跨行业弱旁证。
- 不挂的其他原因：原文的 E&I 失效 29→31 次/年（+60%）只是统计分类，未报告“电控柜不能通电、电机不能启动、过载/急停保护动作”的具体事件，不挂 10-r1；原文提到“紧急停机开关可能在失效状态（hidden failure）”但没有保护启动导致主机自动停机的运行事件，不挂 10-r3；原文总结的是轴承/辊/电机/滤带失效，不含气压表不能调节、泥饼含水率偏高、滤液悬浮物过多的独立故障记录，不挂 10-r2、10-r6、10-r8、10-r10。

## 原文摘录

> Eastman Chemical Company operates a large organic chemical, plastics, and synthetic fibers (OCPSF) manufacturing complex at its Tennessee Operations site located in Kingsport, Tennessee. ... The wastewater treatment facility operates seven 1.5-meter and two 2.0-meter width belt filter presses in its sludge dewatering unit operations.

> The combined effect of the high belt speed and high belt tension compensating actions was determined to be a root cause of several functional failures and failure modes. The higher belt speeds increased the rotational speed on all the belt bearings. The higher rotational speed, combined with the increased belt tension, was determined to be a primary cause of premature bearing failure.

> Bearing failures – seizures – were also determined to be the root cause of most roll, drive motor and torn belt failures.

> Figure 4. Belt Filter Press Failure Rates
>
> Table 1. Failure Type Summary
>
> Type Pre-RCM Post-RCM % CHG
>
> Total #/yr Total #/yr
>
> Bearings 95 32 23 12 -64%
>
> Total 742 247 253 127 -49%

> The average number of belt filter press failures was also reduced from 247 per year to 127 per year. Overall maintenance costs were reduced in excess of 50% from $8.65$12.00 per hour runtime to approximately $4.20 per hour runtime as a result of improving belt filter press reliability.

> The single most significant action taken during the RCM implementation phase was to change the belt filter press operating paradigm. It was clear from the Study Team’s work that limitations were needed to control the belt filter press solids loading to a reasonable level and eliminate the ‘compensating actions’ which were contributing to the bearing, roll, belt and drive motor failures.

## 使用边界（非原文）

- **跨行业、跨品牌、无型号**：对象是化工企业（OCPSF）工业污水处理厂的 9 台带式压滤机，原文未写厂家/型号；不是龙粤 DYJ 系列，也不是市政污泥项目。不得写成“龙粤轴承损坏案例”，不覆盖龙粤型号级。
- **原因是运行范式/载荷问题，不是单台压滤机的维修记录**：原文给出的是 3 年运行期统计与 RCM 改进结果，没有单台压滤机“发现轴承异响/卡滞→更换轴承→恢复转动”的现场检修流水；只能证明“高带速＋高张力→轴承过早失效/卡死”的机制及统计相关性。
- **结果数值不套用**：轴承失效 95→32 次/年（-64%）、总失效 247→127 次/年（-49%）、7 台 1.5 m＋2 台 2.0 m、约 4,740 m³/h（30 MGD）、每日最多 55 t 干泥、维护成本降幅 >50%、每小时维护成本 $8.65–$12.00→约 $4.20 等均为 Eastman 该工业厂数据，不是龙粤设备阈值或寿命承诺，不得写入龙粤条目。
- **不挂 10-r1**：E&I 失效列为 29→31 次/年（+60%），仅是按“Electrical & Instrumentation”分类的失效计数，原文没有电控柜不能通电、主电机不能启动、过载或急停保护锁定的具体事件；不能把 E&I 分类增长当作 10-r1 的案例。
- **不挂 10-r5 以外的其他原因**：原文没有龙粤 10-r2 的气压表/调压阀故障、10-r3 的跑偏限位保护停机、10-r6 的泥饼含水率故障、10-r8 的滤液/清洗水悬浮物故障或 10-r10 的絮凝效果差现场处置；其统计表里的“Belts 134→45”“Rolls 83→28”“Drive Motors 111→44”等不能拆出来当作龙粤对应条目的原因证据，也不把“轴承卡死导致滤带撕裂”扩写成龙粤 10-r4 的调偏装置失灵。