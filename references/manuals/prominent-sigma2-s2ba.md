# ProMinent Sigma/2 Basic S2Ba 隔膜计量泵操作说明书摘录（英文原文 + 项目中文翻译）

- 文档：`Operating instructions Diaphragm Motor-Driven Metering Pump Sigma / 2 Basic Type S2Ba`
- 编制 / 发布：ProMinent GmbH（Im Schuhmachergewann 5 - 11, 69123 Heidelberg, Germany）
- 主源文档号 / 版本：`Part no. 985908`，`BA SI 088 01/19 EN`；PDF 元数据创建日期 `2019-03-12`；**96 页**；英文；官方 ProMinent 瑞士站说明书库。
- 主源 URL：https://www.prominent.ch/resources/OperatingInstructions/English/9543/985908-BA-SI-088-01-19-EN-Motorpump-Sigma-2-S2Ba-EN.pdf
- 对照旧版（任务单指定的 2014 英文版，未作主源）：`Part no. 985908`，`BA SI 063 01/14 EN`；PDF 元数据创建日期 `2014-01-07`；68 页；URL：https://www.prominent.com/resources/OperatingInstructions/English/9543/985908-BA-SI-063-01-14-EN-Motorpumpe-Sigma-2-S2Ba-EN.pdf
- 对照新版（中文 2022 版，仅作交叉核对）：`部件编号 984282`，`版本：BA SI 025 07/22 ZH`；PDF 元数据创建日期 `2022-07-04`；80 页；URL：https://www.prominent.de/resources/OperatingInstructions/Chinese/14773/984282-BA-SI-025-07-22-ZH-Sigma-2-Basis-ZH.pdf
- 下载 / 摘录日期：2026-12-26
- 来源性质：ProMinent 官方完整操作说明书（Original operating instructions），非产品页、样本、报价单或第三方摘要。主源 2019 英文版来自 ProMinent 瑞士站（prominent.ch）官方说明书库，PDF 元数据与正文均标 `ProMinent`；2014 英文版来自 ProMinent 官方站（prominent.com）；2022 中文版来自 ProMinent 德国站（prominent.de）。
- 说明：本文件只摘录项目会引用的条文和表，非全文。主表 `quote` 一律取 2019 英文版；中文为**项目翻译**（参考 2022 中文官方版措辞，但本表不把两版拼成一份手册）。`validate.py` 校验的 quote 以本文件主表英文原文为准。
- 覆盖边界：只收 **Sigma/2 Basic S2Ba**。不得并入 Sigma/1、Sigma/2 S2Ca/S2Cb/SCKa、alpha、gamma、Grundfos DDA/DMH 等。手册第 19 节标准电机数据表页脚出现 `S2CaHM` / `SiBa` 字样，是通用电机数据表下的泵型示例，不是本书覆盖 S2Ca/SiBa；本手册产品型号页、EC 声明均为 `S2Ba`，不要把那些字样当作覆盖型号。
- 主源选择理由：2019 英文版是官方直接可下载的完整 PDF，96 页，含 ATEX 标识说明、TTT 液力端、电机数据表、1000 m 安装高度和完整第 13 章故障表；2014 英文版仅 68 页，缺少上述 ATEX 专章、TTT 和电机数据表，故不用 2014 版作主源。2022 中文版更新（80 页）但按任务单定位为交叉核对/备选，未替代英文主源；其与 2019 英文版的差异见 A3 及本文件第 7 节。

## 1. 产品识别、覆盖型号与版本

- 封面 / 标题：`Diaphragm motor-driven metering pump` / `Sigma/ 2 Basic type S2Ba`。
- 第 22/24 节 EC 声明：产品类型 `S2Ba...`（2019 英文版 p89、p90 的 ATEX 声明也写 `Product type: S2Ba...`）。
- 第 1 节 identity code（2019 英文版 p5–6）以 `S2Ba Sigma 2 Basic Type` 开头；`H` = `Main power end, diaphragm`。
- 容量 / 规格代码：`16050`、`16090`、`16130`、`07120`、`07220`、`04350`（性能表按 PVT/SST 分列，见第 3 节）。
- 泵头材质：`PV` = PVDF；`SS` = Stainless steel；`TT` = `PTFE + carbon`（2019 英文版 p5）。
- 密封材料：2019 英文版 identity code 只列 `T` = `PTFE seal`；2022 中文版另列 `F`（FDA）、`G`（1935/2004 (10/2011)）、`H`（卫生级设计），见第 7 节版本差异。
- 位移体：`S` = `Multi-layer safety diaphragm with optical rupture indicator`；`A` = `Multi-layer safety diaphragm with diaphragm rupture signalling (contact)`；`H` = `Diaphragm for hygienic pump head`。
- 泵头规格：`0` no valve springs；`1` with 2 valve springs, Hastelloy C; 0.1 bar；`4`–`7` 带溢流阀（FPM/EPDM 密封，带/不带阀弹簧）；`H` Hygienic pump head with tri-clamp connectors (max. 10 bar)。
- 液压接头：`0`–`4`、`7`–`9`（标准螺纹、锁紧螺母+PVC/PP/PVDF/SS 插接件、PVDF/SS 软管套管、SS 焊接套筒）；2022 中文版另列 `C` 无菌夹紧螺旋连接 DIN 11864-3，见第 7 节。
- 设计：2019 英文版列 `0` / `1` / `F` / `M`；2022 中文版把 `F` 归于密封材料并在“规格”列只列 `0` / `1` / `M`，见第 7 节版本差异。
- 电源 / 电机：2019 英文版 identity code 在电源栏列 `_ Connection data - see motor nameplate`、`1` No motor B14 flange size 71 (DIN)、`2` No motor C 42 flange (NEMA)、`3` No motor B 5 size 56 (DIN)；第 15.6 节电机数据表另列 `S`、`T`、`R`、`V0`、`M`、`N`、`L1`、`L2`、`P1`、`P2`（p70–71）。2022 中文版 identity code 直接把 `S/T/R/V0/M/N` 列在电源栏；见第 7 节。
- 防护等级：`0 IP 55 (standard)`；`1 Exe design ATEX-T3 ***`；`2 Exd design ATEX-T4 ***`（2019 英文版 p6；`***` 提示见泵铭牌与 ATEX 一致性声明）。
- 冲程传感器：`0` no stroke sensor (standard)；`2` Pacing relay (reed relay)；`3` Stroke sensor (Namur) for areas at risk from explosion。
- 冲程长度调整：2019 英文版 p6 列 `0` Manual (standard)；`1`–`6` 带伺服电机/控制电机 `85 ... 265 V, 50/60 Hz`（不同 0/4...20 mA 选项）；2022 中文版只列 `0`、`1`、`4`，见第 7 节。
- 哪些章节适用于 S2Ba：整本手册的操作、液压/电气安装、启动、维护、第 13 章 Troubleshooting、第 15 章 Technical data 均适用于 S2Ba；不把第 19 节标准电机数据表页脚的 `S2CaHM` / `SiBa` 示例当覆盖型号。
- 结论：**建议转 active**，但需主审先裁决 2019 英文版与 2022 中文版的差异（尤其 identity code、ATEX、齿轮油量、60 Hz 16130 流量、黏度表）以及最终采用哪版作条目主源；在裁决前本摘录以 2019 英文版为主源，2022 中文仅交叉核对。

