# 案例：美国 Dresden 核电站阀门电机 440V 铭牌接 480VAC 运行、过载加热器偏小致热过载跳闸（跨行业弱旁证）

- 作者：B. B. Stephenson（Dresden Nuclear Power Station 站长）
- 标题：Supplemental Report to Abnormal Occurrence Report Number 50-249/75-42: LPCI Valve 3-1501-5D Motor Trip
- 来源：美国核管理委员会（U.S. Nuclear Regulatory Commission）公开文件 ML17252A195，报告编号 50-249/1975-42A，报告日期 1976-06-28（信函日期 1976-06-29）
- 原文：https://www.nrc.gov/docs/ML1725/ML17252A195.pdf
- 摘录日期：2026-12-29
- 来源性质：美国政府核监管机构公开异常事件补充报告（Dresden Nuclear Power Station 2/3 号机组）；对象为 LPCI 电动阀门电机（原文 440V、2.95A、1 hp Reliance Electric 电机，非转鼓格栅）
- 备注：跨行业弱旁证：阀门测试时打不开、热过载跳闸；最初怀疑阀门电机缺陷，后查明三台同型 440V 电机在电站实际 480VAC 下运行（高于铭牌约 9.1%），实际电流显著偏高，而过载加热器按 440V 铭牌电流选配、容量偏小；纠正措施是按 480VAC 下电流更换更大容量过载加热器，并把 2/3 号机组每台 19 个安全相关电动阀的过载加热器一并更换。只作“供电电压高于电机铭牌/技术参数→电流增大、热过载跳闸”的跨行业弱旁证；原文未降低电压而是加大热过载加热器，未写电机烧毁或绕组短路，不挂 r6/r7；不套用 440/480V 或任何 5% 数值给如克，不计型号级覆盖。

## 原文摘录

“In report no. 50-249/1975-42, the station reported that motor-operated valve 3-1501-5D had failed to open during testing due to a thermal overload trip. At that time, the cause of failure was attributed to a defective valve motor because the motor was found to be drawing an imbalanced current one to two amperes greater than the rated value or the value listed on the motor nameplate. ... All three motors were 440V, 2.95 amp, 15 ft-lb, 1 hp motors manufactured by the Reliance Electric Company.”

“Based on Reliance's evaluation of the two valve motors mentioned above (see report no. 50-249/1975-33A), the station has determined that the valve trips were caused by undersized overload heaters rather than by defective valve motors. The overload heaters for these motors were sized according to the nameplate current value, which assumed a 440 VAC application; however, since the station operates these motors at 480 VAC, a significantly higher current should be expected, necessitating a corresponding increase in the capacity of the overload heaters.”

“It should be noted that, despite the higher currents the valve motors were drawing, the overload heaters were not tripping instantaneously, but only after the valves had been operated more than once in succession.”

“Since there is no longer any evidence that the 3-1501-5D valve motor is defective, the motor will not be replaced. Instead, the present overload heater, G.E. model CR 123 L3 43A, will be replaced with a larger capacity unit. The new overload heater (G.E. model CR 123L4 20A), was sized according to the motor's current rating at 480 VAC.”

“Additionally, every safety-related motor-operated valve on Units 2 and 3 that has a motor rated at 440 VAC has been checked for the adequacy of the overload heater. Altogether, the overload heaters on 19 valves for each unit will be replaced.”

## 使用边界（非原文）

- 对象是美国核电站 LPCI 阀门电机，不是污水厂格栅，也不是如克 RZGS 转鼓格栅；原文未写电机绝缘等级/技术参数范围的具体 ±5% 规定，不计型号级覆盖。
- 对应机理：电机铭牌 440VAC、实际供电 480VAC（高约 9.1%）→实际电流显著高于按 440V 铭牌电流选配的过载加热器容量→热过载动作、阀门试验打不开→按 480VAC 电流更换更大容量过载加热器；可作为 `motor-overload` c1 `5-1-r8`“主电压超出技术参数5%”的跨行业弱旁证（仅支持“电压高于铭牌/超出允许范围→电流增大、热过载跳闸”，不把 440/480V 当作如克阈值）。
- 不扩展其他行：原文未写电气线路短路、电机绕组短路、电机过载烧毁或机械卡阻，不挂 `5-1-r5`/`5-1-r6`/`5-1-r7`；原文整改是加大热过载加热器而非降低电压，不能当作“保证电压位于电机技术参数范围”的操作记录。
- 不套用 440V、480V、2.95A、1 hp、19 台/机组等数值作为 RZGS 的电压阈值、保护整定或检修依据。
