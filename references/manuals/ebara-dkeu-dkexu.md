# EBARA DKEU / DKEXU 潜水排污泵安装、操作与维护手册摘录（英文原文 + 项目中文翻译）

- 文档：`Submersible Wastewater Pump with Anti-Clog Technology — Model DKEU / Model DKEXU — Operating Instructions, Installation & Maintenance Manual`
- 出版：`EBARA Pumps Americas Corporation`（1651 Cedar Line Drive, Rock Hill, South Carolina 29730 USA；www.pumpsebara.com）
- 文档号 / 版本：页眉/页脚印 `rev. A0106-02`；末页（PDF 28）印 `rev. A0106-00`，原 PDF 版本标识不一致，本摘录按正文页脚记 `rev. A0106-02`；版权页 `© 2018 EBARA Pumps Americas Corporation`；PDF 元数据 creationDate 2025-01-07、modDate 2025-09-25。
- 页数：28 页（PDF 页 = 印刷页，Page 1–28）。
- 语言：英文。
- 原文链接：https://www.pumpsebara.com/wp-content/uploads/DKEU-DKEXU_iom.pdf
- 来源性质：EBARA Pumps Americas 官网公开 PDF（厂家 IOM）；本地副本 `C:\Users\31315\AppData\Local\Temp\ebara_dkeu\DKEU-DKEXU_iom.pdf`。
- 摘录日期：2026-12-25
- 说明：仅摘录项目引用条文，非全文；中文为项目翻译，仅供检索与字段使用。`validate.py` 校验的 quote 一律用英文原文。
- 覆盖边界：只收本 IOM 的 DKEU / DKEXU。手册未提 PE 代号、ATEX 或国内 380 V/50 Hz；不要套用 EBARA DVU（vortex）、3W 或其他系列。

## 2. 型号范围（§3.1.1 Table 1 / 油量表，PDF 第 4–5 页）

- 本 IOM 的 Table 1 覆盖 **50–250 口径、1.5–45 kW（2–60 hp）** 的 DKEU / DKEXU（型号行用 `DKE(X)U` 表示 DKEU 或 DKEXU 两种；部分机型另有 `DKEB(X)U` 变体）。共 **47 个型号行**（含 DKEB(X) 行）。
- 型号行按功率（Table 1 型号后缀）汇总：

| 口径/系列 | Table 1 型号（DKEU / DKEXU 由 `DKE(X)U` 表示；B 为 DKEB(X)U） | 冷却液 L（50/50 丙二醇/水） |
| --- | --- | --- |
| 50 | 50DKE(X)U461.5-ICS* | 9.5 |
| 80 | 80DKE(X)U461.5-ICS* / 462.2-ICS* / 463.7-ICS* | 9.5 / 11.3 / 11.6 |
| 80 | 80DKE(X)U465.5 / 467.5 / 4611 | 24 / 24 / 21 |
| 100 | 100DKE(X)U462.2-ICS* / 463.7-ICS* | 11.3 / 11.1 |
| 100 | 100DKE(X)U465.5 / 467.5 / 4611 / 4615 / 4618 / 4622 / 4630 / 4637 / 4645 | 23 / 23 / 19 / 23 / 33 / 35 / 36 / 36 / 40 |
| 100 | 100DKEB(X)U465.5 / 467.5 / 4611 / 4615 / 4618 / 4622 | 24 / 24 / 21 / 24 / 33 / 35 |
| 150 | 150DKE(X)U467.5 / 4611 / 4615 / 4618 / 4622 | 22 / 19 / 23 / 31 / 33 |
| 150 | 150DKE(X)U4630 / 4637 / 4645 | 36 / 36 / 40 |
| 150 | 150DKEB(X)U4630 / 4637 / 4645 | 36 / 36 / 40 |
| 200 | 200DKE(X)U4611 / 4615 / 4618 / 4622 / 4630 / 4637 / 4645 | 19 / 22 / 30 / 32 / 36 / 36 / 40 |
| 250 | 250DKE(X)U4618 / 4622 / 4630 / 4637 / 4645 | 30 / 32 / 36 / 36 / 40 |

