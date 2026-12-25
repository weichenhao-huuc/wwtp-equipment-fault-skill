# Sulzer ABS XFP PE1–PE3 安装、运行和维护说明书摘录（英文原文 + 项目中文翻译）

- 文档：Original Instructions — Installation, operation and maintenance instructions — Submersible Sewage Pump Type ABS XFP PE1 - PE3
- 文档号 / 版本：`6005675en 07 01.2026`（页脚；版权 `Copyright © 2026 Sulzer Pump Solutions Ireland Ltd / Sulzer Ltd`）
- 页数：54 页（PDF 页与印刷页一致，Page 1–54）；PDF 元数据 creationDate 2026-01-09
- 语言：英文（Original Instructions；封面注明 `Original Instructions`；§1 说明其他语种为翻译，英文版优先）
- 原文链接（Sulzer 官网英文原版）：https://www.sulzer.com/-/media/files/products/pumps/submersible-pumps/product-information/submersible-heavy-duty-pumps/submersible-sewage-pump-type-abs-xfp/manuals/xfp_pe1_pe3_installation_operating_and_maintenance_instructions.pdf?sc_lang=en
- 官网中文版（同一文档翻译）：https://www.sulzer.com/zh-cn/-/media/files/products/pumps/submersible-pumps/product-information/submersible-heavy-duty-pumps/submersible-sewage-pump-type-abs-xfp/manuals/xfp_pe1_pe3_installation_operating_and_maintenance_instructions.pdf?sc_lang=zh-cn
- 来源性质：Sulzer 官网公开 PDF（原厂 Original Instructions）；另有 Detroit Pump 托管的 2019-02、28 页、60 Hz 旧版副本，仅用于版本对照，本摘录以 Sulzer 官网 2026 英文版为准。本地副本：`C:\Users\31315\AppData\Local\Temp\abs_xfp_pe1_pe3\en_full.pdf`。
- 摘录日期：2026-12-25
- 说明：仅摘录项目引用条文，非全文；中文为项目翻译，不是 Sulzer 官方中文版，仅供检索、追问与条目字段使用。`validate.py` 校验的 `quote` 一律用英文原文。
- 型号区分：本文件只收 **ABS XFP PE1–PE3**（含本手册表 1 内的 XFP-CP 型号 100E-CP、150G-CP）；不含 PE4–PE6、PE7、AFLX、VUPX（各自其他手册）；不与 Sulzer J/JS/J LS 混用。

## 3.1 Hydraulics — 覆盖型号（PDF 第 5 页，Table 1）

> 原文表头：`Submersible sewage pump type ABS XFP:`；分 PE1 / PE2 / PE3，各列再分 50 Hz / 60 Hz。

| PE1 (50 Hz) | PE2 (50 Hz) | PE3 (50 Hz) | PE1 (60 Hz) | PE2 (60 Hz) | PE3 (60 Hz) |
| --- | --- | --- | --- | --- | --- |
| 80C-CB1 | 80E-CB1 | 100G-CB1 | 80C-CB1 | 80E-CB1 | 100G-CB1 |
| 80C-VX | 81E-VX | 100G-VX | 80C-VX | 85E-VX | 101G-CB1 |
| 81C-CB1 | 85E-VX | 101G-CB1 | 81C-VX | 86E-CB2 | 101G-VX |
| 81C-VX | 86E-VX | 101G-VX | 85C-VX | 86E-VX | 150G-CB1 |
| 85C-VX | 100E-CB1 | 105G-CB2 | 100C-CB1 | 100E-CB1 | 150G-CP |
| 86C-CB2 | 100E-VX | 107G-CB2 | 100C-VX | 100E-VX | 155G-CB2 |
| 100C-CB1 | 100E-CP | 150G-CB1 |  | 100E-CP | 200G-CB1 |
| 100C-VX | 105E-VX | 150G-VX |  | 105E-VX | 205G-CB2 |
|  | 150E-CB1 | 150G-CP |  | 150E-CB1 | 206G-CB2 |
|  | 151E-CB2 | 155G-CB2 |  | 151E-CB2 | 105J-CB2 |
|  |  | 200G-CB1 |  |  | 155J-CB2 |
|  |  | 205G-CB2 |  |  | 206J-CB2 |
|  |  | 206G-CB2 |  |  | 255J-CB2 |
|  |  | 105J-CB2 |  |  | 305J-CB2 |
|  |  | 155J-CB2 |  |  |  |
|  |  | 206J-CB2 |  |  |  |
|  |  | 255J-CB2 |  |  |  |
|  |  | 305J-CB2 |  |  |  |

