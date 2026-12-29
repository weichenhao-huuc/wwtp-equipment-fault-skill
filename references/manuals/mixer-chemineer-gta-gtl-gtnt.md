# Chemineer GTA / GTL / GTNT 涡轮搅拌机 IOM 摘录

- 文档名：GTA/GTL/GTNT Turbine Agitators — Installation, Operation Maintenance Manual
- 厂家：Chemineer, Inc.（NOV）；P.O. Box 1123, Dayton, Ohio 45401
- 文档号 / 版本：Manual 416.01；IOM Manual, Chemineer Inc., February 2004；© Chemineer, Inc. 2004
- 来源 URL：https://www.nov.com/-/media/nov/files/products/caps/fluid-motion-solutions/iom-manuals/manual-41601-gta-gtl-gtnt-style-agitators.pdf
- 来源性质：NOV 官网直链厂家原版 PDF；语言：英文
- 页数：PDF 69 页；封面 + 印刷页 i–iv + 印刷页 1–63 + 封底（PDF 页码与印刷页码相差 5；PDF p55 = 印刷 p50）
- 覆盖设备：GTA Style Agitator、GTL Style Agitator、GTNT Style Agitator 顶入式立式涡轮搅拌机，安装在容器顶封头的 ANSI 法兰、接管或垫板上；具体齿轮箱、电机、叶轮、轴长、密封、法兰尺寸按铭牌/总装图/订货资料
- 说明：**仅摘录引用条文，非全文**；英文原文照录。

## A2 TROUBLE-SHOOTING TABLE 13（印刷 p50 / PDF p55；OPERATION 章）

原表三列：OBSERVATION | POSSIBLE CAUSE | ACTION。共 3 个现象、12 条可能原因；按原表顺序记 `50-r1`–`50-r12`。

| cause_key | OBSERVATION / POSSIBLE CAUSE / ACTION（原文） |
|---|---|
| 50-r1 | **Noisy Operation** / Worn or damaged parts / Check bearings and gears for excessive wear. Replace worn parts. Try to find cause of wear. Check for water and/or abrasives in oil, overload, incorrect rotation, excessive shock, etc. |
| 50-r2 | **Noisy Operation** / Overloading / Overloading can cause excessive separation of gear teeth and loud operation. Check process fluid (specific gravity and viscosity) vs. design conditions. Check agitator speed and impeller diameter against unit assembly drawing information. |
| 50-r3 | **Noisy Operation** / Worn or improperly installed flexible couplings / Couplings can generate noise which seems to emanate from gear drive. Check for worn parts. |
| 50-r4 | **Noisy Operation** / Structural vibration and sound amplification / Steel mounting structures often amplify small amounts of normal noise into excessive noise. This can be corrected by adding stiffness or sound deadening material to the structure. |
| 50-r5 | **Abnormal Heating** / Incorrect Oil / Review Lubrication section of manual. Replace with proper oil. |
| 50-r6 | **Abnormal Heating** / Unusual ambient / Units installed in a hot area of a plant where air flow is restricted can overheat. Remove obstruction and if necessary force circulate air. |
| 50-r7 | **Abnormal Heating** / Improper oil level / Add or remove oil. |
| 50-r8 | **Abnormal Heating** / Cleanliness / Remove dirt and/or product buildup from motor/gear drive. |
| 50-r9 | **Leaking** / Worn oil seals / Replace defective seals. |
| 50-r10 | **Leaking** / Plugged breather / Clean or replace breather. |
| 50-r11 | **Leaking** / Oil in Drywell / Remove pipe plug [263] and drain drywell. Grease the bearing and replace pipe plug. |
| 50-r12 | **Leaking** / Worn Packing / Replace packing. |

### 条目拆分口径

- Noisy Operation：50-r1、50-r2、50-r3、50-r4 → 1 条条目 / 4 原因
- Abnormal Heating：50-r5、50-r6、50-r7、50-r8 → 1 条条目 / 4 原因
- Leaking：50-r9、50-r10、50-r11、50-r12 → 1 条条目 / 4 原因
- 每个现象条目本地 cause id 为 c1–c4，`cause_key` 保留 50-r1–50-r12；跨条目不合并。

## A3 与现有 mixer-hengfengtai 的差异、阈值、结构与疑点

### 1. 与恒丰泰顶入式立式搅拌装置（mixer-hengfengtai）边界