## 2. 泵型、液力端与材质

- 5.1 Pump（p29）：`The metering pump is an oscillating diaphragm pump, the stroke length of which is adjustable. An electric motor drives the pump.`
- 5.2 Liquid end（p29）：隔膜（2）将泵头（4）的泵容积与外部密封隔离；隔膜向泵头内运动时吸入阀（1）关闭、介质经排出阀（3）流出；隔膜反向运动时排出阀关闭、介质经吸入阀进入泵头。图中件号：1 Suction valve、2 Diaphragm、3 Discharge valve、4 Dosing head、5 Backplate、13 Safety diaphragm。
- 5.3 Integral relief valve（p29）：`The integral relief valve normally operates as a simple, directly controlled bleeder valve.` 压力超过预设值时介质经软管接口流出；`The integral relief valve can only protect the motor and the gear, and then only against impermissible positive pressure that is caused by the metering pump itself. It cannot protect the system against positive pressure.` 旋钮逆时针旋到 `open` 时作为排气/引液辅助（priming aid）。
- 5.4 Multi-layer safety diaphragm（p30）：`With visual diaphragm rupture sensors, in the event of a diaphragm rupture, the lowered red cylinder (6) springs forward beneath the transparent cover (7) so that it then becomes clearly visible`；`With the electrical diaphragm rupture sensor, a switch is switched.` 需要外接信号装置。
- 材质（第 15.3 节 Wetted materials，p69）：
  - `PVT`：Liquid end `PVDF`；Suction/pressure connector `PVDF`；Seals / ball seat `PTFE/PTFE`；Balls `Ceramic / glass **`；Springs `Hastelloy C4`；Integral relief valve `PVDF/FPM or EPDM`。
  - `TTT`：Liquid end `PTFE + 25% carbon`；Suction/pressure connector `PVDF`；Seals / ball seat `PTFE/PTFE`；Balls `Ceramic`；Springs `Hastelloy C4`；Integral relief valve `PVDF/FPM or EPDM`。
  - `SST`：Liquid end `Stainless steel 1.4404`；Suction/pressure connector `Stainless steel 1.4581`；Seals / ball seat `PTFE/PTFE`；Balls `Stainless steel 1.4404`；Springs `Hastelloy C4`；Integral relief valve `Stainless steel/FPM or EPDM`。
  - `* Diaphragm is PTFE-coated`；`** Types 07120, 07220, 04350`。
- 2022 中文版 p57 的材质表与 2019 英文一致（另将 `Hastelloy C4` 写作“哈氏合金 C4”）；2022 中文版 p57 未新增其他材质牌号。

## 3. 性能数据（第 15.1 节，p67–68）

- 页首说明：`Performance data for TTT, see type PVT`；`All figures refer to water at 20 °C.`；`The suction lift applies to a filled suction line and filled liquid end - when installed correctly.`
- 50 Hz 运行（2019 英文版 p67）：

| Type | 最大背压 bar | 最大背压下最小流量 l/h | ml/stroke | 最大冲程频率 strokes/min | 吸入高度 m water column | 允许吸入侧预压 bar | 接口 R"-DN |
|---|---:|---:|---:|---:|---:|---:|---|
| 16050 PVT | 10 | 50 | 11.4 | 73 | 7 | 3 | 1" - 15 |
| 16050 SST | 16 | 47 | 11.4 | 73 | 7 | 3 | 1" - 15 |
| 16090 PVT | 10 | 88 | 11.4 | 132 | 7 | 3 | 1" - 15 |
| 16090 SST | 16 | 82 | 11.4 | 132 | 7 | 3 | 1" - 15 |
| 16130 PVT | 10 | 135 | 10.9 | 198 | 7 | 3 | 1" - 15 |
| 16130 SST | 16 | 124 | 10.9 | 198 | 7 | 3 | 1" - 15 |
| 07120 PVT | 7 | 126 | 27.4 | 73 | 5 | 1 | 20* |
| 07120 SST | 7 | 126 | 27.4 | 73 | 5 | 1 | 20* |
| 07220 PVT | 7 | 220 | 27.7 | 132 | 5 | 1 | 20* |
| 07220 SST | 7 | 220 | 27.7 | 132 | 5 | 1 | 20* |
| 04350 PVT | 4 | 350 | 29.4 | 198 | 5 | 1 | 20* |
| 04350 SST | 4 | 350 | 29.4 | 198 | 5 | 1 | 20* |

- 60 Hz 运行（2019 英文版 p68）：

