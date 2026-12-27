# 案例：苏格兰 Rutherglen 单泵污水泵站 KSB Ama-Porter 601 NE 控制柜接触器故障，临时修复后恢复运行（跨品牌弱旁证）

- 作者：未署名（Caledonia Environmental 维修服务商案例）
- 标题：KSB Sewage Pump Station Repair – Rutherglen, Glasgow
- 来源性质：维修服务商官方项目案例（Caledonia Environmental）
- 发布时间：2026-07-24
- 原文：https://caledonia-environmental.co.uk/ksb-pump-station-repair-glasgow/
- 摘录日期：2026-12-27
- 备注：对象为英国苏格兰 Rutherglen, Glasgow 一处单泵污水泵站，配 KSB Ama-Porter 601 NE 潜污泵与 KSB EDW 控制柜（非 EBARA DKEU/DKEXU）。因电气故障影响系统可靠性上门；检查发现控制柜内接触器损坏、内部接线盒进水、启停浮球开关不可靠、高高液位报警被断开，同时泵腔有污泥沉积但泵机械部分、导轨、叶轮、止回阀正常。临时修复接触器使泵站恢复运行，随后更换启停浮球、修复接线盒并建议整柜更换；最终自动运行测试正常、系统正常抽水。只作“控制柜内部元件（接触器）故障→泵站不能可靠运行/需要临时修复恢复”的跨品牌 L2 弱旁证；原文未逐字写“pump would not start”，且该泵为单泵污水泵站而非污水厂进水泵。

## 原文摘录

“We recently attended a single sewage pump station in Rutherglen, Glasgow following an electrical fault affecting the reliability of the system.”

“The station is fitted with a KSB Ama-Porter 601 NE sewage pump and a KSB EDW control panel.”

“Several separate faults were identified, including a flooded internal junction box, unreliable float switches, a disconnected high-level alarm and a faulty contactor inside the ageing control panel.”

“Further fault finding identified a defective contactor inside the existing control panel. A temporary repair was completed to restore operation. This allowed the pump station to be returned to service, but it was not considered a permanent repair.”

“After completing the repairs, the pump station was fully tested and left operating correctly.”

## 使用边界（非原文）

- **对应 `pump-ebara-dkeu-dkexu-no-start` c2（控制柜内部故障）**：原文直接给出控制柜内部接触器故障，并经临时修复恢复泵站运行；可作“控制柜内接触器/电气元件故障→泵站不能可靠运行→修复后恢复”的跨品牌弱旁证。原文未写“无法启动/合不上闸”或接触器不吸的逐项测试，且同时存在浮球、接线盒、报警回路多项问题，不能把全部故障归为接触器一项。
- **不挂其他 cause**：原文明确“The pump itself was found to be in good mechanical condition”，叶轮无堵塞、止回阀正常；不挂不启动的 c1/c3/c4/c5，也不挂噪声/过流/低流量等 cause。
- **不套用数值、不计型号级覆盖**：230 V、24 V、5.3 A、KSB 型号、2026 年等均属该站当次记录，不是 DKEU/DKEXU 的阈值或选型依据。