- 注：`-ICS*` 为 1.5–3.7 kW 机型的可选冷却系统（冷却液）配置；手册原文：`Pump models for 1.5~3.7kW, those with signal (*) in Table 1, line up as optional specification with cooling system that has coolant. Standard specifications for those models are filled with oil under horizontal position as follows.`
- 1.5–3.7 kW 标准油冷（油量，Table 1 下方小表，仅列 DKEXU 型号）：`50DKEXU461.5 1.1 L`、`80DKEXU461.5 1.1 L`、`80DKEXU462.2 1.3 L`、`80DKEXU463.7 1.4 L`、`100DKEXU462.2 1.3 L`、`100DKEXU463.7 1.3 L`（原文同时给 OZS：37/37/44/47/44/44 oz）。
- **DKEU 与 DKEXU 的差别**：本 IOM 只并列标题/型号并给出 `DKE(X)U` 写法，**没有解释 X、B 的含义或 DKEU 与 DKEXU 的结构/防爆差异**。但 EBARA 官方 `DKEU-DKEXU_QDCdata.pdf` 第 3 页把 `FM / FMc models` 列在 `DKEXU` 型号下、把 `Non FM / FMc models` 列在 `DKEU` 型号下，可据此确认 **DKEXU 为 FM/FMc 机型，DKEU 为非 FM/FMc 机型**；`B` 变体（DKEB(X)U）含义仍未解释。详见 A3 与下方“关联 EBARA 官方资料”。
- 液压/结构：封面称 `Submersible Wastewater Pump with Anti-Clog Technology`；正文未给叶轮几何名称（未写 vortex/单流道/切割）、未给材质表。§3.2 明确 `DKEU series does not have an automatic operating system based on built-in floats.`；可选用 QDC（Quick Discharge Connector）导杆自动耦合。
- 材质：**本 IOM 未列泵壳/叶轮/轴/密封材质表**；只有 QDC 附件材质（导杆 304 不锈钢、支撑杆 420 不锈钢、臂附件黄铜，§3.2 Fig.7/8）和双机械密封结构（§3.1.1/§6.3）。不得从 Flygt 或 Sulzer 推算材质。**EBARA 官方 Brochure p3 另列材质**（见下方“关联 EBARA 官方资料”），但该资料不是本 IOM 正文，B 引用时应单列来源。

## 防爆 / 适用环境

- **无 ATEX 标志/证书号/Ex 等级**。§4.1 仅有警告：`IF THE PURCHASED PUMP IS AN FM EXPLOSION-PROOF PRODUCT, CHANGE THE INTERNAL WIRING OF THE MOTOR (VOLTAGE CHANGE 208/230V 460V) AT OUR SERVICE SHOP THAT HAS FM APPROVAL. UNAUTHORIZED WORK MAY IMPAIR EXPLOSION-PROOF PERFORMANCE AND IS DANGEROUS AND MUST BE AVOIDED.`
- 手册未说明哪些型号是 FM 防爆、FM 等级/证书号，也未给 ATEX/IECEx；防爆归属需 EBARA 型号样本/铭牌确认。

## 电气 / 电压 / 频率（§4，PDF 第 11–17 页）

- 接线图为北美电压/HP 体系：
  - 2–10 hp：208/230 V、460 V、575 V；
  - 15–30 hp：208/230 V、460 V、575 V；
  - 40–60 hp：460 V（208/230 V 标 `Not available`）、575 V。
- 手册**没有明写额定频率 50 Hz 或 60 Hz**；只在 §5.1 给频率偏差 ±5%、电压偏差 ±10%、电压+频率合计绝对值和 10%。
- 本手册为 EBARA Pumps Americas 版本（HP/kW、208/230/460/575 V、FM 警告），未给中国大陆 380 V/50 Hz 的接线/性能数据；**跨地区使用须以本地铭牌/EBARA 中国样本为准，不能把本手册 208/230/460/575 V 直接套到 380 V/50 Hz**。
- 接线：三相 L1/L2/L3 + 地线 G + 保护线 P1–P4；电缆颜色：L1 红、L2 白、L3 黑、G 绿；P1 红/白条纹、P2 白/红条纹、P3 黑/橙条纹、P4 橙/黑条纹。P1–P2 为热保护（Thermal detector），P3–P4 为漏水探测（Leakage detector）。
- §4.3 Table 4（PDF 第 17 页）：
  - Thermal detector：型号 `9700K 06-215`，适用 `ZXDL 2-60hp`，`B-contact (Normally Closed)`，触点 `AC 115V/230V x 18A/12A (max)`，端子 P1-P2。
  - Leakage detector：`LS11R-1A`（适用 `ZXDL 2-30hp`）或 `OLV-5`（适用 `ZXDL 40-60hp`），均 `B-contact (Normally Closed)`，触点 `AC 300V x 0.5A (max)`，端子 P3 & P4。