| Type | 最大背压 bar | 最大背压下最小流量 l/h | gph | 最大冲程频率 strokes/min | 吸入高度 m water column | 允许吸入侧预压 bar | 接口 R"-DN |
|---|---:|---:|---:|---:|---:|---:|---|
| 16050 PVT | 10 | 60 | 15.9 | 87 | 7 | 3 | 1" - 15 |
| 16050 SST | 16 | 56 | 14.8 | 87 | 7 | 3 | 1" - 15 |
| 16090 PVT | 10 | 106 | 27.8 | 158 | 7 | 3 | 1" - 15 |
| 16090 SST | 16 | 98 | 26.0 | 158 | 7 | 3 | 1" - 15 |
| 16130 PVT | 10 | 156 | 41.0 | 238 | 7 | 3 | 1" - 15 |
| 16130 SST | 16 | 148 | 39.2 | 238 | 7 | 3 | 1" - 15 |
| 07120 PVT | 7 | 150 | 39.7 | 87 | 5 | 1 | 1 1/2" - 25* |
| 07120 SST | 7 | 150 | 39.7 | 87 | 5 | 1 | 1 1/2" - 25* |
| 07220 PVT | 7 | 264 | 69.7 | 158 | 5 | 1 | 1 1/2" - 25* |
| 07220 SST | 7 | 264 | 69.7 | 158 | 5 | 1 | 1 1/2" - 25* |
| 04350 PVT | 4 | 420 | 108.0 | 238 | 5 | 1 | 1 1/2" - 25* |
| 04350 SST | 4 | 420 | 108.0 | 238 | 5 | 1 | 1 1/2" - 25* |

- 说明：`*` 针对 07120/07220/04350，泵头阀为 DN 25 (G1 1/2)，但可订购连接件已缩到 DN 20，管配可做 DN 20。
- 精度：`Reproducibility ±2 % *`；`* - when installed correctly, under constant conditions, at least 30% stroke length and water at 20 °C`（p68）。
- 冲程长度调节（p49）：`Only adjust the stroke length when the pump is running. This is easier and also better for the pump.`；`100% = 4 rotations`；`25 % = 1 rotation`；`0.5 % = 1 scale mark on stroke adjustment dial`。手册正文未另列“最小冲程百分比”，不把产品页的“0–100%”当手册条文；按刻度盘图示 0–100% 及上述圈数/刻度描述。
- 介质黏度（2019 英文版 p37、p49）：`The integral relief valve no longer operates reliably with feed chemicals having a viscosity of greater than 200 mPa s.` / `Only use the integral relief valve with feed chemicals having a viscosity up to 200 mPa s.` 2019 英文版未给整泵黏度范围表；2022 中文版 p56 新增表 6（见第 7 节），不把中文版数值并入英文主表。

## 4. 电气、防护、环境与安装方向

- 电源 / 电机：2019 英文版第 15.6 节（p70–71）按 identity code 列 `S`、`T`、`R`、`V0`、`M`、`N`、`L1`、`L2`、`P1`、`P2`：
  - `S`：3-phase, IP 55，220-240 V / 380-420 V 50 Hz，0.25 kW；265-280 V / 440-480 V 60 Hz，0.25 kW。
  - `T`：3-phase, IP 55，同上电压/频率，0.25 kW，带 PTC，调速范围 1:5。
  - `R`：3-phase, IP 55，230 V/400 V 50/60 Hz，0.37 kW，带 PTC，调速范围 1:20，带外部风扇（1-phase 230 V 50/60 Hz）。
  - `V0`：1-phase AC, IP 55，230 V ±5% 50/60 Hz，0.37 kW，带集成变频器调速电机，调节范围 1:20。
  - `M`：1-phase AC, IP 55，230 V ±5% 50/60 Hz，0.18 kW；`N`：1-phase AC, IP 55，115 V ±5% 60 Hz，0.18 kW。
  - `L1`：3-phase，`II 2G Ex h IIC Gb T3 X`，220-240 V / 380-420 V 50 Hz，0.18 kW；`L2`：`II 2G Ex h IIC Gb T4 X`，同电压/频率，0.18 kW，带 PTC，调速范围 1:5；`P1`：`II 2G Ex h IIC Gb T3 X`，250-280 V / 440-480 V 60 Hz，0.18 kW；`P2`：`II 2G Ex h IIC Gb T4 X`，同电压/频率，0.21 kW，带 PTC，调速范围 1:5。
- 标准电机数据表（第 19 节，p79）：`Bestell Nr. 1011036`，`Hersteller ATB`，`Motor-Typ AF63/4C-7`，`Schutzart IP55`，`Bemessungsfrequenz 50 / 60 Hz`，`Bemessungsleistung 0,250kW`，`Wärmeklasse F`，`Bemessungsdrehzahl 1380 U/min` / `1680 rpm`，`Bemessungsspannung 380-420/220-240V` / `380-480/220-280V`，`Bemessungsstrom 0,89/1,54A` / `0,80/1,47A`。该页为示例标准电机数据表；其他电机按铭牌与电机说明书，不把该表当所有电机通用值。
- 防护等级：`0 IP 55 (standard)`；`1 Exe design ATEX-T3 ***`；`2 Exd design ATEX-T4 ***`（p6）。
- 环境 / 介质（p69–70）：
  - 储存和运输温度：`-10 ... +50 °C`；运行环境温度（drive + motor）：`-10 ... +45 °C`。
  - 介质温度：`PVT liquid end`：`Max. temperature long-term at max. operating pressure` `65 °C`；`Max. temperature for 15 min at max. 2 bar` `100 °C`；`Minimum temperature` `-10 °C`。
  - `TTT liquid end`：`Max. temperature, long-term at max. operating pressure` `50 °C`；`Minimum temperature.` `-10 °C`。
  - `SST liquid end`：`Max. temperature, long-term at max. operating pressure` `90 °C`；`Max. temperature, for 15 min at max. 2 bar` `120 °C*`；`* not in areas at risk from explosion`；`Minimum temperature.` `-10 °C`。
  - 空气湿度：`Maximum air humidity*: 92 % relative humidity`；`*non-condensing`。
  - 安装高度：`Maximum installation height*: 1000 m above standard zero`；`* with standard pumps: Fit at higher installation heights at your own risk. with ATEX pumps: We urgently advise that you contact a specialist for ATEX motors at higher installation heights!`