- 计数：PE1 50 Hz 8 个 / 60 Hz 6 个；PE2 50 Hz 10 个 / 60 Hz 10 个；PE3 50 Hz 18 个 / 60 Hz 14 个（按 Table 1 各列逐项）。
- 叶轮/液压代码（§3.3 Table 2，PDF 第 6 页）：`CB = Impeller type: CB = Contrablock; VX = Vortex`；型号中 `CP` 为 Chopper（§3.2：`XFP-CP (Chopper) pumps have been designed for the pumping of heavily contaminated commercial, Industrial, municipal and agricultural wastewater, sewage and sludge, in wet well installations.`）。
- 液压/用途：潜污泵（submersible sewage and wastewater pump），Premium Efficiency 电机；`XFP` 用于清水/污水、含固体和纤维污水、含污泥和高布条污水、工业原水/废水、合流制与雨水系统等；最大输送介质温度 40 °C / 104 °F。`These units must not be used in certain applications e.g. operating within flammable, combustible, chemical, corrosive, or explosive liquids.`（§3.2，PDF 第 5–6 页）
- 材质：本 IOM 未列叶轮/泵壳材质表（不要从 J 系列或 Flygt 推算）；仅 §8 Design features 标 `Stainless steel shaft`（PDF 第 12–13 页），§14.8 标双机械密封、PE3 电机侧附加内唇封（PDF 第 51 页）。

## 防爆 / 使用环境（§6，PDF 第 8–9 页）

- §6.1：`Explosion-proof as standard, in accordance with international standards ATEX 2014/34/EU [Ex II 2G Ex h db IIB T4 Gb], and for 60 Hz US with FM and CSA.`
- §6.1 NOTE：`Ex protection method type "c" (constructional safety) and type “h” (protection by encapsulation and is achieved by liquid immersion of the hydraulic parts when installed and commissioned at the customers site) in accordance with EN ISO 80079-36, EN ISO 80079-37 are used.`
- 铭牌图（§7.1.1 Figure 4，PDF 第 10 页）：PE1/PE2 50 Hz `II 2G Ex h db IIB T4 Gb PTB 10 ATEX 1032 X`；PE3 50 Hz `II 2G Ex h db IIB T4 Gb PTB 10 ATEX 1062 X`。
- §6.2 要点：危险区启停时水力段必须充水（干装）或浸没（湿装）；不得干转；防爆泵必须接热保护；温度监测用双金属温度限制器（或符合 DIN 44082 的 PTC，配经 2014/34/EU 与 FM 3610 认证的释放器）；浮球开关与外部泄漏监测（DI）须本安回路（IEC 60079-11 / FM 3610）。
- §6.4：防爆泵不得在高于铭牌最大 50 Hz 或 60 Hz 的电源频率下运行。
- §6.5：防爆泵湿井安装时，启动和运行期间水力段必须始终完全浸没。
- §6.3：Ex 电机单元不得由用户自行维修；隔爆接合面维修只能按制造商设计规格，不得按 EN 60079-1 表 2/3 或 FM 3615 附录 B/D 数值修复。

## 电气 / 电压 / 电缆（§12，PDF 第 32–39 页）

- §12 接线图（PDF 第 37–39 页）列出的电压/频率：
  - 50 Hz：`D01 = 400 V 3~, DOL`；`D05 = 400 V 3~, YΔ`；`D14 = 230 V 3~, DOL`；`D20 = 230 V 3~, YΔ`；`D07 = 500 V 3~, DOL`；`D08 = 500 V 3~, YΔ`；`D18 = 695 V 3~, DOL`。
  - 60 Hz：`D62 = 230 V 3~, DOL`；`D64 = 380 V 3~, YΔ`；`D66 = 208 V 3~, DOL`；`D67 = 460 V 3~, YΔ`；`D68 = 380 V 3~, DOL`；`D77 = 460 V 3~, DOL`；`D80 = 220 V 3~, DOL`；`D81 = 220 V 3~, YΔ`；`D85 = 600 V 3~, DOL`；`D86 = 460 V 3~, DOL`；`W60 = 230 V 1~`；`W62 = 208 V 1~`。
- 具体电压/频率以单机铭牌为准；§12 明确 `The voltage stated on the nameplate of the pump must correspond to that of the mains.`
- 三相泵须配电机启动与过载保护，过载保护整定为额定电流的 125%：`In addition, the overload protective device that is responsive to the motor current shall be set / adjusted to 125% of the marked rated current.`（PDF 第 32 页）
- §12 要求所有安装经 RCD/ELCB/RCBO 供电（按当地规范）；户外使用电源电缆至少 10 m。
- 单相 PE1 电容（Table 7，PDF 第 33 页）：PE18/4W 启动 180 µF / 运行 50 µF；PE20/6W 180 / 100 µF；PE28/4W 180 / 60 µF；电压均 450 V。

