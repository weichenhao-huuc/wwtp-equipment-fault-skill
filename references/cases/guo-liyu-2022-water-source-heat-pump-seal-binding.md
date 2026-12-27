# 案例：水源热泵机组长期停机后机械密封动静环粘连，启动转矩超过电机启动转矩而无法启动，解体清洁后恢复（跨行业弱旁证）

- 作者：Liyu Guo, Wenju Shan（珠海科技学院机械工程）
- 标题：Water Source Heat Pump’s Stuck Problems and Solutions
- 期刊/会议：Journal of Physics: Conference Series, 2022, 2174: 012084（9th International Conference on Advanced Manufacturing Technology and Materials Science, AMTMS 2021）
- DOI：10.1088/1742-6596/2174/1/012084
- 原文：https://iopscience.iop.org/article/10.1088/1742-6596/2174/1/012084
- 摘录日期：2026-12-27
- 来源性质：IOP 开放获取会议论文
- 备注：对象为水源热泵机组中的水泵（拆检涉及泵头、叶轮、轴套；未写泵型为潜水排污泵，也未写泵品牌、型号）。4 台机组上一个冬季运行正常，停机三季后下一个冬季全部不能启动；拆检确认机械密封动环、静环粘连，密封面附着胶、杂质、油污和黑垢，旋转扭矩超过电机启动转矩，电机无法正常启动；解体清洁/处理动静环后恢复。只作“机械密封动静环粘连/卡死→启动扭矩超过电机启动转矩→电机不能启动”的跨行业 L2 弱旁证，不是 EBARA DL W/C。

## 原文摘录

“Identify the main reasons of the stuck pump is pump mechanical seal dynamic ring and static ring binding problems. (Poor water quality, water calcium carbonate, magnesium carbonate grind through the dynamic and static ring, after a long time stop, static ring long force extrusion contact, static ring binding surface molecular diffusion migration adhesion), due to the two rings’ binding, rotating torque beyond the motor starting torque, make the motor can’t start normally.”

“There are four units running for a whole winter last year without any problems, the machine halted for three seasons, then this winter, all the units can’t start.”

“Disassemble the pump head, impeller and shaft sleeve of the water pump one by one resulting lock the mechanical seal dynamic ring and static ring adhesion, confirm the static ring and dynamic ring binding surface attached with glue, impurities foreignbody, oilpollution and blackscale.”

## 使用边界（非原文）

- **对应 `pump-ebara-dlwc-no-start` `12-r15`（c15，机械密封卡死）**：原文直接给出机械密封动环、静环粘连，旋转扭矩超过电机启动转矩，电机不能正常启动；拆检清洁后恢复。机制与 `12-r15` 相符，可作为跨行业弱旁证。
- **对象与工况差异**：对象是水源热泵机组内的水泵，不是潜水排污泵；故障发生在长期停机三季之后，伴随水质结垢、动静环密封面附胶/杂质/油污/黑垢，属于“粘连/卡死”的一种成因，不等于 EBARA DL W/C 在现场污水介质中的所有机械密封卡死形态；只作机理弱旁证，不据此推断 EBARA 的结垢周期或清洗方式。
- **不扩展其他原因**：原文未写反转、缺相、电压降、浮球、接触器、熔断器、干转、液体温度等，不挂其他 `12-rN`。
- **不套用数值、不计型号级覆盖**：4 台机组、停机三季、水质参数等均为该热泵项目当次记录，不是 EBARA DL W/C 的允许停机时间、结垢阈值或维修周期；原文未提供泵型号或起动电流数值。