- §4.3：泵底部有漏水探测器，定子线圈内有热探测器；必须接 P1–P4；按法规使用漏电断路器（Earth Leakage Breaker）；控制柜应装电机保护装置（“3E”继电器）以防过流、缺相、逆相。
- §3.1.2：绝缘电阻用 DC 500 V Megger 测，最低 `1MΩ` 视为合格；不得把 Megger 两端接在 P1–P2 或 P3–P4 之间（会损坏保护装置）。§6.2：每月检查，运行安全判据为绝缘电阻 >1 MΩ；若从某值骤降，即使仍 >1 MΩ 也要查电缆/大修。
- §4.2 接地：接地端子 G；接地电阻/线径 Table 3 示例（AC 600 V 以下，10 Ω、φ1.6 mm，来源标日本通产省电气设备技术标准）——仅示例，不是本项目现场整定值。

## 安装型式（§3，PDF 第 4–10 页）

- 本手册只列湿井安装两种：
  1. 直接安装在池底：`(1) When installing directly on the floor.`，必须直立、固定在可靠底座上；`This pump must not be installed on its side. Ensure that it is installed upright on a secure base.`
  2. QDC（Quick Discharge Connector）导杆/自动耦合：`(2) When installing using QDC (Quick Discharge Connector).`，泵体滑导套装在导杆上，沿导杆下放，自动与吐出弯管连接。
- 手册未写干式安装（干井/卧式/立式干装）或移动式泵座；不要套用 Flygt P/S/T/Z 或 Sulzer XFP 的干装/移动式分类。
- 旋转方向：从电机顶部看 **顺时针** 为正确（§3.2、§5.2）；安装前检查；反转时交换控制柜三相中的两相。
- 最低运行水位按技术文件（`technical document`）确定；低于最低水位会吸入空气/涡流，产生噪声振动；若水位可能过低，须设最低水位报警或水位联锁自动停机。无 ICS 的泵不得长时间在接近最低水位运行，否则电机的自动切断开关会动作（§3.2(1)8）。
- 电缆：吊装用吊环/链条，不得拉电缆；流量大处要固定电缆；吐出管不得淹没（防止停泵倒流）；需防气囊时设排气阀。

## 运行限值 / 检查 / 维护（§5–6，PDF 第 18–24 页）

- §5.1：液体温度 max `40°C (105°F)`；不得用于海水、腐蚀性化学品或可燃液体；最低液位见技术文件；电压 ±10%、频率 ±5%、电压+频率合计 10%（频率偏差不超 ±5%）。
- §5.3：短时关阀运行可以，长期关阀会过热并因吸入侧回流产生抖动/振动；尽量避免关阀运行。
- §5.4：若泵的 shut-off power 低于额定马力，可关阀启动，但启动后 1 分钟内必须开阀；若发生倒流不得启动电机。
- §5.5：注意异常噪声/振动；进空气/异物、工况变化、排出管路误操作或阀门故障均可引起；排出压力、电流表突变时立即查因。
- §6.1 每周至少一次：电流（超铭牌或异常低均示问题）、电压（±10%）、振动、保护装置面板指示。
- §6.2 每月至少一次：排出压力/流量（有流量计时）；绝缘电阻 >1 MΩ（骤降需查电缆/大修）。
- §6.3 每年至少吊出检查一次；含砂/腐蚀/大块杂物等严苛工况增加频次。
  - 外观：叶轮、电缆、螺栓螺母、外表面。
  - 上机械密封：立式放稳，拆 `Leak check hole`；无液体漏出为正常；少量漏液无实际问题；**一年运行后泄漏超过 1 L 则必须更换上机械密封**；大量漏液则密封或其他部件可能损坏，需大修。
  - 下机械密封：拆 `Drain hole` 排空内部液体（冷却液或油）；若排出液浑浊，说明含输送液体；含输送液体多则必须更换下机械密封。检查后按 §3.1.1 重新加注规定内部液体（Table 1 或 2）。
  - 转子：手转叶轮；转动平滑则正常；阻卡/锁定则需大修。