- 黏度：仅集成式溢流阀限制 `up to 200 mPa s`（p37、p49）；2019 英文版没有整泵黏度范围表。2022 中文版 p56 表 6 列：标准 200 strokes/min、0…200 mPas；带阀弹簧 130 strokes/min、200…500 mPas；带阀弹簧和吸入侧入口 90 strokes/min、500…1000* mPas（*仅针对正确匹配的装配）。该表只在中文 2022 版，见第 7 节。
- 安装方向（p32–33）：
  - 基座：`Ensure that the base is horizontal, flat and permanently load-bearing.`；`Do not allow the base to vibrate.`；`Vibrations can disturb the liquid end valves.`
  - 液力端：`The liquid end valves cannot close correctly if they are not upright.`；`Ensure that the discharge valve is upright.`；`Secure the metering pump so that no vibrations can occur.`
  - 需在泵头、吸入阀、排出阀周围留出维护空间；控制元件（冲程调节旋钮/指示盘 A）应易接近。
- 隔膜破裂传感器：`Only above approximately 2 bar system back pressure is a signal generated in the event of the rupture of a diaphragm.`；`Only rely on the diaphragm rupture sensor with back pressures of greater than 2 bar.`（p37、p47）；也可按安装允许加背压阀并设至至少 2 bar。
- 泵头螺钉拧紧扭矩（2019 英文版 p54）：`Tightening torque for screws: 7.5±0.5 Nm`（同页标题 `Tightening torques` / `Liquid ends with integral relief valve`）。2022 中文版 p45 同为 `螺栓的拧紧扭矩：7.5±0.5 Nm`；2014 英文版 p33 为 `Tightening torques for dosing head` / `4.5 ... 5.0 Nm`，2014 中文版 p35 也为 `4.5 ... 5.0 Nm`，见第 6 节版本冲突。
- 溢流管：`Route the overflow line with a continuous slope and moreover with the tube nozzle pointed downwards`；`Never connect a metal overflow line to the relief valve.`（PVT 液力端有开裂风险，p37）；溢流管回贮存容器，不得接入吸入管导致排气功能受阻。

## 5. 第 13 章 Troubleshooting 故障表（2019 英文版 p61–63）

- 章节：`13 Troubleshooting`；故障表标题 `Tasks`；表头 `Fault description | Cause | Remedy | Personnel`。
- 原表结构：单一表，无 12.1/12.2 子节；**7 个故障描述、11 条原因行**。按原表顺序给稳定 `cause_key = 13-r1`–`13-r11`（不合并相同原因、不删“All other faults”行）。
- 原文摘录（2019 英文版 p62–63；引文按 PDF 换行合并，断词连字符已合并）：

| cause_key | 原表行 | 原文故障现象 | 原文原因 | 原文处置 | 原文页/备注 |
|---|---:|---|---|---|---|
| 13-r1 | 1 | Pump does not prime in spite of full stroke motion and bleeding. | The valves are dirty or worn. | Repair the valves - see chapter entitled "Repair". | p62；Technical personnel |
| 13-r2 | 2 | Pump does not prime in spite of full stroke motion and bleeding. | The feed chemical has particles larger than 0.3 mm. | Install a suitable filter in the suction line. | p62；Technical personnel |
| 13-r3 | 3 | Pump does not reach high pressure rates. | The valves are dirty or worn. | Repair the valves - see chapter entitled "Repair". | p62；Technical personnel |
| 13-r4 | 4 | Pump does not reach high pressure rates. | The motor is wired incorrectly. | 1. Check the mains voltage and mains frequency. 2. Wire the motor correctly. | p62；Electrician |
| 13-r5 | 5 | Pump does not reach high pressure rates. | The mains voltage has failed. | Eliminate the cause. | p62；Electrician |
| 13-r6 | 6 | Fluid is escaping from the backplate. | The dosing head screws are no longer tight enough. | Tighten the screws crosswise to the specified tightening torque. | p62；Technical personnel |
| 13-r7 | 7 | Fluid is escaping from the backplate. | The diaphragm leaks.** | Replace the diaphragm - refer to the "Repair" chapter. | p62；Technical personnel |
| 13-r8 | 8 | Large leaks occur at the relief valve. | The ball or ball seat are dirty or worn. | Clean or replace the ball and ball seat.* | p62；Technical personnel |
| 13-r9 | 9 | The diaphragm rupture sensor has triggered. | The operating diaphragm has ruptured.** | Replace the diaphragm - refer to the "Repair" chapter. | p62；Technical personnel |
| 13-r10 | 10 | The drive motor is very hot. | The discharge line is seriously constricted. | Rectify any constriction of the discharge line. | p63；Technical personnel |
| 13-r11 | 11 | All other faults. | Other causes. | Call ProMinent® Service. | p63；无具体原因，只写联系厂家服务 |

- 脚注 / 警告：`* If necessary use the cross-section drawing of the integral relief valve in the "Functional Description" chapter.`；`**` 后警告：`When dosing combustible feed chemicals or in areas at risk from explosion, under no circumstances must the second diaphragm also rupture.` `If the pump diaphragm rupture sensor triggers, stop the pump immediately and only operate once a new multi-layer safety diaphragm has been fitted.`；`Once the operating membrane has ruptured, precise dosing of the pump can no longer be guaranteed.` `Do not continue to use the pump for critical process dosing.`；`For uncritical processes, the pump can continue to be operated for some time after the break in emergency service mode at full operating pressure and free from leaks up until replacement of the diaphragm.`；`Only with "Physiologically safe" design: Following a diaphragm rupture, the pump loses its FDA certification until the diaphragm has been replaced.`
- 项目中文翻译（仅对照，不是中文官方版原文）：