- 恒丰泰为按合同定制、图 1 典型结构的顶入式立式搅拌装置，手册无编号系列/型号表；Chemineer GTA/GTL/GTNT 为 Chemineer Manual 416.01 明确的三 Style 顶入式涡轮搅拌机（ANSI 法兰/接管/垫板安装），有独立故障表 Table 13，不得互套故障、油量、扭矩、密封型式或维护周期。
- 本系列只收 GTA / GTL / GTNT；不并入 Chemineer GTD/GTP、GTN/GTNC/GTNS、HTD/HTP、DT、XPress 便携式、侧入/底入/卧式/皮带驱动搅拌机、KSB Amaprop/Amamix、ABS RW、框式/耙式/锚式、加药泵/计量泵、刮泥机、螺旋输送机、表面曝气机、鼓风机或独立控制柜/电机内部件。

### 2. 结构、密封与关键数值（只按原文引用，不作通用报警/停机阈值）

- 安装：安装在容器顶封头的 ANSI 法兰、接管或垫板上；叶轮样式包括 P-4、HE-3、S-4、SC-3、Maxflo W 等，具体以总装图/订货资料为准；不得擅自改电机功率/转速、轴长、叶轮直径/叶片宽度。
- 齿轮驱动（印刷 p49）：正常运行表面温度约 125–175°F（52–80°C），表面不应超过 190°F（88°C）；超过时应检查异常环境、通风或异常工况。该数值是安装/运行检查提示，不是报警或停机整定值。
- 轴封（印刷 p49）：GTA 为六圈（six ring）填料函，自润滑填料，适用 100 psig（689 kPa）/400°F（204°C）；启动时每次拧紧六角调整螺母一个平面，间隔 15 分钟让填料就位，重复至达到所需泄漏量；不要过度压紧，过度压紧会加速填料磨损并划伤轴。GTNT 为分体式机械密封，最大工作限值 150 psig（1034 kPa）/250°F（121°C）/155 RPM。
- 中间轴承（印刷 p56）：支架式/三脚式 steady bearing 必须有足够浸没；手册警告 `Do not operate the agitator without the steady bearing being submerged.`；衬套/磨损套建议更换值（Table 14）按轴径 ≤3"（76.2 mm）或 >3" 给出，磨损套 0.040"/1 mm 或 0.060"/1.5 mm、衬套 0.120"/3 mm 或 0.180"/4.5 mm；成套更换。
- 维护安全（印刷 p56）：`Lock out and disconnect all power to the gear drive motor, any optional devices and depressurize vessel before servicing this equipment.`
- 润滑（印刷 p37–46）：电机轴承脂按 12 个月（清洁干燥）或 6 个月（重载/粉尘）；齿轮油首次运行一周/100 h 后更换，之后每 6 个月或 2500 h；具体油品/油量按 Table 9–12 与随机资料，不套其他品牌。
- 无传感器/PLC 故障代码、无油温/振动/电流报警整定值；Table 13 的 ACTION 未给检查限值，均不编造。

### 3. 疑点与未给项

- 任务单预读“正文页码 i–iv + 1–58”与本次逐页核对不符：PDF p55 页脚为 Page 50，PDF p64 页脚为 Page 59，PDF p68 为 Page 63，PDF p69 为封底；本摘录按实际 69 PDF 页、印刷页 i–iv + 1–63 + 封底登记，故障表仍按印刷 p50 记 `50-rN`。
- 手册未给具体型号表、齿轮箱型号/速比、电机功率/电压/频率、轴长/叶轮直径范围、法兰/接管尺寸、油品具体牌号与油量（除表格索引外未逐项摘录），均按铭牌/总装图/订货资料，不推算。
- Table 13 的 Leaking 项下 `Oil in Drywell` 的 ACTION 明确写 `Remove pipe plug [263] and drain drywell. Grease the bearing and replace pipe plug.`；[263] 为零件号，不改成尺寸或扭矩。
- 印刷 p50 表头与三列文字清晰；未见 Table 13 修订页/补充页。

## A4 改动文件

- 新增 `references/manuals/mixer-chemineer-gta-gtl-gtnt.md`
- 共享施工单 A 区：`C:\Users\31315\Doubao\chats\2026-12-24\new-chat-3\子agent交接\共享施工单-内容扩充92-搅拌机第二系列.md`
- 未改动 `references/cases/`、`faults/`、`catalog.yaml`、`tests/`、`README.md`、`SKILL.md`、`docs/`（留待主审整合）。
