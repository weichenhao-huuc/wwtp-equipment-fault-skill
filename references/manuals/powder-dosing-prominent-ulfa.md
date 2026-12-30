# ProMinent Ultromat® ULFa 连续式干粉絮凝剂制备装置安装、操作与维护手册摘录

- 文档：`Ultromat® ULFa — Continuous Flow System — Assembly and operating instructions`
- 原厂/品牌：ProMinent（普罗名特，ProMinent GmbH / ProMinent ProMaqua）
- 文档信息：`Part no. 985956`；`BA UL 039 02/18 EN`；图号 `A0777`；英文；共 100 页；版本/日期 `02/18`（2018 年 2 月）；标注 `Original Operating Instructions (2006/42/EC)`。
- 官方 PDF URL（prominent.com 官方下载路径）：https://www.prominent.com/resources/OperatingInstructions/English/9158/985956-BA-UL-039-02-18-EN-Ultromat-ULFa-S7-EN.pdf
- 摘录日期：2026-12-30
- 来源性质：ProMinent 官网公开的原厂完整 Assembly and operating instructions PDF；建议主审在 provenance 中按 `official_pdf` 登记。
- 说明：本文件只摘录项目引用的条文与故障排查章节，非全文。quote 一律取英文原文；中文为项目翻译，不是官方中文版。validate.py 校验的 quote 以本文件英文原文为准。
- 覆盖边界：只收 ProMinent Ultromat ULFa 连续流系统、且配置粉料投加机（identity code 中 `Powder feeder` 为 `P1`–`P4`）的机型，覆盖 tank size/extraction rate 0400、1000、2000、4000、6000、8000（手册第 6–7 页 identity code 与第 17 页表 2）。不覆盖 `P0 none`（无粉料投加机、仅液剂浓缩液配置）的 ULFa，不覆盖 Ultromat ATF/AF/ULP 等旧型号、其他品牌干粉/三槽式制备装置，也不覆盖独立计量泵、独立螺旋输送机、独立搅拌机、单台料仓或叠螺/带式/离心脱水机随机配套的絮凝混合槽。
- 本线仅取 ULFa 的“干粉制备模式 + 系统公共/电气故障”条目：故障表 15.3 中另有 7 个仅与液态浓缩液泵/储罐/流量计有关的故障信息，不适用于本干粉线，未建 cause_key；详见第 3.4 节排除清单。
- 手册关键参数/边界（第 16–18 页）：
  - 溶液浓度可设范围 `0.05 ... 1.0 %`；溶液黏度不得超过 `1500 mPas`；最大产出时熟化时间约 60 min；产能 400–8000 l/h（按 0400–8000 机型）。
  - 最大供水：ULFa 0400/1000/2000/4000/6000/8000 分别 600/1,500/3,000/6,000/9,000/12,000 l/h。
  - 粉料投加机型号与最大能力：TGD 11（0400、1000，11 kg/h）、TGD 18（2000，18 kg/h）、TGD 55（4000、6000，55 kg/h）、TGD 110（8000，110 kg/h）。
  - 电气额定功率 1.5/2.6/3.2/5.0/5.0/9.5 kW；外接熔断器 32 A；控制柜与搅拌器防护等级 IP 55；压力传感器 PL 2658，量程 0–250 mbar，信号 4–20 mA。
  - 手册未给出干粉含水率、粉料结块尺寸、PAM 品牌、进水悬浮物/硬度、过滤器压差报警值、湿锥体堵塞判定阈值、搅拌器电流/温度报警值等数值，均不推算；不得用其他品牌或论文数值补入。
- 与候选 ATF 的关系/改选理由：任务 0 节原候选为 ProMinent Ultromat ATF 系列。已下载核验 ProMinent 官方 2009 年英文手册 `BA-UL-016-04-09-GB.pdf`（Part no. 986397，34 页，`https://www.prominent.de/resources/OperatingInstructions/English/7270/BA-UL-016-04-09-GB.pdf`），其第 11 章 `Troubleshooting` 仅列 11.1“故障排除”和 11.2“传感器检查”，没有故障—原因—处置表，不满足完整故障表门槛；因此改选同一厂家更新、官方完整、含 15.3 故障—原因—处置表的 Ultromat ULFa 连续流干粉制备系统手册。建议 line id 由 `powder-dosing-prominent-atf` 改为 `powder-dosing-prominent-ulfa`（待主审确认）。