- §6.4 更换周期（正常工况）：机械密封—内部液体浑浊时；密封垫圈—更换/检查冷却液时；内部液体（冷却液/油）—浑浊或脏污时；O 形圈—大修时。页表还把“Frequently / Annually”作为更换指南频次，建议按原表与 EBARA 维护手册核对。
- 内部液体：冷却液为 `50% : Propylene glycol` + `50% : Water`（Fig.2）；1.5–3.7 kW 标准配置为油（Table 1 下方油量表）。

## 关联 EBARA 官方资料（不是本 IOM 引文，供交叉核对；B 引用时须单列来源）

- EBARA 官方 Brochure：`https://www.pumpsebara.com/wp-content/uploads/DKEXU-Brochure_br.pdf`（4 页）
  - p2：`20 starts per hour`；`FM/FMC Explosion Proof Available`；`Internal Cooling System (ICS)`；`SS Cooling Jacket — Standard for 7.5 hp - 60 hp; Optional for 2 hp - 5 hp`；`Backswept impeller works with a guide pin and suction cover groove for anti-clog performance`；`Double mechanical seals - operate in a glycol solution (ICS motors) or an oil bath (non-ICS motors)`；`Stainless steel shaft`；`Minimum 50,000 hours life with single and double row thrust bearings`。
  - p3 Construction and Material Specifications：`Motor Class: IE3 60Hz, Air-Filled, 3-Phase, 4-Pole, H-Insulation`；`Voltage: 208V, 230 / 460V (Dual), 575V`（40–60 hp：`460V, 575V`）；`Protection Class: IP68`；`Explosion Proof: FM, FMC Class 1 Div. 1: Grp C & D / Temp Class: T3C`；`Thermal Protection: Built in Thermal Detector`；`Leakage Detection: Float Type Switch`；`Casing / Volute: ASTM Class 35 Cast Iron`（7.5–60 hp 行 `Ductile Cast Iron`）；`Impeller: ASTM Class 35 Cast Iron`；`Motor Frame: ASTM Class 35 Cast Iron`；`Cooling Jacket: 304 Stainless Steel`；`Shaft: 403 Stainless Steel`；`Lower Seal - Liquid Side: SiC / SiC / NBR`；`Upper Seal - Motor Side: Ceramic / Carbon / NBR`；`Application: Submersible (max 65ft)`；`Installation: QDC or Stand Alone`；`Liquid Temp: 32°F - 104°F (0°C - 40°C)`。
- EBARA QDC Data：`https://www.pumpsebara.com/wp-content/uploads/DKEU-DKEXU_QDCdata.pdf`（rev. A0107--01）
  - p3 分 `FM / FMc models`（50–250 口径均为 `...DKEXU...`）与 `Non FM / FMc models`（均为 `...DKEU...`）；QDC 材质表列 QDC Body Cast Iron A48 Class 30、Support Bar 420 SS、部分 Slide Guide Bronze/铸铁等（属附件，不是泵体材质）。
  - p2 QDC 接口为金属对金属密封（无螺栓、垫片、O 形圈），导杆 304SS schedule 40。
- EBARA Technical Information：`https://www.pumpsebara.com/wp-content/uploads/DKEXU-DDKEXU_Tech.pdf`（15 页，rev. C0308-03）
  - p2–3 Impeller Data：DKE(X)U 全部为 `Semi-Open / Radial`，2–7.5 hp 单叶片（`Single`）、10–60 hp 双叶片（`Double`）；`Back P.O.` 全部 Yes。p4 列 DDKE(X)U 干井型（不属本 IOM 系列，不并入）。
  - p9–10 机械密封材料：D-25/D-30（2–5 hp）、D-50（7.5–15 hp）、D-60（20–30 hp）、D-75（40–60 hp）；静环 Ceramic/SiC、动环 Carbon/SiC、弹簧 SUS304、O 形圈 NBR、ICS 叶轮 SCS13、ICS Housing FC200。
