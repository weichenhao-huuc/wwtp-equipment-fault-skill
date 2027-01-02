# C3 边界，不挂载、不计覆盖：ODU 学位论文中 Hach LDO sc Model 2 低溶解氧测试表现差、传感器帽更换与探头进水（非六类报警，无对应 cause）

- 作者：Hailey Bradshaw
- 标题：Validating Low Dissolved Oxygen Measurements to Improve Process Performance and Control
- 来源：美国 Old Dominion University 机构知识库（ODU Digital Commons）硕士学位论文，环境工程专业
- 学位与日期：Master of Science, Environmental Engineering, August 2026
- 原文 URL：https://digitalcommons.odu.edu/cgi/viewcontent.cgi?article=1228&context=cee_etds
- 摘录日期：2027-01-02
- 来源性质：美国高校官方学位论文库公开硕士学位论文（学位论文；按 `official_pdf` 类）
- 对象：Hach LDO sc Model 2 全尺寸过程探头（full-scale process probe），连接 pilot 的 HACH 控制器作为便携式读数仪；论文另提到 HRSD VIP WWTP 的一支同型号探头
- 边界结论：**不挂载、不计覆盖，仅作 C3 边界记录。**

## 原文摘录

> “The tests shown in Figures 22 & 24 below involved the use of the Pyroscience TROXROB10 optical probe and a HACH LDO sc Model 2 full-scale process probe that was connected to the pilot's HACH controller which acted as a portable meter for these tests. However, the main difference between the tests is that the one represented in Figure 22 was completed prior to the cap being replaced on the HACH probe, and Figure 24 is the test post cap replacement. ... Additionally, the temperature measuring from the HACH probe was consistently 3-5 °C lower than the Pyroscience TROXROB10 probe. Furthermore, during the cap replacement, it was noticed that water had gotten into the probe body. Due to both above factors, this probe was disposed of after both tests were completed.”

> “The HACH LDO sc Model 2 sensors exhibited poor performance during low-DO testing, with average relative errors consistently exceeding 100%. Although sensor maintenance, including cap replacement, improved performance, substantial measurement uncertainty remained.”

> “This additional HACH probe was used to evaluate the performance of a HACH probe with a temperature sensor that had not gone bad, which could then be compared to the test shown in Figure 24.”

## 中文翻译（由本岗据英文原文翻译，仅供理解，不替代原文）

“图 22 与图 24 的试验使用 Pyroscience TROXROB10 光学探头和一支 HACH LDO sc Model 2 全尺寸过程探头，后者接到 pilot 的 HACH 控制器上作为便携式读数仪。区别在于图 22 在 HACH 探头更换传感器帽之前完成，图 24 在更换传感器帽之后完成……HACH 探头的温度读数始终比 Pyroscience TROXROB10 低 3–5 °C。此外，在更换传感器帽时发现探头本体内已进水；由于上述两项因素，该探头在两次试验后作废弃处置。”

“HACH LDO sc Model 2 传感器在低溶解氧测试中表现较差，平均相对误差始终超过 100%。虽然包括更换传感器帽在内的维护改善了性能，但仍存在较大测量不确定度。”

“补充的这支 HACH 探头用于评估一支温度传感器尚未损坏的 HACH 探头的性能，以便与图 24 的试验对比。”

## 对象与事件判断

- 对象：Hach LDO sc Model 2 全尺寸过程探头；论文另提及同一型号的备用探头，产地/所属设施提及 HRSD VIP WWTP。属同型号探头，但并非以“污水处理厂故障维修记录”形式呈现，而是低溶解氧测量验证试验。
- 现象：低溶解氧条件下平均相对误差超过 100%，探头温度读数比参考探头低 3–5 °C；更换传感器帽前/后均进行阶梯气体混合验证。
- 检查原因：论文在换帽时发现探头本体进水（water had gotten into the probe body），并称温度传感器已坏（temperature sensor had gone bad）；但没有给出传感器帽损伤、帽内光路受阻、LED 不闪、帽代码损坏、EEPROM 存储损坏或过程温度 >50 °C/<0 °C 的任何检查证据或报警原文。
- 处置结果：更换传感器帽后性能有改善但测量不确定度仍很大；因探头进水和温度读数偏差将探头废弃，没有完成现场故障排除或恢复到合格测量的结果。

## 为什么不能挂载

- **无六类故障报警之一**：论文全文未出现 RED/BLUE AMPL LOW、RED/BLUE AMPL HIGH、CAP CODE FAULT、EE SETUP ERR/EE RSRVD ERR、TEMP > 50 C、TEMP < 0 C 的控制器报警或对应诊断读数；无法挂到任一 fault_id。
- **温度偏差不对应 TEMP >50 C / TEMP <0 C**：原文是探头温度读数比参考探头低 3–5 °C，可能指向温度传感器故障（论文称 temperature sensor had gone bad）；但本线两条温度 fault 的现有 cause 只定义“过程溶液温度 >50 °C”或“过程溶液温度 <0 °C”，不是温度传感器漂移/偏低，也不存在过程温度超过 50 °C 或低于 0 °C 的事实。不得把 3–5 °C 偏差或“温度传感器坏”硬改写成温度超限 cause。
- **换帽不对应低幅值 c1/c2/c3**：原文没有“传感器帽未安装/安装不正确”“帽内光路受阻”“LED 不闪/传感器未正确运行”的确认；更换帽是例行维护/试验对比，不能改写为低幅值报警的确诊处置。更换后性能仍差且探头废弃，也不是有效修复结果。
- **进水原因不在现有 cause 表**：探头本体进水不是现有 8 条 cause 中的任何一条；C 岗不得新增原因，也不得把“进水”并入防爆/安装或帽故障。
- **不套数值**：不得把论文的低溶解氧误差 >100%、3–5 °C 温度偏差或探头废弃结论写成 LDO sc Model 2 的阈值、寿命或普遍故障率；该文只是低 DO 验证研究，不是故障案例。

## 四要素核对

| 对象 | 故障现象 | 检查原因 | 处置结果 |
| --- | --- | --- | --- |
| 同型号 Hach LDO sc Model 2 全尺寸过程探头（ODU/pilot；另提及 HRSD VIP WWTP 同型号备用探头） | 低溶解氧测试平均相对误差 >100%；温度读数比参考低 3–5 °C（非 TEMP >50 C / <0 C 报警） | 换帽时发现探头本体进水、温度传感器已坏；无六类报警对应确诊 | 更换传感器帽后性能有改善但仍不确定度高，随后探头废弃；无修复验收结果 |