## 1. 产品识别、结构与关键原文

- 用途与适用场景：`The Ultromat® manufactured by ProMinent is an automatic polyelectrolyte preparation system.`；`The Ultromat® can be used in any application where synthetic polymers are to be automatically prepared to form polymer solutions, e.g. to act as flocculation aids. As a dissolving station, the system is suitable for a large number of process engineering applications, e.g. in the water treatment sector, in waste water treatment and paper manufacture.`
- 设计用途：`The system is designed for the fully automatic batching of polymer solutions.`；`Almost all commercially available polymers can be used. Under the control of Ultromat® systems, concentrations from 0.05 to 1.0 % can be set. The viscosity of the polymer solution produced must not however exceed 1500 mPas.`
- 介质/使用限制：`The system is only designed to produce a polymer solution as a flocculent from powdered polymer or liquid concentrate and with drinking water.`；`Concentrations of greater than 0.5 % can reduce the capacity of the preparation performance.`（本线只取 powdered polymer 干粉模式，不取 liquid concentrate 模式）
- 结构组成：三腔储箱（制备/熟化/储液腔）、干粉投加机/进料斗（可选加料斗与振动器）、润湿锥（wetting cone）、供水管路/减压阀/电磁阀/涡轮流量计、搅拌器、压力/料位传感器、控制柜（PLC S7-1200，可选 PROFIBUS/PROFINET/MODBUS）。
- 运行自动启动危险（第 82 页 15.1）：`Each time mains power is switched on, the stirrers start up without regard to the system status measured`；`Each time mains power is switched on, preparation mode can commence.`；`Therefore keep all covers or inspection openings closed.`；`If it is necessary to work on the system, disconnect the system from the mains and secure it to prevent switching back on.`

## 2. 维护与关键边界原文（第 79–81 页）

- 干粉投加机与润湿装置检查（14.1）：`Inspect the powder feeder regularly during operation to ensure that it is working correctly`；`Check that the powdered polymer is being dosed correctly`；`Check whether the conical wetting area of the wetting cone is completely rinsed over with water and that no powder deposits form`
- 减压阀滤芯清理（14.2）：`You must clean the filter insert no later than when 2/3 of the throughput surface of the screen insert is dirty.`；`To remove the filter insert, you must place the system in [Stop] mode by pressing the [F1] key.`；`Manually close the shut-off valve upstream of the pressure reducer`
- 电磁阀检修断电（14.3）：`The main switch must be set to „0“ and secured against restart before any installation or maintenance work can begin.`；`Fully close the upstream shut-off valve`
- 储箱表面清洗（14.6）：`From time to time clean the surface of the storage tank, as with time, a slippery film can form on it. Always observe the instructions on the safety data sheet for the polymer used.`
- 安全门：手册要求检修前断开主电源并防误合闸、关闭上游截止阀、系统置 [Stop]；检修旋转部件/储箱前关系统并确认搅拌器停止；条目施工应叠加项目现场 LOTO、有限空间、防滑/防坠落和化学品 PPE 安全门，手册自身安全原文不得弱化。

## 3. Fault Messages（手册印刷页 82–86，PDF 第 82–86 页）