- EBARA Parts Reference：`https://www.pumpsebara.com/wp-content/uploads/DKEU-DKEXU_Parts-Reference-1-1.pdf`（rev. A0105-01）
  - 按机型列零件材质：Pump Casing FC250（部分 40–60 hp 为 FCD400/FCD500）、Impeller FC250 或 FCD400（100DKE(X)U 40–60 hp 为 FCD500）、Motor Frame FC200、Shaft SUS403、机械密封/SUS304 等；与 Brochure 的概括性 ASTM Class 35 Cast Iron 表述略有差异，**B 若写材质应按具体型号核对 Brochure 与 Parts Reference，并向主 Agent 标明来源**。
- EBARA Service Parts：`https://www.pumpsebara.com/wp-content/uploads/DKEU-DKEXU_ServiceParts.pdf`（按型号列 O-ring Kit、Seal Kit、Motor Rebuild Kit 等；仅备件目录，不是故障案例）。
- 说明：上述官方资料不在 A 区候选 IOM 内；A 区 A1/A3 以 IOM 为主、这些仅用于补足 IOM 缺失的材质/FM/60 Hz/启动次数信息，且不能替代 IOM 引文。**中国 380 V/50 Hz 仍无 EBARA 本地资料核对，跨地区适用性仍是疑点。**

## 故障表（§7 Troubleshooting，PDF 第 25 页；原页眉误印 “6. Troubleshooting”）

> 说明：目录（PDF 第 2 页）列为 `7. Troubleshooting`，页 25 正文标题印 `6. Troubleshooting`（编号重复），本文件按目录用 `7-rN`。原表为 5 个症状组、29 条原因-处理行；以下 quote 为 Probable Causes 列原文，已与 PDF 文本/页面图核对。

| cause_key | Symptom（原文） | Cause quote（原文） | Remedy（原文） |
| --- | --- | --- | --- |
| 7-r1 | Pump fails to start | Defective cable or motor. | Lift pump and replace cable or motor. |
| 7-r2 | Pump fails to start | Malfunction inside control panel. | Inspection made by competent electrician. |
| 7-r3 | Pump fails to start | Power source trouble. | Inspection made by competent electrician. |
| 7-r4 | Pump fails to start | Pump is mechanically locked | Lift pump, inspect and/or overhaul. |
| 7-r5 | Pump fails to start | Defective protector. | Replace protector. |
| 7-r6 | Pump fails to function despite motor operation | System head too high. | Recheck requirements. |
| 7-r7 | Pump fails to function despite motor operation | Clogged discharge pipe (Pressure too high). | Clean discharge pipe. |
| 7-r8 | Pump fails to function despite motor operation | Clogged pump or strainer (Pressure too low). | Clean strainer or impeller and casing. |
| 7-r9 | Pump fails to function despite motor operation | Wrong direction rotation. | Check and change rotation. Transpose two of three phase leads at panel. |
| 7-r10 | Pump fails to function despite motor operation | Internal pump wear. | Repair and/or replace. |
| 7-r11 | Pump fails to function despite motor operation | Valve is closed. | Check valve operation. |
| 7-r12 | Insufficient capacity | Air suction. | Raise water level in pump pit. |
| 7-r13 | Insufficient capacity | System head too high. | Recheck requirements. |
| 7-r14 | Insufficient capacity | Clogged discharge pipe. (Pressure too high) | Clean discharge pipe. |
| 7-r15 | Insufficient capacity | Clogged pump or strainer. (Pressure too low) | Clean strainer, impeller and bowl. |
| 7-r16 | Insufficient capacity | Air accumulation in pipe. | Install air vent valve. |
| 7-r17 | Insufficient capacity | Internal pump wear. | Repair and/or replace. |
| 7-r18 | Insufficient capacity | Wrong direction rotation. | Check and change rotation. Transpose two of three phase leads at panel. |
| 7-r19 | Insufficient capacity | Liquid viscosity different from dsign value. | Recheck requirements. |
| 7-r20 | Insufficient capacity | Damaged impeller. | Repair and/or replace. |
| 7-r21 | Excessive current | Gravity of pumped liquid greater than that specified. | Change pump unit. |
| 7-r22 | Excessive current | Sand mixed with water. | Lift pump and overhaul. Remove sand in tank. |
| 7-r23 | Excessive current | Refer to “Pump fails to start” | —（原表该行无单独 remedy；按症状回查 Pump fails to start 组 7-r1 至 7-r5） |
| 7-r24 | Vibration and/or noise | Internal pump wear. | Repair and/or replace. |
| 7-r25 | Vibration and/or noise | Clogged pump. | Clean pump. |
| 7-r26 | Vibration and/or noise | Cavitation or vortex. | Raise suction water level. Operate at proper flow rate. |
| 7-r27 | Vibration and/or noise | Resonance in pipe line or foundation. | Repair to change characteristic vibration. |
| 7-r28 | Vibration and/or noise | Rotating component in contact with fixed component. | Internal pump check. Repair and/or replace. |
| 7-r29 | Vibration and/or noise | Damaged impeller. | Repair and/or replace. |