| cause_key | 现象（项目翻译） | 原因（项目翻译） | 处置（项目翻译） |
|---|---|---|---|
| 13-r1 | 尽管冲程运动完整且已排气，泵仍不吸液 | 阀脏污或磨损 | 维修阀——见“维修”章节 |
| 13-r2 | 尽管冲程运动完整且已排气，泵仍不吸液 | 计量介质含大于 0.3 mm 的颗粒 | 在吸入管安装合适过滤器 |
| 13-r3 | 泵达不到高压力 | 阀脏污或磨损 | 维修阀——见“维修”章节 |
| 13-r4 | 泵达不到高压力 | 电机接线错误 | 1. 检查电源电压和频率；2. 正确接线电机 |
| 13-r5 | 泵达不到高压力 | 电源电压失效 | 排除原因 |
| 13-r6 | 液体从背板处泄漏 | 泵头螺栓不再足够紧固 | 按指定拧紧力矩交叉拧紧螺栓 |
| 13-r7 | 液体从背板处泄漏 | 隔膜泄漏** | 更换隔膜——见“维修”章节 |
| 13-r8 | 溢流阀处大量泄漏 | 阀球或阀座脏污或磨损 | 清洁或更换阀球和阀座* |
| 13-r9 | 隔膜破裂传感器已触发 | 工作隔膜已破裂** | 更换隔膜——见“维修”章节 |
| 13-r10 | 驱动电机很热 | 排出管路严重变窄 | 排除排出管路的变窄 |
| 13-r11 | 所有其他故障 | 其他原因 | 联系 ProMinent 服务 |

- 说明：`13-r1`/`13-r2` 共用同一故障描述“Pump does not prime in spite of full stroke motion and bleeding.”；`13-r3`–`13-r5` 共用“Pump does not reach high pressure rates.”；`13-r6`/`13-r7` 共用“Fluid is escaping from the backplate.”。保留每一行独立 `cause_key`，不因原因重复合并。

## 6. 与 2014 英文版、2022 中文版的版本差异（只记录，不自行裁决）

- 2014 英文版（`985908 BA SI 063 01/14 EN`，68 页）：
  - 第 12 章 Troubleshooting p40–42，故障表 7 个故障描述、11 条原因行，行内容与 2019 第 13 章基本相同；`13-r11` 处置为 `Call the ProMinent customer services.`（2019 为 `Call ProMinent® Service.`）；`13-r8` 2014 无 `*` 脚注（2019 有 `Clean or replace the ball and ball seat.*`）。
  - 无 ATEX 标识说明专章（仅 identity code `Exe design ATEX-T3` / `Exd design ATEX-T4` 和 EC 声明中的 `94/9/EC` 标识；2019 改为 `2014/34/EU` + EN ISO 80079-36/-37）。
  - 无 TTT 液力端性能/材质/温度数据；无第 15.6 节电机数据表（仅写 `For motor data - refer to the nameplate`）；无 1000 m 安装高度；无 85–265 V 冲程驱动电压（2014 为 230 V / 115 V）；齿轮油 0.5 l；60 Hz 16130 PVT 流量 156 l/h；**泵头螺钉拧紧扭矩 4.5 ... 5.0 Nm**（p33）。2019 英文版已加入 TTT、电机数据表、1000 m、85–265 V，齿轮油仍 0.5 l、60 Hz 16130 仍 156 l/h，**拧紧扭矩改为 7.5±0.5 Nm**（p54）。
- 2022 中文版（`984282 BA SI 025 07/22 ZH`，80 页）：
  - 第 13 章“排除功能故障”p51–52，故障表 7 个故障描述、11 条原因行，与 2019 英文版逐行对应，未增删故障行；章节号同为 13，因此 `13-r1`–`13-r11` 可一一对照。
  - 新增/差异：identity code 增加密封材料 `F`/`G`/`H`、液压接头 `C`、电源 `S`/`T`/`R`/`V0`/`M`/`N`；设计栏由 2019 的 `0`/`1`/`F`/`M` 变为 `0`/`1`/`M`；冲程长度调整只列 `0`/`1`/`4`；新增 15.2 黏度表（标准/带阀弹簧/带阀弹簧+吸入侧入口 0…200/200…500/500…1000 mPas）；齿轮油 `0.55 l`（2019 英文 0.5 l）；60 Hz 16130 PVT 流量 `163 l/h`（2019 英文 156 l/h）；ATEX 部分增加“最大安装高度 1000 m、绝缘电阻必须大于 5 MOhm、ATEX 环境温度 -10…+40 °C、TTT/SST ATEX 介质温度 50/90 °C”等表述（2019 英文 ATEX 声明也有 -10…+40 °C、最高介质 90 °C、X 特殊条件，但未以同样表格列 5 MOhm/1000 m）。
  - 中文版把 2019 英文的 `backplate` 译为“泵头垫圈”（13-r6/r7 故障现象），英文原文仍为 `backplate`；B 条目 quote 应以英文主源为准，不按中文译文改写英文。中文 2022 版 p45 泵头螺钉拧紧扭矩同样为 `7.5±0.5 Nm`，与 2019 英文一致，不是 2014 的 `4.5 ... 5.0 Nm`。
- 未采用来源：检索到第三方 ManualsLib 预览显示 2022 英文版 `Part no. 985908` / `Version: BA SI 107 07/22 EN`（标题 Sigma S2Ba），但未取得 ProMinent 官方完整 PDF；按任务单不把第三方预览当主源，仅记为版本线索，待主审确认是否向 ProMinent 索取官方 2022 英文版。

## 7. 项目备注（非原文）

- **只做 S2Ba**：不要把 Sigma/2 S2Ca/S2Cb/SCKa、Sigma/1、alpha、gamma、Grundfos DDA/DMH 的故障表、阈值、材质、案例并入；2019 英文版第 19 节通用电机数据表页脚出现 `S2CaHM` / `SiBa` 字样不是覆盖范围。
- **版本冲突不裁决**：2019 英文 vs 2022 中文的 identity code、ATEX 表述、黏度表、齿轮油量（0.5 vs 0.55 l）、60 Hz 16130 流量（156 vs 163 l/h）差异已逐项列出；B 条目 quote 以主源 2019 英文为准，中文版仅作交叉核对。主审若决定改用 2022 中文版为主源，需重新核对 `13-r*` 引文与所有技术数据，并重写条目字段。
- **故障表边界**：`13-r11` 仅有“Other causes / Call ProMinent® Service.”，无具体原因，是否入条目由主审决定；`13-r4`/`13-r5` 为电气类（Electrician），`13-r6`/`13-r7` 为泵头/隔膜，`13-r8` 为溢流阀阀球/阀座，`13-r9` 为隔膜破裂传感器动作，`13-r10` 为排出管路变窄导致电机很热；不要把 13-r9 与 13-r7 合并（一个是传感器触发、一个是背板处泄漏/隔膜泄漏）。
- **官网产品页与手册冲突（以手册为准）**：ProMinent 官网 Sigma/2 Basic 产品页写“冲程长度调节范围 0–100%”“借助自锁旋钮以 1% 步幅手动调节”；2019 英文手册 p49 只列 `100% = 4 rotations`、`25 % = 1 rotation`、`0.5 % = 1 scale mark on stroke adjustment dial`。B 条目不得用产品页 1% 步幅/0–100% 覆盖手册的刻度/圈数描述，且手册正文未列“最小冲程百分比”。
- **本手册未给出/不得推算**：2019 英文版未给 pH、密度上限、含固率、最大颗粒直径（除 13-r2 的 0.3 mm 颗粒限值外）、整泵黏度范围表（仅溢流阀 200 mPa·s）；不得从其他系列/品牌或 2022 中文版直接补入英文主表。2022 中文版新增黏度表已单列在 A3，供主审决定是否采用。
- **安全/隔离**：维修前必须断电、卸压、按安全数据表冲洗；泵头/阀/隔膜拆装需专业人员；不得带压拆卸；这些安全门不替代 CJJ 60 条文，由 B/主审处理。