- 位置：第 15 章 `Fault Messages`；15.1 `Troubleshooting` 为总则，15.2 `General notes on fault messages` 为显示/确认说明，15.3 `Faults - Cause - Remedy` 为故障—原因—处置表（印刷页 83–86）。
- 表头四列：`Fault message` / `Cause` / `Remedy` / `Stop preparation Stop` / `Stop Extraction blocked`。原文无行号；本摘录按 15.3 表内顺序编号为 `15-r1`–`15-r55`，`15-rN` 为项目编号，不是原厂编号。
- 故障确认总则（15.1）：`The fault message must be acknowledged with the Reset key once the cause of the fault has been eliminated so that the system can restart operation following the fault.`；`Should a problem occur, which is not included in this list or should a listed fault not be remedied by the suggested troubleshooting measures, please contact ProMinent®-ProMaqua®Customer Services to remedy the problem.`
- 传感器误报提示（15.1）：`For every fault analysis it should first be considered that a capacitive proximity sensor or a concentrate flow sensor may possibly be incorrectly signalling a fault (because its sensitivity has been set too high or it is triggering/responding to suddenly changed ambient conditions).`
- 注意：`Stop preparation Stop` = 该故障信息是否停止制备；`Stop Extraction blocked` = 是否阻止/停止取液（下游供液）。两者为故障级状态，不是“原因”的同义词；B 施工不得把状态列当原因写入。

### 3.1 分故障信息汇总（16 个干粉/公共故障信息，55 条原因）

| 序 | Fault message（原文） | 本摘录 cause_key | Stop preparation | Stop Extraction blocked |
|---|---|---|---|---|
| 1 | `Dry feeder is not calibrated` | 15-r1 | YES | NO |
| 2 | `Check dry feeder frequency converter` | 15-r2–15-r3 | YES | NO |
| 3 | `Powder feeder is empty` | 15-r4–15-r6 | YES | NO |
| 4 | `Dry feeder - max. capacity reached` | 15-r7–15-r9 | NO | NO |
| 5 | `Water supply too low` | 15-r10–15-r15 | NO | NO |
| 6 | `Water supply too low. Ultromat stop` | 15-r16–15-r22 | YES | NO |
| 7 | `Wetting cone too full` | 15-r23–15-r26 | YES | NO |
| 8 | `Ultromat storage tank is empty` | 15-r27–15-r29 | NO | YES |
| 9 | `Ultromat reservoir too full` | 15-r30–15-r32 | YES | NO |
| 10 | `Check pressure sensor` | 15-r33–15-r34 | YES | YES |
| 11 | `Stirrer motor protection switch triggered` | 15-r35–15-r38 | YES | NO |
| 12 | `Water low in the redilution unit` | 15-r39–15-r41 | NO | NO |
| 13 | `1F2 fuse activated` | 15-r42–15-r44 | YES | NO |
| 14 | `1F6 fuse activated` | 15-r45–15-r47 | YES | NO |
| 15 | `PROFIBUS®` | 15-r48–15-r51 | YES | NO |
| 16 | `PROFINET®` | 15-r52–15-r55 | YES | NO |

### 3.2 逐条 Cause / Remedy 清单（原文 + 项目翻译）

#### 故障信息 1：`Dry feeder is not calibrated`

- `15-r1`：`Dry feeder not yet calibrated` → `Calibrate the dry feeder`（干粉投加机尚未校准 → 校准干粉投加机）；Stop preparation YES / Extraction NO。

#### 故障信息 2：`Check dry feeder frequency converter`

- `15-r2`：`Frequency converter defective` → `Check frequency converter`（变频器故障 → 检查变频器）；YES / NO。
- `15-r3`：`Frequency converter parametrisation is incorrect` → `Check frequency converter parameters`（变频器参数设置不正确 → 检查变频器参数）；YES / NO。

#### 故障信息 3：`Powder feeder is empty`

- `15-r4`：`Feed hopper is empty` → `Fill the feed hopper`（进料斗空 → 向进料斗加料）；YES / NO。
- `15-r5`：`Digital input defective` → `Check digital input`（数字输入故障 → 检查数字输入）；YES / NO。
- `15-r6`：`Powder sensor defective` → `Check powder sensor`（粉料传感器故障 → 检查粉料传感器）；YES / NO。

#### 故障信息 4：`Dry feeder - max. capacity reached`