## 安装型式（§11，PDF 第 24–32 页）

- §11 开头：`These pumps are designed for wet well vertical installation on a fixed pedestal or as transportable on a pump stand. The pumps are also suitable for horizontal or vertical dry installation (except XFP 80E-CB1-PE125/2-60 Hz, XFP 81E-VX-PE125/2-60 Hz, XFP 81E-VX-PE80/2-60 Hz, and XFP-CP).`
- 即：① 湿井立式（固定底座/双导杆自动耦合）；② 移动式（pump stand）；③ 干装卧式；④ 干装立式。例外：上述 3 个 60 Hz 型号与全部 XFP-CP 不适用干装。
- §11.3.2（PDF 第 31 页）：`XFP 100G - 305J pumps must not be dry-installed without a cooling jacket. The oil-cooled version of 80C - 151E must be used.`（100G–305J 干装必须带冷却套；80C–151E 必须用油冷版本）
- §11.3.1.2（PDF 第 28 页）：底座导块 M12 螺钉扭矩 `56 Nm`。
- §11.3.4：泵放入池中后蜗壳可能气锁，可晃动/升降泵排气直至无气泡；干装建议经蜗壳钻孔回排气至集水坑。

## 密封监测与温度监测（§12.1–12.2，PDF 第 33–37 页）

- §12.1 标配泄漏传感器 DI：`XFP pumps are supplied as standard with a leakage sensor (DI), to detect and alert to the ingress of water into the motor and seal chambers (PE1 & PE2), motor (PE3, 50 Hz), or motor and inspection chambers (PE3, 60Hz).`
- §12.1 警告：`If the leakage sensor (DI) is activated the unit must be immediately taken out of service. Please contact your Sulzer service center.`（PDF 第 35 页）
- §12.1 需配 Sulzer DI 模块（CA 461 泄漏控制器，110–230 V AC 或 18–36 VDC）；单模块接多传感器时无法区分哪一路报警，建议每路单独 CA 461；最大继电器触点负载 2 A。
- §12.2 温度监测：`XFP motors are fitted with three bimetallic thermal sensors in the stator as standard (One per phase), or as an option with three PTC thermistors (One PTC per phase connected in series).`
  - 双金属：常开式温度开关，`opens at a rated temperature`；本 IOM 未给具体动作温度数值（不得套用 Flygt 的 140 °C）。
  - PTC（Table 8）：1×PTC <250 Ω / 2.5 Vdc；3×PTC 串联 <750 Ω / 7.5 Vdc；须符合 DIN 44082。
  - 双金属最大切换能力 5 A / 250 V；Ex 电机接静态变频器时必须用 PTC，并经 PTB 认证的热敏电阻保护继电器动作。
  - §12.2.2：PTC 不得直接接入控制或动力回路，必须接适用评估器；热监测回路须使电机接触器需手动复位。
- §12.3 VFD：可用于 IEC 60034-25:2022 / NEMA 61800-2:2005；Ex 电机在危险区用 VFD 必须配 PTC；Ex 电机不得高于铭牌 50/60 Hz；最低频率保证蜗壳流速 ≥1 m/s；最高频率不得超电机额定功率。

## 运行限值 / 维护判据（§13–14，PDF 第 39–52 页）

- §13.1：`All pumps of the XFP series have been designed for continuous operation S1 when either submerged or dry-installed.` `The maximum allowable starts per hour is 15, at intervals of 4 minutes.`
- §13.2：从上方看，叶轮**顺时针**转向为正确；启动反作用力为逆时针；反转时在控制柜交换电源两相并复检。
- §14.1 Table 11/12（PDF 第 41–42 页）：泄漏传感器电阻 `must be >100KOhm`；定子绝缘电阻相对相、相对地 `should not be less than 5MOhm`（测试仪 max 1000 V）；叶轮/底板间隙最佳 max 0.2 mm；第一年检查油/冷却液、机械密封、O 形圈、密封环、热传感器、液位控制等；每年详细检查水力部件和间隙。
- §14.6 Table 15（PDF 第 48–49 页）油/冷却液量：
  - PE1：无冷却套，润滑油 0.43 L（白矿物油 VG8–VG10）；无冷却液。
  - PE2：无冷却套，润滑油 0.68 L（白矿物油 VG8–VG10）；无冷却液。
  - PE3：无冷却套，密封腔 8.0 L（PE250/6 为 4.0 L；大电机组标 `XFP-G: 8.0`、`XFP-J: 4.0`）；检查腔 0.40 L（小组）/0.42 L（大组）；带冷却套时检查腔（油）0.40/0.42 L，冷却腔水+丙二醇 16.5 L（小组）/18.0 L（大组）；PE3 润滑油为 `hydraulic oil VG32 HLP-D`，冷却液 `70% water/30% glycol`。
  - 容积比：`86% oil or water/propylene glycol: 14% air`。
  - 极端环境低于 −15 °C 时须排空冷却液（§14.5，PDF 第 47 页）；正常运行时冷却液温度可达 60 °C。