## 8. 收尾复核（2026-12-26，A+C 收尾任务追加；不改前文主源摘录与既有 quote）

> 说明：前文第 1–7 节保持原样。本轮补做任务要求的 2022 英文版获取尝试、2019 英文主源/2014 英文/2022 中文官方全文重新下载核对、13-r1–13-r11 逐行对照及 13-r11 措辞复核。**前文 §6（原第 163 行）把 `V0/M/N` 写成 2022 中文版 identity code 电源栏新增项，经官方 2022 中文版原文复核不成立：p6 电源栏只列 `S`/`T`/`R` 与无电机 `1/2/3`；`V0/M/N` 在 p58 的 15.7“电机数据”表中（2019 英文版 p70 同样已有），不是 identity code 电源栏选项。特此以本节为准。**

### 8.1 复核卡

- **既有主源（不变）**：ProMinent 官方 2019 英文版《Operating instructions — Diaphragm motor-driven metering pump Sigma/2 Basic type S2Ba》，`Part no. 985908`，`Version: BA SI 088 01/19 EN`，`P_SI_0074_SW`；URL `https://www.prominent.ch/resources/OperatingInstructions/English/9543/985908-BA-SI-088-01-19-EN-Motorpump-Sigma-2-S2Ba-EN.pdf`；2026-12-26 重新下载：HTTP 200、96 页、3,060,626 bytes，PDF 元数据 `CreationDate 2019-03-12`、`ModDate 2019-03-12`、title `Diaphragm motor-driven metering pump, Sigma/ 2 Basic type S2Ba`。来源：ProMinent 官网（prominent.ch）直链，官方 PDF。**主源建议不变。**
- **2014 英文版（重新下载核对，用于版本差异）**：官方 URL `https://www.prominent.com/resources/OperatingInstructions/English/9543/985908-BA-SI-063-01-14-EN-Motorpumpe-Sigma-2-S2Ba-EN.pdf`；HTTP 200、68 页、2,317,360 bytes；元数据 `CreationDate 2014-01-07`、title `BA_Sigma_2_Basis cut, 2, en_GB`；`Version: BA SI 063 01/14 EN`、`P_SI_0074_SW`。
- **2022 中文版（重新下载核对，官方全文，本轮采用为 2022 对照本）**：官方 URL `https://www.prominent.de/resources/OperatingInstructions/Chinese/14773/984282-BA-SI-025-07-22-ZH-Sigma-2-Basis-ZH.pdf`；HTTP 200、80 页、2,552,463 bytes；元数据 `CreationDate 2022-07-04`、`ModDate 2022-07-04`、title `隔膜式电机计量泵, Sigma/ 2 基本型 S2Ba`；`Part no. 984282`、`Version: BA SI 025 07/22 ZH`、`P_SI_0074_SW`。来源：ProMinent 官网（prominent.de）直链，官方 PDF。
- **2022 英文版（未取得全文，仅预览）**：
  - ManualsLib 预览：`https://www.manualslib.com/manual/2636943/Prominent-Sigma-S2ba.html`；页面仅显示封面信息 `Operating instructions — Diaphragm motor-driven metering pump — Sigma/ 2 Basic type S2Ba — EN — P_SI_0074_SW`、`Part no. 985908`、`Original operating instructions (2006/42/EC)`、`Version: BA SI 107 07/22 EN`；没有可用的正文/故障表全文，**不计作全文，不作为对照本**。
  - 2026-12-26 尝试官方直链候选 5 条（prominent.ch / prominent.com / prominent.de，`English/9543/` 与 `English/24098/` 两种目录，文件名按 `985908-BA-SI-107-07-22-EN-Motorpump-Sigma-2-S2Ba-EN.pdf` 构造）均返回 **HTTP 404**；官方产品页下载区由脚本渲染，抓取原始 HTML 未取得直链。
  - 结论：**2022 英文完整版未取得**；本轮 2022 版对照全部使用官方 2022 中文完整版，差异以中文原文引用，不把 ManualsLib 预览或 2022 中文版回译成“2022 英文原文”。
- **日期**：2026-12-26。

### 8.2 A2 逐行清单：13-r1–13-r11（2019 英文主源 ↔ 2014 英文 ↔ 2022 中文）

> 2019 英文主源故障表：第 13 章，p62–63；2014 英文：第 12 章，表在 p40–41（警告 p42）；2022 中文：第 13 章“排除功能故障”，p51–52（表在 p52）。三版均为 7 个故障描述、11 条原因行，行序与 `13-r1`–`13-r11` 一一对应，**未增删行**。2022 中文原文 quote 如下；2014 英文除注明外与 2019 英文逐字相同。

