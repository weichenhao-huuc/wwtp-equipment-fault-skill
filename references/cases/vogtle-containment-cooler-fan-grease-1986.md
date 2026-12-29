# 案例：美国 Vogtle 核电站安全壳冷却风机电机轴承——未按要求使用指定润滑脂、混用其他润滑脂，更换轴承并纠正润滑脂

- 案例 id：`vogtle-containment-cooler-fan-grease-1986`
- 作者：Georgia Power Company（USNRC Region II 1986-12-03 函件，P. D. Rice 署名；附件为 Georgia Power Company 评估）
- 标题：Evaluation of a Potentially Reportable Condition Containment Cooler Bearing Cavity Lubricant（Vogtle Electric Generating Plant, Units 1 and 2）
- 来源：U.S. Nuclear Regulatory Commission 公开文档 ML20215C544，1986-12-03
- 年份：1986
- 原文 URL：https://www.nrc.gov/docs/ML2021/ML20215C544.pdf
- 抓取日期：2026-12-29
- 来源性质：核监管机构公开函件/持证者评估报告（官方文件；具体电厂、设备、润滑脂检查与纠正措施）
- 来源级别：L2 公开案例，**跨设备、跨行业（核电站安全壳冷却风机电机）弱旁证；不计 Marley NC 型号级覆盖**
- 对象边界：美国 Vogtle Electric Generating Plant Units 1 & 2 安全壳冷却系统（8 台安全相关冷却机组，每台电机直接驱动风机，轴由电机轴承支撑）；不是冷却塔，原文未写电机品牌/型号、轴承型号或润滑脂具体牌号（仅写手册推荐 Chevron SRI #2）。

## 1. 设备与场景
- Vogtle 1、2 号机组安全壳冷却系统共 8 台安全相关冷却机组，每台内置电机直驱风机，轴由电机轴承支撑，轴承腔设润滑脂加注管线。
- 施工/储存维护期间，O&M 手册要求的轴承润滑脂（Chevron SRI #2）未被使用；Nuclear Operations 对 8 台冷却器轴承润滑脂取样。

## 2. 故障现象/检查发现
- 取样显示 8 台中有 5 台风机的轴承除 Chevron SRI #2 外还含有其他润滑脂（contained other greases in addition to Chevron SRI #2）。
- 拆开一台冷却器外侧轴承端盖，发现 1 号机组一台风机（Tag No. 1-1501-A7-005）电机内部机壳有锈迹；后续判断锈蚀是该电机储存原因，与混用润滑脂无关。
- 进一步取样发现管道贯穿区过滤风机冷却器及其他安全相关 HVAC 风机电机也存在未使用 recommended lubricant 的情况。

## 3. 检查/原因
- 根因为施工储存/维护手册与 O&M 手册对润滑要求不一致，未协调解决，导致使用未批准润滑脂（unapproved lubricant）。
- 工程评估：使用未批准润滑脂及混用润滑脂（mixing of lubricants）可能导致润滑脂劣化（deterioration of the lubricants），从而加速轴承磨损和/或轴承腐蚀；轴承劣化可进一步导致轴承过热，最终造成电机失效/冷却机组失效。
- 这是潜在可报告状况；原文未记录已发生轴承过热或电机烧毁，仅为检查发现+工程后果评估。

## 4. 处置与结果
- 更换 1 号机组 5 台安全壳冷却风机的轴承，并使用 O&M 手册规定的正确润滑脂；对 Unit 1 和共用安全相关风机（安全壳外，除柴油发电机厂房应急风机已检查无未批准润滑脂）扩大检查/更换轴承；Unit 2 安全相关风机安排 1986-12-31 前检查。
- 修订储存说明书，要求参照 O&M 手册的润滑要求；原文未给整改后长期运行数据。

## 5. 与 Marley NC 手册的对应与不套用
- 可旁证 `cooling-tower-marley-nc-motor-overheating` c5 / `30-r18`（错用轴承润滑油）：原文明确“manufacturer's recommended bearing lubricant... was not used”“bearings on five fans contained other greases in addition to Chevron SRI #2”“Use of unapproved lubricants and mixing of lubricants could result in accelerated bearing wear and/or corrosion... could result in bearing overheating which could result in motor failure”；与手册“错用轴承润滑油—更换合适润滑油”机理一致（未按要求用脂/混用未批准脂→轴承劣化/过热风险）。仅作跨行业、跨设备低置信弱旁证。
- 不挂 `30-r17`（轴承过度润滑）：原文是错用/混用润滑脂，未写加脂量过多或轴承腔过压；过度润滑由 Watts Bar 案例旁证。
- 不挂 `30-r25`（润滑油变质或带有杂质）：原文只写混用未批准脂“could result”劣化，未做油质检测，未记录实际变质/杂质；不硬挂。
- 不挂 `30-r26`（轴承损坏）：原文采取预防性更换 5 台风机轴承，但未报告拆检发现轴承损坏或电机过热；不挂。
- 不套用：不得把 Chevron SRI #2、8 台/5 台、1986 年等写成 Marley NC 的润滑脂牌号、数量或检查周期。

## 6. 原文关键句
- “Review of construction maintenance records by Nuclear Operations for the containment coolers during construction turnover revealed that the manufacturer's recommended bearing lubricant identified in the operating and maintenance instruction manual (Chevron SRI #2) was not used by construction during routine storage maintenance.”
- “Nuclear Operations' sampling of the bearing lubricant for all eight containment coolers indicated that the bearings on five fans contained other greases in addition to Chevron SRI #2.”
- “Use of unapproved lubricants and mixing of lubricants could result in accelerated bearing wear and/or corrosion of the bearings due to deterioration of the lubricants. The accelerated bearing degradation could result in bearing overheating which could result in motor failure and, ultimately, cooling unit failure.”
- “Bearings for five Unit 1 containment cooler fans were replaced and the proper lubricant specified in the operating and maintenance instruction manual was used to eliminate this problem.”