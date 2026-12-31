# C3 边界：Kappa CorrPack AS 纸板厂冷凝水回送泵改用 Grundfos CR Air-Cooled Top（旧泵他牌轴封冷却不足，CR 为替换新泵；不挂载、不计覆盖）

- 作者：Grundfos 官网案例（未署名）
- 标题：Grundfos CR pumps: For trouble-free operation
- 来源：Grundfos 官网客户案例（Canada 站点，英文正文）
- 页面日期：2022-05-23（搜索结果标注；页面正文未署日期）
- 原文 URL：https://www.grundfos.com/ca/fr/about-us/cases/grundfos-cr-pumps-for-trouble-free-operation
- 摘录日期：2026-12-31
- 来源性质：泵制造商官方客户案例（`manufacturer_article`；非期刊、非业主独立报告；具名业主 Kappa CorrPack AS）
- 边界结论：**不挂载、不计覆盖，仅作 C3 边界记录。**

## 原文摘录

“This gave rise to considerable trouble for Kappa CorrPack AS, a major cardboard manufacturer, with several serious system crashes caused by an unreliable pump solution supplied by another manufacturer. This required frequent use of a leaky back-up pump, which was obviously not satisfactory.”

“The old pump, made by another manufacturer, used external cooling water to protect the shaft seal against the high temperatures.”

“This protection was not, however, adequate. Following repeated breakdown episodes, the engineer responsible for day-to-day operation decided to replace the inefficient pump with a Grundfos CR Air-Cooled Top pump, featuring the air-cooled shaft seal that is unique to Grundfos.”

“The advantages outlined above - a pump which successfully combines high temperatures and high pressures - resulted in a pump solution which has now provided the client with a whole year of trouble-free operation.”

## 对象与事件判断

- 对象：丹麦 Kappa CorrPack AS 纸板厂的蒸汽冷凝水回送泵，冷凝水约 160°C、8–13 bar，回送至约 14 bar 锅炉。
- 故障对象：原泵为**另一制造商**的老旧泵，采用外接冷却水保护轴封，冷却不足导致反复故障/泄漏，备用泵也带泄漏；原文未写旧泵品牌、型号、故障次数、泄漏量或轴封失效模式。
- 处置：将旧泵更换为带空冷轴封的 Grundfos CR Air-Cooled Top 新泵，可处理最高 180°C 液体而无需外接冷却水；并称特殊启动工况下低汽蚀余量预腔/叶轮设计可避免汽蚀损伤。
- 结果：称新泵已无故障运行一年。

## 为什么不能挂载

- **CR 不是故障对象**：轴封冷却不足、反复故障和备用泵泄漏均发生在“另一制造商”的旧泵上；Grundfos CR 是替换后的新泵。把本案挂到 `vertical-multistage-pump-grundfos-cr-seal-leak` 会把“旧他牌泵轴封故障”写成“Grundfos CR 轴封故障”，与原文相反。
- **型号/工况不匹配**：对象为 CR Air-Cooled Top 高温版本、冷凝水约 160°C/8–13 bar，本线手册摘录与适用介质边界为不含固体/纤维的稀薄清洁液体（供水、增压、冷却、加热、水处理等），且本线未对高温冷凝水/锅炉给水工况作适用性确认；不得把该配置当作 CR 1s–255 通用工况。
- **无故障四要素**：原文没有 CR 泵的故障现象、检查原因或 CR 维修处置，只有旧泵故障→换新泵→一年无故障；属选型/替换案例，不是故障维修案例。
- **不可套用**：160°C、8–13 bar、14 bar、180°C、一年无故障等数字与空冷轴封、预腔/叶轮等配置均为该案例背景，不得写进故障条目当作阈值、维护周期或部件结论。

## 四要素核对

| 对象 | 故障现象 | 检查原因 | 处置结果 |
| --- | --- | --- | --- |
| 旧泵为他牌、型号未写；新泵为 Grundfos CR Air-Cooled Top | 旧泵反复崩溃、泄漏，备用泵带泄漏（非 CR） | 旧泵外接冷却水保护轴封不足 | 更换为 CR Air-Cooled Top，称运行一年无故障（非 CR 故障维修） |