| cause_key | 2019 英文原文（p62–63） | 2022 中文原文（p52） | 2014 英文 / 差异与影响 |
|---|---|---|---|
| 13-r1 | Fault: `Pump does not prime in spite of full stroke motion and bleeding.` Cause: `The valves are dirty or worn.` Remedy: `Repair the valves - see chapter entitled "Repair".` | 故障：`尽管已执行完整的冲程运动及排气过程，但泵未能进行抽吸。` 原因：`阀脏污或磨损。` 处置：`修复阀 - 参见“维修”章节。` | 2014 同 2019（p40–41）；逐项核对无差异（仅中文译文措辞）。 |
| 13-r2 | Cause: `The feed chemical has particles larger than 0.3 mm.` Remedy: `Install a suitable filter in the suction line.` | 原因：`计量介质中含有直径大于 0.3 mm 的颗粒。` 处置：`在吸入管道内安装合适的过滤器。` | 2014 同 2019；逐项核对无差异；0.3 mm 阈值三版一致。 |
| 13-r3 | Fault: `Pump does not reach high pressure rates.` Cause: `The valves are dirty or worn.` Remedy: `Repair the valves - see chapter entitled "Repair".` | 故障：`泵无法达到较高的压力。` 原因：`阀脏污或磨损。` 处置：`修复阀 - 参见“维修”章节。` | 2014 同 2019；逐项核对无差异。 |
| 13-r4 | Cause: `The motor is wired incorrectly.` Remedy: `1. Check the mains voltage and mains frequency. 2. Wire the motor correctly.` | 原因：`电机连接错误。` 处置：`1.检验电源电压和电源频率。 2.正确连接电机。` | 2014 同 2019；逐项核对无差异（步骤数、检查项相同）。 |
| 13-r5 | Cause: `The mains voltage has failed.` Remedy: `Eliminate the cause.` | 原因：`电源电压下降。` 处置：`排除故障原因。` | 2014 同 2019；**中文译文作“电源电压下降”，英文主源作 `has failed`**；语义略有宽窄差异（失效/下降），按英文主源 quote，中文只作对照，不据此改阈值或扩大语义。 |
| 13-r6 | Fault: `Fluid is escaping from the backplate.` Cause: `The dosing head screws are no longer tight enough.` Remedy: `Tighten the screws crosswise to the specified tightening torque.` | 故障：`液体从泵头垫圈处溢出。` 原因：`泵头螺栓不够紧固。` 处置：`以指定的拧紧力矩按照交叉规则拧紧泵头螺栓。` | 2014 同 2019；中文把 `backplate` 译为“泵头垫圈”，英文主源仍为 `backplate`；按英文 quote，不改写英文。 |
| 13-r7 | Cause: `The diaphragm leaks.**` Remedy: `Replace the diaphragm - refer to the "Repair" chapter.` | 原因：`隔膜密封不严。**` 处置：`更换隔膜 - 参见“维修”章节。` | 2014 同 2019；逐项核对无差异；`**` 警告三版均保留。 |
| 13-r8 | Fault: `Large leaks occur at the relief valve.` Cause: `The ball or ball seat are dirty or worn.` Remedy: `Clean or replace the ball and ball seat.*` | 故障：`溢流阀泄漏严重。` 原因：`阀球或阀球座脏污或已磨损。` 处置：`清洁或更换阀球和阀球座。*` | 2014 同 2019 文字，但 2014 该行无 `*` 脚注标记（2019/2022 有 `*`）；属脚注标记差异，不影响原因/处置文字。 |
| 13-r9 | Fault: `The diaphragm rupture sensor has triggered.` Cause: `The operating diaphragm has ruptured.**` Remedy: `Replace the diaphragm - refer to the "Repair" chapter.` | 故障：`隔膜破裂传感器已触发。` 原因：`工作隔膜已破裂。**` 处置：`更换隔膜 - 参见“维修”章节。` | 2014 同 2019；逐项核对无差异；仍与 13-r7 分开，未合并。 |
| 13-r10 | Fault: `The drive motor is very hot.` Cause: `The discharge line is seriously constricted.` Remedy: `Rectify any constriction of the discharge line.` | 故障：`驱动电机过热。` 原因：`压力管道严重变窄。` 处置：`排除压力管道变窄的原因。` | 2014 同 2019；逐项核对无差异（“discharge line”译为“压力管道/排出管路”，同一含义）。 |
| 13-r11 | Fault: `All other faults.` Cause: `Other causes.` Remedy: `Call ProMinent® Service.` | 故障：`所有其它故障。` 原因：`其它原因。` 处置：`联系 ProMinent 售后服务人员。` | 2014 为 `Call the ProMinent customer services.`；三版均为兜底句，**无具体原因**。不改写成具体故障，不据此新增具体原因。 |

- **13-r11 措辞复核结论**：2019 英文 `All other faults. / Other causes. / Call ProMinent® Service.`；2022 中文 `所有其它故障。 / 其它原因。 / 联系 ProMinent 售后服务人员。`；2014 英文 `All other faults. / Other causes. / Call the ProMinent customer services.`。仍为“其他原因 + 联系厂家服务”，**不能落成具体部件原因**；维持既有“联系厂家服务”边界。

### 8.3 任务指定技术参数 / 版本差异核对（含页码与原文）