- 备注：原表没有“泄漏探测器动作”“热保护动作”“气锁”“叶轮卡死”“闸阀关闭/半开”“底板间隙”等 Flygt/Sulzer 常见条目；热保护/漏水探测器在本手册只作为保护装置（§4.3），故障表仅以 `Defective protector.`（7-r5）和 `Pump is mechanically locked`（7-r4）等间接出现，不能把 Flygt 的条目补进来。

## 项目中文翻译对照（仅辅助，不是官方译文）

- 7-r1 泵不启动——电缆或电机故障：吊泵，更换电缆或电机。
- 7-r2 泵不启动——控制柜内部故障：由合格电工检查。
- 7-r3 泵不启动——电源故障：由合格电工检查。
- 7-r4 泵不启动——泵机械卡死：吊泵检查/大修。
- 7-r5 泵不启动——保护器故障：更换保护器。
- 7-r6 电机转但泵不出力——系统扬程过高：复核需求。
- 7-r7 电机转但泵不出力——排出管堵塞（压力过高）：清理排出管。
- 7-r8 电机转但泵不出力——泵或滤网堵塞（压力过低）：清理滤网或叶轮与泵壳。
- 7-r9 电机转但泵不出力——转向错误：检查并改转向，在控制柜交换三相中的两相。
- 7-r10 电机转但泵不出力——泵内部磨损：修理/更换。
- 7-r11 电机转但泵不出力——阀门关闭：检查阀门动作。
- 7-r12 流量不足——吸入空气：提高泵坑水位。
- 7-r13 流量不足——系统扬程过高：复核需求。
- 7-r14 流量不足——排出管堵塞（压力过高）：清理排出管。
- 7-r15 流量不足——泵或滤网堵塞（压力过低）：清理滤网、叶轮和泵碗/蜗壳。
- 7-r16 流量不足——管内积气：装排气阀。
- 7-r17 流量不足——泵内部磨损：修理/更换。
- 7-r18 流量不足——转向错误：检查并改转向，交换两相。
- 7-r19 流量不足——液体粘度与设计值不符：复核需求。
- 7-r20 流量不足——叶轮损坏：修理/更换。
- 7-r21 电流过大——输送液体比重超过规定：更换泵。
- 7-r22 电流过大——水中混砂：吊泵大修，清除池内砂。
- 7-r23 电流过大——参见“Pump fails to start”：按 7-r1 至 7-r5 排查。
- 7-r24 振动/噪声——泵内部磨损：修理/更换。
- 7-r25 振动/噪声——泵堵塞：清理泵。
- 7-r26 振动/噪声——汽蚀或涡流：提高吸入水位，在适当流量运行。
- 7-r27 振动/噪声——管线或基础共振：修正以改变振动特性。
- 7-r28 振动/噪声——转动部件与固定部件接触：泵内部检查，修理/更换。
- 7-r29 振动/噪声——叶轮损坏：修理/更换。