- `15-r7`：`Dry feeder calibration is faulty` → `Repeat dry feeder calibration`（干粉投加机校准有误 → 重新校准干粉投加机）；NO / NO。
- `15-r8`：`Water supply too high` → `Reduce water supply`（供水过大 → 减小供水）；NO / NO。
- `15-r9`：`Concentration parameter too high` → `Reduce concentration parameter`（浓度参数过高 → 降低浓度参数）；NO / NO。

#### 故障信息 5：`Water supply too low`

- `15-r10`：`Minimum water supply parameter too high` → `Check minimum water supply parameter`（最小供水参数过高 → 检查最小供水参数）；NO / NO。
- `15-r11`：`Variations in the water supply` → `Check the water supply`（供水波动 → 检查供水）；NO / NO。
- `15-r12`：`Filter bowl blocked` → `Clean the filter bowl`（过滤杯/过滤芯堵塞 → 清洗过滤杯）；NO / NO。
- `15-r13`：`Pressure reducer set incorrectly` → `Set pressure reducer correctly`（减压阀设置不正确 → 正确设置减压阀）；NO / NO。
- `15-r14`：`Water meter defective` → `Check water meter`（水表/流量计故障 → 检查水表）；NO / NO。
- `15-r15`：`Digital input defective` → `Check digital input`（数字输入故障 → 检查数字输入）；NO / NO。

#### 故障信息 6：`Water supply too low. Ultromat stop`

- `15-r16`：`Minimum water supply parameter too high` → `Check minimum water supply parameter`（最小供水参数过高 → 检查最小供水参数）；YES / NO。
- `15-r17`：`Water supply failed` → `Check the water supply`（供水中断/失效 → 检查供水）；YES / NO。
- `15-r18`：`Variations in the water supply` → `Check the water supply`（供水波动 → 检查供水）；YES / NO。
- `15-r19`：`Filter blocked` → `Clean the filter`（过滤器堵塞 → 清洗过滤器）；YES / NO。
- `15-r20`：`Pressure reducer set incorrectly` → `Set pressure reducer correctly`（减压阀设置不正确 → 正确设置减压阀）；YES / NO。
- `15-r21`：`Water meter defective` → `Check water meter`（水表/流量计故障 → 检查水表）；YES / NO。
- `15-r22`：`Digital input defective` → `Check digital input`（数字输入故障 → 检查数字输入）；YES / NO。

#### 故障信息 7：`Wetting cone too full`

- `15-r23`：`Needle valves to the wetting cone not set correctly` → `Adjust the needle valves`（润湿锥针阀设置不正确 → 调整针阀）；YES / NO。
- `15-r24`：`Wetting cone blocked` → `Clean the wetting cone`（润湿锥堵塞 → 清洗润湿锥）；YES / NO。
- `15-r25`：`Sensor defective` → `Check sensors`（传感器故障 → 检查传感器）；YES / NO。
- `15-r26`：`Digital input defective` → `Check digital input`（数字输入故障 → 检查数字输入）；YES / NO。

#### 故障信息 8：`Ultromat storage tank is empty`

- `15-r27`：`Extraction from the Ultromat is too high` → `Reduce extraction`（从 Ultromat 的取液量过大 → 降低取液量）；NO / YES。
- `15-r28`：`Water supply too low` → `Increase water supply`（供水过小 → 增大供水）；NO / YES。
- `15-r29`：`Pressure sensor defective` → `Check pressure sensor`（压力传感器故障 → 检查压力传感器）；NO / YES。

#### 故障信息 9：`Ultromat reservoir too full`

- `15-r30`：`Post-rinse/flush period parameter too high` → `Check post-rinse/flush period parameter`（后冲洗/冲洗时间参数过高 → 检查后冲洗/冲洗时间参数）；YES / NO。
- `15-r31`：`Solenoid valve defective` → `Checking the solenoid valve`（电磁阀故障 → 检查电磁阀）；YES / NO。
- `15-r32`：`Pressure sensor defective` → `Check pressure sensor`（压力传感器故障 → 检查压力传感器）；YES / NO。

#### 故障信息 10：`Check pressure sensor`