| 项目 | 2019 英文主源（96 页） | 2014 英文（68 页） | 2022 中文（80 页） | 2022 英文 | 差异与影响 |
|---|---|---|---|---|---|
| 泵头螺钉拧紧扭矩 | p54：`Tightening torque for screws: 7.5±0.5 Nm`（标题 `Tightening torques` / `Liquid ends with integral relief valve`） | p33：`Tightening torques for dosing head: 4.5 ... 5.0 Nm` | p45：`螺栓的拧紧扭矩：7.5±0.5 Nm` | 未取得全文 | 2019→2022 维持 7.5±0.5 Nm；2014→2019 由 4.5–5.0 改 7.5±0.5 Nm。按维修版本/主源使用，不混用。 |
| 齿轮油量 | p73：`Gear oil` 表 `Supplied quantity` / `Required quantity approx.` 为 `0.5 l` | p50：`0.5 l` | p61（15.13 齿轮油）：供应油量 `1.0 l`、所需油量大约 `0.55 l`（Mobil Gear 634，VG 460，订货号 1004542） | 未取得全文 | 2019/2014 为 0.5 l，2022 中文为 0.55 l；存在版本差异，不自行合并。 |
| 60 Hz 16130 PVT 流量 | p68：`16130 PVT`，`10 bar`，`145 psi`，`156 l/h`，`41.0 gph`，`238 strokes/min` | p46：`156 l/h`，`41.0 gph`，`238 strokes/min` | p56：`16130 PVT`，`10 bar`，`145 psi`，`163 l/h`，`41.0 gph`，`238 冲程/分钟` | 未取得全文 | 2019/2014 为 156 l/h，2022 中文为 163 l/h；**2022 中文表同时仍写 41.0 gph（41.0 US gph≈155 l/h），与 163 l/h 不一致，疑为 2022 中文表内单位换算/排版冲突，交主审/厂家确认，不据此换算阈值。** |
| identity code | p5–6 | p5–6（无密封 F/G/H、无液压接头 C、无 ATEX 专章） | p5–6 | 未取得全文 | 2022 中文 p5：密封件材料增 `F`（符合 FDA）/`G`（1935/2004 (10/2011)）/`H`（卫生级设计）；液压接头增 `C`（无菌夹紧螺旋连接 DIN 11864-3）；p6：设计栏为 `0`/`1`/`M`（2019 为 `0`/`1`/`F`/`M`，2022 把 `F` 放密封材料）；冲程长度调节只列 `0`/`1`/`4`（2019 列 `0`–`6`）；电源栏只列 `S`/`T`/`R` + 无电机 `1`/`2`/`3`。**前文 §6 称 2022 中文电源栏列 `V0`/`M`/`N` 系误记：`V0`/`M`/`N` 在 2022 中文 p58 15.7 电机数据表，2019 英文 p70 同样已有，非 identity code 电源栏选项。** |
| ATEX 标识 | p6–8 说明 + p89–90 声明 | 无 ATEX 标识说明专章；仅 identity code `Exe design ATEX-T3` / `Exd design ATEX-T4` 与旧 EC 声明 | p6–8 说明 + p76–77 声明 | 未取得全文 | 2019 与 2022 的 ATEX 机械一致性声明/安装声明均日期 `2018-11-16`，产品型号 `S2Ba...§$_ _`（§=`L` 或 `P`，$=`1` 或 `2`），系统防爆标识 `II 2G Ex h IIC T3 Gb X`（$=1）/`II 2G Ex h IIC T4 Gb X`（$=2），`X` 最高介质温度 `90 °C`，环境温度 `-10 ... +40 °C`；2022 中文说明 p8 温度等级表增列 `T6 85 °C`、`T5 100 °C` 及 T4 135 °C/T3 200 °C/T2 300 °C/T1 450 °C，并给出 EPL 示例及“X 可能为另一环境温度下限（例如 -10 °C）”；声明本体数值/日期/型号无变化。2022 中文 ATEX 安全说明另列最大安装高度 1000 m、绝缘电阻须大于 5 MΩ。 |
| 黏度表 | 无整泵黏度表；仅集成式溢流阀 `up to 200 mPa s`（p37、p49） | 无整泵黏度表 | p56 15.2 表 6：`标准` 200 冲程/分钟、`0 ...200` mPas；`带阀弹簧` 130 冲程/分钟、`200 ...500` mPas；`带阀弹簧和吸入侧入口` 90 冲程/分钟、`500 ...1000*` mPas；`* 仅针对正确匹配的装配。` | 未取得全文 | 2022 中文新增整泵黏度表；2019 英文主源没有，不能直接回填英文主源，供主审决定是否单列。 |
| 章节/故障表对应 | 第 13 章 p61–63（表 p62–63） | 第 12 章 p40–42（表 p40–41） | 第 13 章 p51–52（表 p52） | 未取得全文 | 2019 与 2022 章节号同为 13，`13-r1`–`13-r11` 一一对应；2014 章节号为 12（不是 13-r 编号来源）。 |

### 8.4 疑点与边界

- **2022 英文版全文未取得**：ManualsLib 仅有封面/目录预览（`Part no. 985908`、`Version: BA SI 107 07/22 EN`）；官方 5 条候选直链均 404；官方产品页下载链接由 JS 加载，未抓到直链。**不把 2022 中文版回译或 ManualsLib 预览宣称为 2022 英文原文。**
- **2022 中文版内部不一致**：p56 表 16130 PVT 同时写 `163 l/h` 与 `41.0 gph`，按 1 US gph≈3.785 L/h，41.0 gph≈155 L/h，与 163 不一致；不能自行判断哪个为准，记录待主审/厂家确认。
- **2022 中文版与 2019 英文差异**：齿轮油 0.55 vs 0.5 l；60 Hz 16130 PVT 163 vs 156 l/h；identity code 增密封 F/G/H、液压接头 C、设计栏改 0/1/M、冲程调节仅 0/1/4、电源栏无 V0/M/N；新增黏度表；新增 ATEX 说明 T6/T5 表/EPL 示例；ATEX 声明本体未变；拧紧扭矩均 7.5±0.5 Nm（2014 才为 4.5–5.0 Nm）。**不改既有条目，不自行统一版本。**
- **13-r11 仍为兜底句**：无具体原因，维持“联系 ProMinent 服务”，不挂具体故障原因；不因 2022 中文“所有其它故障”改写为具体原因。
- **前文 §6 误记更正**：2022 中文 identity code 电源栏没有 `V0`/`M`/`N`，见上表；`V0`/`M`/`N` 属 15.7 电机数据表（2019 英文 p70 亦有），不是 identity code 选项。旧主源 2019 英文保持不变，前文 §1–§7 不改，仅本节更正并交主审知悉。
- **未解决疑点（交主审）**：① 是否继续维持 2019 英文为主源（建议维持，因 2022 英文全文未取得）；② 2022 中文 16130 PVT 163 l/h 与 41.0 gph 冲突如何取舍；③ 2022 中文新增黏度表是否单独作为参考；④ 是否向 ProMinent 索取官方 2022 英文版 `BA SI 107 07/22 EN` 后再做英文逐字对照；⑤ 13-r11 是否保持在条目中或按主审规则处理。
- **改动边界**：仅本手册文件追加第 8 节与共享施工单 A/C 区；未改第 1–7 节、未改 faults/catalog/unknown-trees/tests/README/SKILL/docs、未运行 git、未新建/修改案例文件。