- §14.7：叶轮/底板间隙出厂预调，最佳 max 0.2 mm；磨损后松开 3 个底板固定螺钉，旋转底板 45°至第二对准位，均匀拧紧固定螺钉直至手转叶轮轻擦底板，再锁紧调整螺钉（max 33 Nm）。
- §14.8：轴承为终身润滑球轴承；PE3 上轴承为脂润滑圆柱滚子轴承；轴封为双机械密封；PE3 电机侧另有内唇封；拆卸后轴承/密封不得复用，须在授权车间用 Sulzer 原厂件更换。
- §14.10：操作员只能按控制柜外部过载复位按钮/MCB 试复位；若再次跳闸须联系合格服务商；维修人员拆底板清杂物，检查叶轮/底板冲击与磨损，复装配前盘车自由、复测并调整间隙。

## 15. Troubleshooting guide（PDF 第 53 页，Table 16）

> 原文表头：`Fault | Cause | Fix`；共 4 个故障组、12 条原因行。`1) Pump must be taken to approved workshop.`

| Fault（故障组） | Cause（原因，原文） | Fix（处理，原文） |
| --- | --- | --- |
| Pump does not run | Leakage sensor shutdown | Check for loose or damaged oil plug, or locate and replace faulty mechanical seal / damaged o-rings. Change oil.1) |
| Pump does not run | Air lock in volute | Shake or raise and lower the pump repeatedly until resulting air bubbles no longer appear at surface level. |
| Pump does not run | Level control override | Check for float switch that is faulty or tangled and held in OFF position in sump. |
| Pump does not run | Impeller jammed. | Inspect and remove jammed object. Check gap between impeller and bottom plate and adjust if necessary. |
| Pump does not run | Gate valve closed, non-return valve blocked. | Open gate valve, clean blockage from non-return valve. |
| Pump switching on/off intermittently | Temperature sensor shutdown. | Motor will restart automatically when pump cools down. Check thermal relay settings in control panel. Check for impeller blockage. If none of above, a service inspection is required.1) |
| Low head or flow | Wrong direction of rotation. | Change rotation by interchanging two phases of the power supply cable. |
| Low head or flow | Gap too wide between impeller and bottom plate | Reduce gap. |
| Low head or flow | Gate valve partially open. | Open valve fully. |
| Excessive noise or vibration | Defective bearing. | Replace bearing.1) |
| Excessive noise or vibration | Clogged impeller. | Clear the pump blockage to remove and clean hydraulics. |
| Excessive noise or vibration | Wrong direction of rotation. | Change rotation by interchanging two phases of the power supply cable. |

- 备注：`Wrong direction of rotation.` 在 Low head or flow 和 Excessive noise or vibration 两组各出现一次，保留两行、分别给 cause_key（15-r7 / 15-r12）；如 B 要合并成一条原因，须在条目中注明两处行号，不丢原表行。
- 本表没有“绕组绝缘低”“相电流不稳”“电压降”“过载保护故障”等 Flygt 表中原因；不得从 Flygt 3231/3306 或 Sulzer J 推算补入。

## 项目中文翻译对照（仅辅助，不是官方译文）

- 15-r1 泵不启动——泄漏传感器动作：检查油塞松动/损坏，或查找并更换失效的机械密封/损坏的 O 形圈；换油。1)
- 15-r2 泵不启动——蜗壳气锁：反复摇晃或升降泵，直到液面不再出现气泡。
- 15-r3 泵不启动——液位控制强制运行：检查浮球开关是否故障、缠绕或被卡在 OFF 位。
- 15-r4 泵不启动——叶轮卡死：检查并清除卡阻物；检查叶轮与底板间隙，必要时调整。
- 15-r5 泵不启动——闸阀关闭、止回阀堵塞：打开闸阀，清除止回阀堵塞。
- 15-r6 泵间歇启停——温度传感器动作：泵冷却后自动重启；检查控制柜热继电器整定；检查叶轮堵塞；若均无则需检修。1)
- 15-r7 扬程/流量低——转向错误：交换电源两相。
- 15-r8 扬程/流量低——叶轮与底板间隙过大：减小间隙。
- 15-r9 扬程/流量低——闸阀半开：全开阀。
- 15-r10 噪声/振动过大——轴承损坏：更换轴承。1)
- 15-r11 噪声/振动过大——叶轮堵塞：清堵并清理水力部件。
- 15-r12 噪声/振动过大——转向错误：交换电源两相。