- `15-r33`：`Sensor defective` → `Check sensors`（传感器故障 → 检查传感器）；YES / YES。
- `15-r34`：`Analogue input defective` → `Check analogue input`（模拟量输入故障 → 检查模拟量输入）；YES / YES。

#### 故障信息 11：`Stirrer motor protection switch triggered`

- `15-r35`：`Defective motor` → `Check motor`（电机故障 → 检查电机）；YES / NO。
- `15-r36`：`Stirrer sluggish` → `Mechanically check stirrer`（搅拌器转动阻滞 → 对搅拌器做机械检查）；YES / NO。
- `15-r37`：`Motor protection switch set incorrectly` → `Check motor protection switch setting`（电机保护开关设置不正确 → 检查电机保护开关设置）；YES / NO。
- `15-r38`：`Digital input defective` → `Check digital input`（数字输入故障 → 检查数字输入）；YES / NO。

#### 故障信息 12：`Water low in the redilution unit`

- `15-r39`：`Water supply to redilution unit failed` → `Check water supply to redilution unit`（再稀释单元供水失效 → 检查再稀释单元供水）；NO / NO。
- `15-r40`：`Limit switch defective` → `Check limit switch`（限位开关故障 → 检查限位开关）；NO / NO。
- `15-r41`：`Digital input defective` → `Check digital input`（数字输入故障 → 检查数字输入）；NO / NO。

#### 故障信息 13：`1F2 fuse activated`

- `15-r42`：`Short circuit` → `Check for short circuit`（短路 → 检查短路）；YES / NO。
- `15-r43`：`Connected devices defective` → `Check devices`（所接设备故障 → 检查设备）；YES / NO。
- `15-r44`：`Digital input defective` → `Check digital input`（数字输入故障 → 检查数字输入）；YES / NO。

#### 故障信息 14：`1F6 fuse activated`

- `15-r45`：`Short circuit` → `Check for short circuit`（短路 → 检查短路）；YES / NO。
- `15-r46`：`Connected devices defective` → `Check devices`（所接设备故障 → 检查设备）；YES / NO。
- `15-r47`：`Digital input defective` → `Check digital input`（数字输入故障 → 检查数字输入）；YES / NO。

#### 故障信息 15：`PROFIBUS®`

- `15-r48`：`PROFIBUS® faulty` → `Check PROFIBUS®`（PROFIBUS 故障 → 检查 PROFIBUS）；YES / NO。
- `15-r49`：`Cable defective` → `Check cable`（电缆故障 → 检查电缆）；YES / NO。
- `15-r50`：`Plug defective` → `Check plug`（插头故障 → 检查插头）；YES / NO。
- `15-r51`：`Address not correct` → `Check PROFIBUS® parameters`（地址不正确 → 检查 PROFIBUS 参数）；YES / NO。

#### 故障信息 16：`PROFINET®`

- `15-r52`：`PROFINET® faulty` → `Check PROFINET®`（PROFINET 故障 → 检查 PROFINET）；YES / NO。
- `15-r53`：`Cable defective` → `Check cable`（电缆故障 → 检查电缆）；YES / NO。
- `15-r54`：`Plug defective` → `Check plug`（插头故障 → 检查插头）；YES / NO。
- `15-r55`：`IP address and PROFINET® name not allocated` → `Check allocation`（IP 地址与 PROFINET 名称未分配 → 检查分配）；YES / NO。

### 3.3 去重与解释注意点

