# 印度 Tata Steel Jamshedpur ST1800 管带机钢丝绳断股（缓冲层断开）

- 案例 id：`tata-steel-jamshedpur-pipe-conveyor-breaker`
- 来源：Kaushal Kumar Singh（Tata Steel India）《Case Study: Pellet Pipe Conveyor Belt (ST1800) Frequent Cord Breakage》ASQ 案例研究幻灯片/PDF（25 页）
- 页面时间：未标注（ASQRD 网站 PDF 路径为 2023-02；文中称 2018-11 换带后运行 24 个月）
- 原文 URL：https://asqrrd.org/wp-content/uploads/2023/02/ASQ-Case-Study-of-failure-of-pipe-conveyor-belt.pdf
- 来源性质：企业/行业协会公开案例研究幻灯片（ASQ/ASQRD 网站托管）
- 来源级别：L2 公开案例，**跨行业、跨品牌、跨带型，弱旁证；不计型号级覆盖**
- 抓取日期：2026-12-29
- 适用设备边界：印度 Tata Steel Jamshedpur 球团厂 ST1800 钢丝绳芯管状带式输送机（Pipe Conveyor），不是 Martin Sprocket & Gear CEMA 槽型带式输送机；只作“缓冲层 breaker 中断→覆盖胶开裂→水汽进入→钢丝绳腐蚀断股”的机理旁证，不套带型、带强、尺寸或寿命数值。

## 1. 设备与场景
- Tata Steel Jamshedpur 球团厂（pellet）管状带式输送机，胶带为 ST1800 钢丝绳芯带，带宽约 1500 mm、线路长约 1.25 km；原带存在接头/过渡段问题，2018-11 更换新带。
- 现场同步排查托辊、接头、保护、安装质量及带体取样。

## 2. 故障现象
- 管带机胶带频繁钢丝绳断股（cord breakage），覆盖胶开裂，接头/过渡区出现问题；断带导致停机更换。

## 3. 检查/原因
- 检查发现所有断股位置均伴随覆盖胶开裂，且在开裂处的上覆盖胶下方织物缓冲层（fabric breaker）中断/不连续；断点处顶部橡胶最弱，循环应力下起裂。
- 球团细料水分经覆盖胶裂缝进入并接触钢丝绳，造成钢丝绳腐蚀并最终断股。
- 另一原因为过渡距离偏短（13.8 m，短于标准 23.1 m）与高模量带；改进包括连续织物缓冲层、过渡段延长、过渡段搭接、换更低模量 ST1400（原文建议）等。

## 4. 处置与结果
- 新带质量计划（QAP）要求单卷内连续织物缓冲层（continuous fabric breaker）；延长过渡段至 23.1 m、调整接头过渡、换带并增加托辊组、更新 QAP。
- 2018-11 新带安装后连续运行 24 个月无断股/异常（原文表述），项目验收通过。

## 5. 与手册的对应与不套用
- 可旁证机理：上覆盖胶下织物缓冲层（breaker）中断/不足，在覆盖胶下方形成薄弱区，覆盖胶开裂后水汽侵入钢绳造成芯体损伤，对应 `fabric-decay` 的“缓冲层（breaker strip）缺失或不足”（`72-r19-c5`）。只作 B 级低置信机理旁证。
- 不套用：原文是钢丝绳芯管带机，不是织物芯 CEMA 带，也未写织物层霉变/软化；只挂 breaker 缺失/不连续这一机理。不套 ST1800/ST1400、13.8 m/23.1 m、1500 mm、24 个月等数值，不计型号级覆盖。

## 6. 原文关键句
- “In all the cases of cord breakage, the top cover found cracked and the fabric breaker under the top cover was found discontinued at the crack location.”
- “The top rubber becomes weakest at the location where fabric breaker was discontinued and under high cyclic stress, crack was generated at this location.”
- “The moisture in the pellet fines penetrated through belt top cover crack and came in contact with the steel cord resulting corrosion and finally led to the breakage of steel cord.”
- “Discontinuity in the fabric breaker created weaker zones in the belt.”
- “Updated belt QAP to incorporate continuous fabric breaker in single roll.”
- “Recommended belt was installed in conveyor Nov’2018 & successfully completed 24 months.”