- 故障信息 5 `Water supply too low`（15-r10–r15，NO/NO）与故障信息 6 `Water supply too low. Ultromat stop`（15-r16–r22，YES/NO）是两条不同故障信息，原因文本有重叠但停机状态不同，`r10`–`r15` 与 `r16`–`r22` 必须保留为独立 cause_key，不得合并或互套。尤其 `15-r12 Filter bowl blocked → Clean the filter bowl` 与 `15-r19 Filter blocked → Clean the filter` 原文不同（过滤杯 vs 过滤器），不得合并。
- 故障信息 3 `Powder feeder is empty`（粉料空）与故障信息 7 `Wetting cone too full`（润湿锥满/堵）不同：前者是进料斗/粉料传感器，后者是润湿锥针阀、润湿锥堵塞、传感器。`15-r24 Wetting cone blocked` 只对应润湿锥堵塞，不写成“粉料空”或“喂料螺旋堵塞”。
- `15-r33 Sensor defective → Check sensors` 与 `15-r29/15-r32 Pressure sensor defective → Check pressure sensor` 原文不同，不得把 `r33` 改写成压力传感器故障。
- 同一原因文本在不同故障信息下重复出现（如 `Digital input defective` 在 r5/r15/r22/r26/r38/r41/r44/r47 多处出现、`Pressure sensor defective` 在 r29/r32 出现、`Short circuit` 在 r42/r45 出现、`Cable defective` 在 r49/r53 出现等），均按所属故障信息保留独立 cause_key，不合并。
- `r23` 是润湿锥针阀设置，`r24` 是润湿锥堵塞，`r25` 是传感器故障，`r26` 是数字输入故障；四者同级并列，不得把“清理润湿锥”写成 `r23/r25/r26` 的统一处置。
- 手册未给出干粉投加机校准偏差允差、变频器参数具体值、湿锥液位高度/针阀开度、过滤杯压差、压力传感器动作值、搅拌电机电流/温度、熔断器额定电流（除外部 32 A）等阈值；不得用其他品牌手册或案例数值补入。
- 故障表中 `Stop preparation Stop` / `Stop Extraction blocked` 的 YES/NO 是停机状态，不是故障原因；B 施工可写入条目 safety/interlock 字段（如系统结构支持），但不得作为 cause 文本。

### 3.4 未建 cause_key 的排除项（仅液相浓缩液模式专有，7 个故障信息 / 16 条原因）

- `Liquid concentrate pump is not calibrated`：`Liquid concentrate pump is not yet calibrated` → `Calibrate the liquid concentrate pump`（1 条）。
- `Check liquid concentrate pump Sigma`：`Pump defective` → `Check pump`（1 条）。
- `Check frequency converter liquid concentrate pump`：`Frequency converter defective`、`Frequency converter parametrisation is incorrect`（2 条）。
- `The liquid concentrate storage tank is empty`：`Storage tank is empty`、`Float switch defective`、`Digital input defective`（3 条）。
- `Check liquid concentrate flow sensor`：`Storage tank is empty`、`The flow sensor is not correctly adjusted`、`Digital input defective`（3 条）。
- `Liquid concentrate pump - max. capacity reached`：`Liquid concentrate pump calibration is faulty`、`Water supply too high`、`Concentration parameter too high`（3 条）。
- `Liquid concentrate pump - min. capacity reached`：`Concentration parameter too low`、`Water supply too low`、`Liquid concentrate pump calibration is faulty`（3 条）。
- 排除理由：上述 7 个故障信息均以液态浓缩液泵/储罐/流量计为对象；本线只建“配置粉料投加机的干粉制备模式”，不建液相浓缩液模式条目，不把其故障原因套到 `15-r1`–`15-r55`。

## 4. 对主审的提示

- 本手册为 2018 年版 ULFa（100 页），比 2009 年 ATF 手册（34 页、无故障表）更完整；改选后建议 line id `powder-dosing-prominent-ulfa`，manual 文件 `references/manuals/powder-dosing-prominent-ulfa.md`。
- 若主审只接受 ATF 机型而非 ULFa，则 ATF 官方手册无故障表，应按红线判“未找到/不适用”，不得把 ULFa 故障表改名为 ATF；建议优先确认 ULFa 是否可作为干粉投加/制备装置首线。
- C 岗已检索同品牌同型号/同系列公开案例：ProMinent Ultromat ULFa 直接故障案例 0 条；新增 1 篇济宁市污水处理厂进口 ATF4000 系列絮凝剂配制设备运行维护案例（跨型号、低置信弱旁证），挂载建议见 `references/cases/jining-wwtp-atf4000-polymer-prep-2011.md` 与施工单 C 区。