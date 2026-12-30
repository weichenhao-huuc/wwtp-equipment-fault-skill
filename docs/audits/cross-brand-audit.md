# 跨品牌/跨类案例全库复核（2026-12-28）

> **2026-12-29 证据可套用性审计整改说明**：本轮已完成 P0 撤挂 64 条“不可套用”挂载、P1 高频案例收敛（去掉 326 条 audit 基线内挂载，涉及 128 条故障条目）并合并 6 组 7 篇同源重复案例、P2 为保留挂载的 `note` 补齐审计边界与跨品牌 A/B/C 分级。当前全库统计以 `docs/STATUS.md` 为单一真源（截至任务 117 最终审计：**394 篇案例，已引用 338 / 未挂载 56，共 1049 次引用**）；本表及其中“N 次引用”是 2026-12-28 历史复核记录，未逐行重算。整改明细与 6 组旧→新案例 ID 映射见 [`evidence-usability-audit-2026-12-29.md`](evidence-usability-audit-2026-12-29.md)，变更记录见 `CHANGELOG.md`。
>
> 旧→新 case_id 映射：`anqing-shouchuang-sludge-pump-air-entrainment-2022`、`flygt-3127-anqing-low-level-air-2022` → `anqing-sludge-pump-2022`；`hua-dong-wwtp-2019` → `jin-gong-jgr125-2021`；`yu-ming-2012` → `fsr-panzhihua-qt3l64wc-2012`；`zhou-zhaoju-pipe-noise-2000` → `bkw-shandong-wwtp-noise-2000`；`urumqi-petrochemical-decanter-bearing-2021` → `zhikai-urumqi-ptadiff-temperature-2021`；`luohe-shabei-coarse-screen-jam-2025` → `luohe-shanan-aeration-motor-overheat-2025`。下表历史行中的旧 case ID 不再单独存在，引用时按此映射归并。

本表复核 `references/faults/*.yaml` 中全部带“跨品牌/跨型号/跨系列/跨设备/跨行业/跨场景/跨泵型/跨结构/跨机型/跨阀门/跨类别/跨类型”等标记的案例引用，共复核 **216 个去重案例、917 次跨品牌/跨类引用**（A 级 119 个/639 次、B 级 77 个/221 次、C 级 25 个/57 次；第 67 次新增 0 个跨类案例、复用 18 篇既有跨类案例 25 次：A 级 13 次、B 级 9 次、C 级 3 次（Flygt 3153，15 条原零原因覆盖 13 条，剩 trip c7、wont-stop c3 两条零结果；同为 Flygt 3153 系列的 Tahsis 3153.095 挂 trip c3，其余均不计 3153 型号级覆盖；同型号 Riverside 缺运行现象，只作未挂载边界）；第 68 次新增 0 篇，复用 17 篇既有跨类案例共 23 次：A 级 12 次、B 级 8 次、C 级 3 次（Flygt 3171，15 条原零原因覆盖 13 条，剩 trip c7、wont-stop c3 两条零结果；均不套数值、不计型号级覆盖）；第 65/66 次新增 3 个跨类案例、复用 16 篇既有案例，共 42 次引用：A 级 23 次、B 级 12 次、C 级 7 次；第 64 次新增 0 篇，复用 5 篇既有案例各 1 次：A 级 2 次 `sdblower-safety-valve-2021`、`tangxia-wwtp-aeration-retrofit-2022`；B 级 2 次 `bkw-changyuanxing-belt-slip-2021`、`bkw-wulongkou-ventilation-retrofit`；C 级 1 次 `shijiazhuang-gxq-wwtp-pipe-leak`；第 63 次新增 0 篇，复用 8 篇既有案例各 1 次：A 级 `rose-creek-voltage-imbalance-2016`、`huang-gang-2025`；B 级 `wuhan-zoo-float-switch-failure-2026`、`shenyang-xinwuai-pump-station-closed-gate-2017`、`sheboygan-indiana-lift-station-check-valve-2009`、`taiyuan-fendong-check-valve-reverse-2025`；C 级 `yuanling-waterworks-phase-reversal-2023`、`rexa-s03-xiajiagang-thermal-relay-2011`；第 61 次新增 1 个 C 级跨行业/跨泵型弱旁证 `rexa-s03-xiajiagang-thermal-relay-2011`，1 次引用；第 61 次复用 B 级 `shenyang-xinwuai-pump-station-closed-gate-2017` 1 次、`taiyuan-fendong-check-valve-reverse-2025` 2 次、`ganquanpu-industrial-park-sludge-pump-head-2016` 1 次、`baijiacheng-basement-pump-noise-2012` 1 次；第 62 次新增 0 篇，复用 A 级 `luoyang-drainage-qw-pump-faults` 5 次、A 级 `wang-youjun` 1 次、B 级 `anqing-sludge-pump-2022` 1 次、B 级 `hebei-flood-pump-voltage-drop-2017` 1 次、C 级 `yuanling-waterworks-phase-reversal-2023` 1 次；第 55 次新增 1 个 B 级跨品牌弱旁证 `ksb-krt-yandong-wwtp-internal-wear-overcurrent-2021`，1 次引用；复用 A 级 `luoyang-drainage-qw-pump-faults` 5 次（KSB Amarex KRT low-flow c2/c7、noise c8、overcurrent c5/c6，其中 overcurrent c6 为接线腔端子绝缘短路严格弱旁证）、A 级 `wang-youjun` 2 次（KSB Amarex KRT low-flow c5/8-r9 与 no-liquid c3/8-r9；该案另含既有 Sulzer J low-flow c1/c5 2 次引用，一并补录进本表，共 4 次）；第 56 次新增 1 个 B 级跨品牌/跨行业弱旁证 `jingong-jsme-roots-base-vibration-2024`，1 次引用；第 53 次新增 1 个 B 级跨品牌弱旁证 `netzsch-nemo-coating-wwtp-rotor-stator-wear-2018`，共 2 次引用；第 54 次新增 6 个 B 级跨品牌/跨行业弱旁证 `zhikai-jinzhou-lw355-soft-joint-2011`、`zhikai-lianyungang-lw760-bearing-noise-2021`、`zhikai-jianghan-lw450-clearance-vibration-2017`、`zhikai-chinalco-lw530-separation-2009`、`zhikai-shenhua-lw760-differential-2021`、`zhikai-urumqi-ptadiff-temperature-2021`，共 6 次引用；第 52 次新增 5 个跨品牌弱旁证 `fsr-daqing-jas145-cooling-2010`、`fsr-tongxiang-guoyuanqiao-2007`、`fsr-panzhihua-qt3l64wc-2012`（A，2 次引用）、`fsr-chifeng-wl32-gear-2004`、`fsr-tancheng-d60-backflow-2000`（B）并复用 4 篇既有案例 `liang-duo-lan-2009`、`kang-ning-2016`、`zhongtian-wwtp-2026`（A）、`jingong-nitrogen-test-2018`（B），共 10 次引用（FSR impact c1、overheat c3/c4/c5、shaft-impeller c2/c3、vibration c1/c4/c5）；第 51 次新增 3 个跨品牌 B 级弱旁证 `bkw-changyuanxing-belt-slip-2021`、`bkw-shandong-wwtp-noise-2000`、`bkw-wulongkou-ventilation-retrofit` 并复用 6 篇既有案例 `shijiazhuang-gxq-wwtp-pipe-leak`（C）、`sdblower-safety-valve-2021`、`yu-ming-2012`、`liang-duo-lan-2009`、`xu-jia-jian-2001`、`fushilan-gearbox-joint-2022`（A），共 9 次引用（BKW noise c1/c5/c9、oil-leak c2、low-flow c1/c2）；第 50 次新增 1 个同厂跨系列弱旁证 `jingong-nitrogen-test-2018`，1 次引用（JGR noise c10/9-r13）；第 49 次新增 2 个跨品牌弱旁证 `shanghai-xinghuo-centrifuge-solenoid-leak`、`jiaqing-feed-pump-motor-oil-leak-2022` 并复用 3 篇既有案例 `han-chuan-2025`、`taihe-wwtp-pump-coupling-loose-2025`、`hardenberg-de-aak-pump-vibration-2020`，共 5 次引用；第 48 次新增 1 个跨品牌弱旁证 `tangshan-runtao-blower-bearing-2025` 并复用 3 篇既有案例 `yu-ming-2012`、`zhou-zhaoju-pipe-noise-2000`、`shijiazhuang-gxq-wwtp-pipe-leak`，共 4 次引用；第 46/47 次新增 2 个跨品牌弱旁证 `daliuta-wwtp-lw350-centrifuge-debug-2022`、`hebei-shenghua-lw720a-pvc-overload-2009` 并新增 3 次既有案例引用 `ca-carbonate-paper-machine-screw-pump-hardening-seal-2021`、`huangbeng-shaanxi-reverse-wiring-2022`、`changqing-drilling-lw600-centrifuge-faults-2018`，共 5 次引用；第 45 次新增 1 个跨品牌弱旁证 `baijiacheng-basement-pump-noise-2012` 并复用 8 篇既有案例，其中 `huangbeng-shaanxi-reverse-wiring-2022` 首次进入本表，共 9 次引用；另新增 1 篇未挂载边界案例 `zhuhai-xinqing-lift-pump-overheat-2020` 不在本表；第 44 次新增 8 个跨品牌弱旁证、5 次既有案例复用，共 13 次引用；第 42 次新增 2 个跨品牌弱旁证、2 次引用；第 43 次复用 8 个既有跨品牌案例新增 23 次引用、0 个新案例；第 41 次新增 2 次引用、2 个新案例；第 38 次新增 2 次引用、2 个新案例；第 39 次新增 14 次引用、6 个新案例；第 37 次新增 25 次引用、6 个新案例；第 36 次新增 21 次引用、5 个新案例；第 34 次新增 27 次引用、6 个案例；其中 `kaopu-bkw-2026`、`liu-xiangbin-wwtp-grating`、`sohu-blower-reverse-2019` 共 6 次引用备注未写“跨”字，但按实际品牌/型号差异仍属跨类）。复核口径按“同功能、同结构、同机理”的原则分三级： 第 69/70 次主审整合后全库 1012 次案例引用、235 篇去重案例；本轮新增阀门 21 条原因无案例引用，WLS 仅复用既有 `lv-wei-shaftless-screw-idle-wear-2007` 挂 5-r24 1 次（跨品牌无型号弱旁证，仅机理旁证、不套数值、不计型号级覆盖），2 篇新添输送机案例未挂载、不入本表。

- **A 级（同功能同结构同类型，可跨品牌借用）**：如不同厂家同类型潜污泵、同类型罗茨鼓风机、同类型板框压滤机、同类型卧螺离心机；可借用故障机理、排查思路与处置经验，但不套型号级参数/阈值/备件。
- **B 级（同大类但结构/泵型/机型有差异，仅作参考）**：如潜水轴流泵→潜污泵、周边传动刮泥机→中心传动刮泥机、快开压滤机→板框压滤机；不能直接照搬结构、型号或数值。
- **C 级（跨设备/跨泵型，仅通用机理低置信线索）**：如曝气设备电机→格栅、无轴螺旋输送器→转鼓格栅、螺杆泵→离心潜污泵；不能当作同型号或同结构案例。

**统计**：A 级 119 个案例（639 次引用）、B 级 77 个案例（221 次引用）、C 级 25 个案例（57 次引用）；第 67 次新增 0 个跨类案例，复用 18 篇既有跨类案例 25 次（A 级 13 次、B 9 次、C 3 次）；第 68 次新增 0 个跨类案例，复用 17 篇既有跨类案例 23 次（A 级 12 次、B 8 次、C 3 次）；`terneuzen-wwtp-pcp-backpressure` 对螺杆泵按 A 级、对潜污泵按 C 级分别计入引用次数；`kelamayi-petrochemical-filter-press-2012` 对板框压滤机按 A 级、对叠螺式污泥脱水机按 C 级分别计入引用次数；`huangbeng-shaanxi-reverse-wiring-2022` 对切割型潜水排污泵按 C 级、对螺杆泵按 A 级分别计入；`han-chuan-2025`、`taihe-wwtp-pump-coupling-loose-2025`、`hardenberg-de-aak-pump-vibration-2020` 对各自原设备类型按原等级、对 MDS410 叠螺式污泥脱水机按 C 级分别计入。

> 说明：本表是文档/设备类型层面的复核，不是物理实验；同一案例对螺杆泵条目为 A、对潜污泵条目为 C（`terneuzen-wwtp-pcp-backpressure`）。

## 全量清单

| 案例 ID | 目标设备 | 等级 | 复核结论/理由 |
|---|---|---|---|
| `anqing-erchang-screw-pump-wear-2025` | 螺杆泵（污泥/加药输送） | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `anqing-no3-waterworks-pac-2025` | 隔膜计量泵 | B | PAC 加药泵原文未写泵型；与隔膜计量泵同属加药泵，结构未确认，按 B 级参考 |
| `anqing-shouchuang-sludge-pump-air-entrainment-2022` | 切割型潜水排污泵、潜水排污泵 | B | 剩余污泥泵泵型/是否潜水未写明，同属泵类；不能确认同结构，按 B 级参考；第 65 次复用 1 次（Flygt 3102 low-flow c7 低液位夹气），现共 9 次引用；第 68 次复用 1 次（Flygt 3171 low-flow c7 低液位夹气→出泥量小；只引原始文件，未引同源重复 `flygt-3127-anqing-low-level-air-2022`）；第 67 次复用 1 次（Flygt 3153 low-flow c7 低液位夹气→出泥量小；仍只引原始文件，未引同源重复 `flygt-3127-anqing-low-level-air-2022`） |
| `anqing-sludge-pump-2022` | 潜水排污泵 | B | 剩余污泥泵泵型/是否潜水未写明，同属泵类；不能确认同结构，按 B 级参考；第 62 次复用 1 次（CNP WQ low-flow c5/44-r5，液位偏低进水管夹气→进水量不足），与既有 pressure-fluctuation c1 同事件跨条目双挂 |
| `baimiao-waterworks-2026` | 带式压滤机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `baode-coal-prep-andritz-filter-press-2016` | 板框压滤机 | B | 隔膜板框压滤机与普通板框压滤机压榨结构有差异，按 B 级参考 |
| `beijing-no9-waterworks-weir-2019` | 卧螺离心机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `beikouquan-oilfield-sludge-decanter-2021` | 卧螺离心机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `benxi-cold-rolling-filter-press-2013` | 板框压滤机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `bestech-grease-level-2026` | 切割型潜水排污泵、潜水排污泵 | B | 液位计/浮球开关属泵站辅助仪表，非泵本体故障，按 B 级参考 |
| `bkw-changyuanxing-belt-slip-2021` | 罗茨鼓风机 | B | 济南长源兴客户 WSR175/55kW 罗茨风机（非百事德 BKW、匿名）刺耳声+三角带 1 小时内断，客户先否认过松/过紧，厂商看视频判断皮带打滑、调整张紧后回访称消除；客户口径与厂商判断矛盾、无张力/打滑实测，按 B 级弱旁证处理；不套数值、不计型号级覆盖；2 次引用（BKW noise c1/7-r4；BK noise c1/7-r4） |
| `bkw-shandong-wwtp-noise-2000` | 罗茨鼓风机 | B | 山东某污水厂 9 台 RV73.5L2G（非 BKW）隔声罩气流短路/散热差→关门跳闸、噪声 118.8 dB(A)，改造进风并加折板消声器/排气扇后夏季可关门、噪声降至 106.8/85.5 dB(A)；换气不足+综合降噪措施，原文未给温度读数；不套数值、不计型号级覆盖；1 次引用（BKW noise c9/7-r12） |
| `bkw-wulongkou-ventilation-retrofit` | 罗茨鼓风机 | B | 郑州五龙口污水厂 3 台罗茨鼓风机（品牌型号未写）进风面积小、隔音罩无封闭抽风散热系统→高温报警/噪声大/夏季无法正常运行，扩大进风+排热筒+通风改造后称环境改善；未署名/无日期、无温度或噪声实测；不套数值、不计型号级覆盖；2 次引用（BKW noise c9/7-r12；BK noise c9/7-r12） |
| `caledonia-flygt-2026` | 潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值；9 次引用（Flygt 3069/3085/3102/3127/3153/3171/3202/3301 no-start c1 及 EBARA DL W/C no-start c11） |
| `cayuga-heights-wwtp-pump-noise-2025` | 切割型潜水排污泵 | B | Cayuga Heights 污水厂 Allis-Chalmers 干式端吸泵/后期 Wilo-Rexa Norm 干式泵与潜水切割泵安装/泵体结构不同，仅“叶轮磨损+需高转速→噪声大、降速后噪声下降”参考；原文未直写不允许工况点，B 级 |
| `chen-lin-qiong-2018` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `cross-irondequoit-wwtp-vibration-2006` | 潜水排污泵 | B | WEFTEC 2006 会议论文，Cross-Irondequoit 泵站 4 台 800 hp 干坑长轴泵（原文未写品牌型号），泵基础/电机支承不当致振动，改造结构底座与电机独立支承后消除；跨品牌/跨结构，仅“与具体设备/基础安装有关的振动”参考，不套 790 rpm/0.3 mils 数值；3 次引用（KSB vibration-noise 8-r11、EBARA noise c4、Grundfos noise c8） |
| `daqing-acrylic-filter-press-hydraulic-2006` | 板框压滤机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `eastman-belt-filter-2000` | 带式压滤机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `englewood-mclellan-pump-noise-2021` | 切割型潜水排污泵、潜水排污泵 | C | 供水立式涡轮泵与潜污泵跨泵型/跨介质，仅“偏离工况点→振动/汽蚀/叶轮受损”通用机理；同案在 10-r27、10-r32 及第 37 次 Grundfos noise c3/c6/c7 共引用 5 次，C 级低置信 |
| `fotang-wwtp-sludge-pump-dry-run-2020` | 螺杆泵（污泥/加药输送） | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `fushilan-gearbox-joint-2022` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `fsr-chifeng-wl32-gear-2004` | 罗茨鼓风机 | B | 赤峰华源毛业粗染厂 WL32 两叶罗茨风机（非丰源 FSR 三叶）维修实践总结、非单起事故记录；两叶轮碰撞/运转叶轮撞击声，原因为间隙 δ2 偏小或齿轮位置变化，外拨主动齿轮加垫圈后恢复；两叶结构不同按 B 级；不套 16 mm 等数值、不计型号级覆盖；1 次引用（FSR impact c1/8-r13） |
| `fsr-daqing-jas145-cooling-2010` | 罗茨鼓风机 | A | 大庆石化水气厂 8 台长沙鼓风机厂 JAS-145 三叶罗茨风机（非 FSR）：原设计无冷却水（升压 68.6 kPa>49 kPa 应加水冷），主/副油箱与壳体温度超高，排除油量/轴承后确认油箱散热与壳体传热不足，加水冷后主/副油箱由 80～110 ℃降至 19～39 ℃；同功能同结构三叶罗茨按 A 级；不套温度/流量数值、不计型号级覆盖；1 次引用（FSR overheat c4/8-r11） |
| `fsr-panzhihua-qt3l64wc-2012` | 罗茨鼓风机 | A | 攀枝花钢钒 4 台 QT3L64WC 三叶罗茨风机（非 FSR）：同步齿轮损坏、轮齿脱落 13 个，轮齿材质/热处理不当致磨损变形、传动间隙变化，较小角位移引起叶轮较大线位移→叶轮摩擦碰撞脆裂；自投运振动大（28 mm/s），更换 4 台低转速整机后 5 mm/s。同功能同结构三叶罗茨按 A 级；振动 c4 因果未单独隔离（多因并存、仅伴随证据），与 shaft-impeller c3 为不同条目/现象双挂、非机械复制；不套数值、不计型号级覆盖；2 次引用（FSR shaft-impeller c3/8-r22、vibration c4/8-r29） |
| `fsr-tancheng-d60-backflow-2000` | 罗茨鼓风机 | B | 山东郯化化肥分厂脱硫系统 D60/L94WD 两叶造气罗茨风机（非 FSR、非水处理）：出口压力超 49 kPa，单台/单线路跳闸后其他机组高压气体倒流、反转扭矩大→风叶打碎；止回阀因硫/煤焦油结焦失效，1998 年 8 台出口全部加装自制止回阀后未再发生；两叶结构+介质不同按 B 级；不套 49 kPa 等数值、不计型号级覆盖；1 次引用（FSR shaft-impeller c2/8-r21） |
| `fsr-tongxiang-guoyuanqiao-2007` | 罗茨鼓风机 | A | 桐乡果园桥水厂 6 台百事德 BE150/BE200 三叶罗茨风机（非 FSR；与 BKW 同厂不同系列，不作 BKW 案例）：隔声罩进气口小、罩内保温不利散热，夏季机房环境温度高、油温 >55 ℃漏油；拆罩并增设进/排风轴流风机后室外 39 ℃时油温 ≤50 ℃、机房室温降 5～10 ℃并基本 <40 ℃；同功能同结构三叶罗茨按 A 级；降温为通风+围护隔声综合改造，不套温度/风量/噪声数值、不计型号级覆盖；1 次引用（FSR overheat c5/8-r12） |
| `greifswald-wwtp-pipeline-vibration-2025` | 切割型潜水排污泵 | B | 底座式干式泵与潜水排污泵安装/泵体结构不同，仅管路压力脉动机理通用，按 B 级参考 |
| `grundfos-kxg034-2024` | 切割型潜水排污泵、潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `gumi-dogae-drum-screen-gear-wear-2026` | 转鼓式格栅除污机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `guo-lin-song-2022` | 切割型潜水排污泵、潜水排污泵 | B | 潜水轴流泵与潜水排污泵叶轮/水力结构不同，按 B 级参考 |
| `han-chuan-2025` | 罗茨鼓风机、叠螺式污泥脱水机 | A（罗茨鼓风机）/ C（叠螺式污泥脱水机） | 对罗茨鼓风机为同功能同结构同类型跨品牌，可跨品牌借用；对 MDS410 叠螺式污泥脱水机为跨设备 C 级弱旁证：汉川某污水站罗茨风机（未写品牌型号）启动后明显异响，检查电机前后轴承长时间未加油脂、干摩擦并加速磨损，换脂并更换磨损较重轴承后启动顺畅无异响；仅支持“电机轴承缺脂/磨损→异响”通用机理，不套罗茨风机齿轮油牌号/轴承处置，不折算型号级覆盖；4 次引用（罗茨鼓风机 A 级 3 次、MDS410 `motor-abnormal-noise` c1/trouble-r8 C 级 1 次） |
| `hangzhou-xiangfu-waterworks-low-turbidity-2021` | 卧螺离心机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `hangzhou-xiaoshan-airport-gate-valve-2025` | 切割型潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `hebei-chengde-filter-press-cloth-2025` | 板框压滤机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `hua-dong-wwtp-2019` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `huang-gang-2025` | 切割型潜水排污泵、潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值；第 63 次复用 1 次（Grundfos SL1/SLV trip c4/10.2-r4，叶轮堵塞+轴承破损→电机电流偏高，原文未分相测量、未明确写断路器跳闸，仅作弱旁证） |
| `huang-gang-xinqiaojie-2026` | 切割型潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `huang-jie-2001` | 潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `huangbeng-harbin-leachate-priming-2021` | 螺杆泵（污泥/加药输送） | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `huangbeng-hunan-wwtp-dry-run-2022` | 螺杆泵（污泥/加药输送） | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `huangbeng-jiangsu-wwtp-dry-run-2025` | 螺杆泵（污泥/加药输送） | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `huangbeng-ningxia-energy-crystal-blockage-2024` | 螺杆泵（污泥/加药输送） | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `huangbeng-shandong-idle-hardening-2021` | 螺杆泵（污泥/加药输送） | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `huangbeng-shandong-wwtp-noise-dry-run-2023` | 螺杆泵（污泥/加药输送） | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `huangbeng-shandong-wwtp-stator-carbonized-2020` | 螺杆泵（污泥/加药输送） | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `huangbeng-shanxi-wwtp-pressure-joint-2020` | 螺杆泵（污泥/加药输送） | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `huangling-hr280-oil-leak-2019` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `hulunbuir-jinxin-diff-bearing-2024` | 卧螺离心机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `jiangsu-water-screen-2025` | 回转式格栅清污机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `jin-gong-jgr125-2021` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `jingong-baosi-2021` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `jingong-jsme-roots-base-vibration-2024` | 罗茨鼓风机 | B | 日本机械学会（JSME）v_BASE 事例 0828《Vibration of Belt-driven Roots Blower》（URL 路径 /2024/04/，PDF 未署个人作者、未印厂名/行业/品牌/型号）：三叶罗茨鼓风机 45 kW、4 根 V 带驱动；公共底座槽钢地脚螺栓悬挑固定在翼缘，底座刚度不足，33.8 Hz（4 倍皮带频率）与锤击测得 37 Hz 固有频率接近而共振，机体振动 50 μm0-P、机械密封漏油 1 cc/h；加筋板并在槽钢下灌浆填实后固有频率 55.2 Hz、振动半幅 10 μm0-P、9 天漏油 0 cc；非污水厂、非 JGR 明确型号，槽钢公共底座非混凝土基础，只作“基础/底座刚度不足→异常振动”B 级弱旁证，不套数值、不计 JGR 型号级覆盖；机械密封漏油不是齿轮油过多，不挂 oil-leak；1 次引用（JGR noise c7/9-r10） |
| `jingong-nitrogen-test-2018` | 罗茨鼓风机 | B | 山东锦工官网厂商自述实验/试车报告（2018-06～09），对象为氮气循环改造试车的改型罗茨鼓风机（同厂但型号未写，不能确认 JGR；非污水厂）：电机最大振动 12.4 mm/s，检查电机地脚螺栓垫片不合格、两处虚脚（0.10/0.15 mm）、共用钢制底座变形导致虚脚，同时伴电机轴承问题和联轴器对中超差；调整垫片、垫实、更换电机轴承并重新对中后，带负荷试车最大振动降至 3.1/2.2 mm/s。原文是“虚脚/垫片不合格/底座变形”，未写螺母松动或“拧紧”，多因并存且未隔离虚脚单独贡献，现象为振动值而非异常声；同厂跨系列 B 级弱旁证，仅支持“地脚螺栓垫片不良/虚脚→机组振动偏高”，不套振动值，不计 JGR 型号级覆盖；2 次引用（JGR noise c10/9-r13、FSR vibration c5/8-r30） |
| `jinyang-wwtp-diaphragm-2026` | 隔膜计量泵 | B | PAC 加药泵原文未写泵型；与隔膜计量泵同属加药泵，结构未确认，按 B 级参考 |
| `jiuquhe-lift-pump-impeller-wear-2020` | 切割型潜水排污泵 | B | 重庆九曲河污水厂提升泵（论文未写品牌/型号/泵型、是否潜水未确认），仅“叶轮口缘磨损→效率降低/振动增大”参考；同案在 S03 low-performance 10-r22、noise 10-r32 引用 2 次，不套维修间隙/2205 材质参数 |
| `kang-ning-2016` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值；6 次引用（BK overheat、HDSR pressure-surge、JGR overheat、FSR overcurrent c2、FSR overheat c2/c4；其中 FSR overheat c4 仅作冷却水管路锈堵的补充弱旁证） |
| `kaopu-bkw-2026` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `kaopu-wwtp-2026` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `kasukabe-water-pump-bearing-noise-2020` | 切割型潜水排污泵 | C | 埼玉县春日部市净水场送水泵（清水）与污水切割泵跨泵型/跨介质，仅“异音→电机轴承磨损→换轴承”通用机理，C 级低置信 |
| `kelamayi-petrochemical-filter-press-2012` | 板框压滤机、叠螺式污泥脱水机 | A（板框压滤机）/ C（叠螺式污泥脱水机） | 对板框压滤机为同功能同结构同类型跨品牌，可跨品牌借用；对叠螺式污泥脱水机为板框压滤机液压站电磁换向阀（非叠螺机、非喷淋水路电磁阀），仅“阀芯被脏物卡住→电磁换向阀失效→机头不工作”通用阀芯异物卡涩机理，原文未写“电磁阀不动”，C 级低置信，不套压力/故障次数/运行年限数值；1 次引用（MDS410 solenoid-stuck c2/r32） |
| `keqiao-zhanglou-pump-station-power-outage-2026` | 切割型潜水排污泵、潜水排污泵 | B | 上级变电所停电属外部供电故障，非泵本体，按 B 级参考 |
| `ksb-altenstadt-wwtp-vibration-2025` | 潜水排污泵 | B | KSB 官网 2025-07-24 应用案例，KSB Sewatec D 干式回流污泥泵（同品牌不同型号/跨结构），排出管直接压在泵上→振动 >18 mm/s，改顶棚承重钢架+柔性橡胶隔振后 <1 mm/s；仅“设备/管路安装相关振动”参考，不套 18/5/<1 mm/s 阈值；2 次引用（KSB Amarex N、Amarex N S vibration-noise 8-r11） |
| `ksb-krt-yandong-wwtp-internal-wear-overcurrent-2021` | 潜水排污泵 | B | 冯万久《污水处理厂潜水泵的结构及故障分析》，《科学与技术》2020 年第 35 期（中国期刊网 2021-04-09 公开页）；宁波北仑岩东污水处理厂进水泵房 6 台 160 kW 潜水泵（未写品牌/型号/叶轮型式，非 KSB Amarex KRT）：运行中先后过电流报警、吊检电机接地，返厂拆解上轴承座内孔扩大 1.25 mm→轴承外圈旋转发热磨损→转子偏心扫膛、定子绕组摩擦破损短路；电刷镀修复轴承座孔、修复转子、重绕定子、更换上轴承并加装交流电磁干扰滤波器；原文 2.3 标题归因“长期电磁波干扰”，同段又有机械磨损链、因果混杂未量化；只作“内部轴承座/轴承/转子/定子磨损→过电流”B 级弱旁证，不套 6 台/160 kW/1.25 mm/变频器等数值，不计 KRT 型号级覆盖；原文未记噪声，不挂 noise c4/8-r8 或 c8/8-r16；定子破损是扫膛二次结果，不挂 overcurrent c6/8-r15；1 次引用（KRT overcurrent c3/8-r8） |
| `kunming-main-city-sludge-centrate-2024` | 卧螺离心机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `lake-george-oversized-pump-vibration-2008` | 切割型潜水排污泵、潜水排污泵 | B | 上湖污水提升站长轴泵与潜水切割泵同属污水提升泵但结构不同，仅“选型过大/关小出口阀→振动/噪声”参考，B 级 |
| `lanzhou-petrochemical-carbonate-pump-2020` | 隔膜计量泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `league-city-swrf-step-screen-gearbox-2025` | 转鼓式格栅除污机 | B | 阶梯格栅与转鼓格栅结构不同，按 B 级参考 |
| `li-lin-wwtp-2026` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `liang-duo-lan-2009` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值；6 次引用（BK noise、BKW noise、JGR noise、FSR impact c3/low-flow c1/overheat c3） |
| `liu-xiangbin-wwtp-grating` | 回转式格栅清污机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `lugouqiao-decanter-operation-2006` | 卧螺离心机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `luohe-shabei-coarse-screen-jam-2025` | 转鼓式格栅除污机 | B | 粗格栅类型未写明，与转鼓格栅结构不同，按 B 级参考 |
| `luohe-shanan-aeration-motor-overheat-2025` | 转鼓式格栅除污机 | C | 曝气设备电机与格栅电机属不同设备，仅“环境高温→电机过热”通用机理，C 级 |
| `luoyang-drainage-qw-pump-faults` | 切割型潜水排污泵、潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值；第 62 次复用 5 次（CNP WQ low-flow c1/44-r1、c3/44-r3、c4/44-r4、c8/44-r8、overcurrent c5/44-r22；行业汇总、非单次事故，不套数值）；第 65/66 次复用 13 次（Flygt 3102 7 次、Flygt 3127 6 次：反转、阀门未全开、叶轮/耐磨圈磨损、过载缠绕、缺相/电流不平衡、密度/粘度大），现共 63 次引用；第 68 次复用 6 次（Flygt 3171：low-flow c1 反转、c2 阀门未全开；trip c2 缠绕过载、c3/c4 缺相与三相电流不平衡、c6 密度/粘度高），均只作行业汇总弱旁证，不套数值；第 67 次复用 7 次（Flygt 3153：low-flow c1 反转、c2 阀门未全开、c6 叶轮/耐磨圈磨损；trip c2 缠绕过载、c3/c4 缺相与三相电流不平衡、c6 密度/粘度高），均只作行业汇总弱旁证，不套数值 |
| `lv-wei-shaftless-screw-idle-wear-2007` | 转鼓式格栅除污机 | C | 无轴螺旋输送器与转鼓格栅属不同设备，C 级 |
| `matou-coal-prep-filtrate-2020` | 板框压滤机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `meishan-sc303-screw-press-2016` | 叠螺式污泥脱水机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `miao-ping-2023` | 叠螺式污泥脱水机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `mswd-vista-booster-airlock-2024` | 潜水排污泵 | C | 美国 MSWD Vista 饮用水增压站增压泵泄漏接头吸气→气锁无法送水，更换接头修复；跨应用/跨介质、未写品牌型号，仅“管道进空气/未完全排气→不输送液体”通用机理，C 级低置信；2 次引用（KSB Amarex N、Amarex N S no-liquid 8-r4） |
| `nanchang-metro-submersible-pump-faults-2015` | 潜水排污泵 | B | 地铁区间废水泵房潜水排污泵，跨行业/跨品牌，仅“自耦装置连接错位漏水→排水能力下降、叶轮固定螺杆防松不足→叶轮松动”机理；原文无品牌型号/具体泵房/机号/单次日期，闭式单叶片叶轮、楔卡式耦合与 DESMI XP 结构不能直接等同，同案 5 次引用，B 级；第 65 次复用 1 次（Flygt 3102 low-flow c5 自耦连接处漏水），现共 8 次引用；第 68 次复用 1 次（Flygt 3171 low-flow c5 自耦装置连接错位漏水→排水能力下降/丧失）；第 67 次复用 1 次（Flygt 3153 low-flow c5 自耦装置连接错位漏水→排水能力下降/丧失，部分满足） |
| `nanjing-flygt-2021` | 切割型潜水排污泵、潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `nanxun-power-plant-air-solenoid-2025` | 叠螺式污泥脱水机 | C | 电厂污泥输送泵进口空气电磁阀，非叠螺机本体电磁阀，跨设备/阀门类型，C 级 |
| `ningbo-zhongjin-petrochemical-decanter-2019` | 卧螺离心机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `ningxia-sinopec-centrifuge-liner-2023` | 卧螺离心机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `northumbrian-seaham-drum-screen-overload-2019` | 转鼓式格栅除污机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `process-paifang-pump-overheat-2024` | 潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `puyang-wwtp-flygt-cycling-2014` | 潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `puyang-wwtp-flygt-leakage-2013` | 潜水排污泵 | A | 《河北工业科技》2013, 30(5):364-366，濮阳市污水厂 Flygt NP 3300 181-LT（34 kW）更换机械密封后平放致定子室积水浸绕组、空载试运行绝缘击穿烧毁（案例 2.2），泄漏传感器 CLS 脏污误报警（案例 2.1）；同类型潜污泵跨品牌，可借用机理，不套型号/功率/阈值；3 次引用（KSB Amarex N no-liquid 8-r15、8-r20；KSB Amarex N S no-liquid 8-r15） |
| `qiantang-wwtp-screw-pump-pressure-2011` | 螺杆泵（污泥/加药输送） | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `rde-korolev-3400-805-2021` | 潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `rose-creek-voltage-imbalance-2016` | 切割型潜水排污泵、潜水排污泵 | A | 同功能同结构同类型跨品牌（Grundfos 潜水污水泵），仅“电源相位不平衡→保护报警停机”机理；不套型号参数/阈值；第 63 次复用 1 次（Grundfos SL1/SLV no-start c1/10.1-r1，原文未写保险丝熔断、断路器立即跳闸或接地短路，弱旁证）；第 65/66 次共复用 3 次（Flygt 3102 trip c4、Flygt 3127 low-flow c7/trip c4），现共 17 次引用；第 68 次复用 2 次（Flygt 3171 low-flow c7 液位设定过低→欠载报警，四要素不完整；trip c4 电流不对称 12.9%→保护报警停机）；第 67 次复用 2 次（Flygt 3153 low-flow c7 液位设定过低→欠载报警，四要素不完整；trip c4 电流不对称 12.9%→保护报警停机） |
| `saarland-intake-pumps-wear-2016` | 切割型潜水排污泵、潜水排污泵 | B | 单流道叶轮进水泵与潜水切割泵同属泵类但结构/水力型式不同，仅“耐磨环磨损/效率下降”参考，B 级 |
| `safehoo-dingpai-pump-2019` | 潜水排污泵 | B | 电厂定排热水潜水泵与污水潜污泵用途/介质不同，按 B 级参考；2 次引用（Grundfos trip c1、EBARA DL W/C overload-trip c1），60℃ 不作 EBARA 允许值 |
| `sandashuitang-belt-filter-2013` | 带式压滤机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `scotts-valley-wwtp-screw-pump-ragging-2025` | 螺杆泵（污泥/加药输送） | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `sdblower-safety-valve-2021` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `shanghai-minhang-waterworks-differential-test` | 卧螺离心机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `shanghai-waterworks-screw-wear-2025` | 叠螺式污泥脱水机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `shanghai-xinghuo-sludge-valve` | 潜水排污泵 | B | 水厂污泥泵电动闸阀与 XFP 潜污泵泵型不同，仅闸阀开度机理通用，按 B 级参考 |
| `shanghai-xinghuo-centrifuge-solenoid-leak` | 叠螺式污泥脱水机 | C | 上海星火中法供水有限公司官网“公司动态”（页面未标发布日期，2026-12-27 检索），脱水机房离心脱水机反冲洗管路电磁阀无法完全关闭滴漏；检查为阀内泥沙等杂质，清洗阀体/密封圈并加 Y 型过滤器后复发，调整电磁阀出口与离心机进泥管间距后滴漏解决；供水企业/离心机反冲洗系统，非污水厂/非叠螺机，未写品牌型号，跨设备跨行业 C 级弱旁证，仅支持“异物→电磁阀关不严滴漏→清除异物并隔离污染源后恢复”，不套 Y 型过滤器/管路间距，不折算型号级覆盖；1 次引用（MDS410 `solenoid-water-leak` c1/trouble-r36） |
| `shangjingtao-scraper-bolt-derail-2013` | 中心传动刮泥机 | B | 周边传动刮泥机与中心传动刮泥机结构不同，按 B 级参考 |
| `shaoxing-centrifuge-retrofit-2014` | 卧螺离心机 | B | 液压差速卧螺离心机与智楷双电机/差速器结构不同，按 B 级参考 |
| `shaoxing-phase2-centrifuge-2020` | 卧螺离心机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `sheboygan-indiana-lift-station-check-valve-2009` | 切割型潜水排污泵 | B | Sheboygan 提升泵站（原文未写泵品牌型号/泵型、是否潜水未确认），仅“出口止回阀堵塞→无流量/部分流量→清除后恢复”参考；同案在 S03 low-performance 10-r23、no-flow 10-r14 及 EBARA low-flow c3、no-function c2、Grundfos SL1/SLV no-water c2/10.5-r2 引用 5 次，不套 60 hp/115% FLA |
| `shenyang-shengyuan-wwtp-blockage-2024` | 卧螺离心机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `shi-yong-2021` | 切割型潜水排污泵、潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `shijiazhuang-fiber-2021` | 切割型潜水排污泵、潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `shuifu-yuntianhua-plate-filter-2025` | 板框压滤机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `skinner-belt-filter-1992` | 带式压滤机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `sohu-blower-reverse-2019` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `songyuan-jiangbei-wwtp-scraper-bracket-bolt-2018` | 中心传动刮泥机 | B | 刮泥机结构型式未写明，与中心传动结构不同，按 B 级参考 |
| `suolei-drum-screen-2025` | 回转式格栅清污机 | B | 转鼓格栅与兰江回转式格栅结构不同，按 B 级参考 |
| `suqian-2nd-waterworks-scraper-anchor-bolt-2014` | 中心传动刮泥机 | B | 往复式刮泥机与中心传动刮泥机结构不同，按 B 级参考 |
| `suqian-2nd-waterworks-scraper-bolt-loose-2015` | 中心传动刮泥机 | B | 往复/平流式刮泥机与中心传动刮泥机结构不同，按 B 级参考 |
| `suqian-no1-waterworks-plate-filter-2016` | 板框压滤机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `suqian-no2-waterworks-plate-filter-2015` | 板框压滤机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `tahsis-lift-station-single-phase-2024` | 切割型潜水排污泵、潜水排污泵 | A | 同功能同结构同类型跨品牌（Flygt 3153.095 潜水排污泵），仅“缺相→定子烧毁/停运换泵”机理；不套 15 HP/230 V/456 叶轮等参数；第 65/66 次各复用 1 次（Flygt 3102/3127 trip c3 Flygt 3153 单相定子烧毁，未拆明外部缺相），现共 6 次引用；第 68 次复用 1 次（Flygt 3171 trip c3 Flygt 3153.095 单相运行烧定子；同品牌跨型号，不套数值）；第 67 次复用 1 次（Flygt 3153 trip c3：Flygt 3153.095 同品牌同系列 3153 系列首条同系列案例，单相运行致定子烧毁；未写外部三相实测/熔断器处置，不套数值） |
| `taishan-crf-pump-overload-2023` | 切割型潜水排污泵 | B | 核电站 CRF 清水潜水泵与污水切割潜污泵用途/泵型不同，按 B 级参考 |
| `taiyuan-fendong-impeller-2026` | 切割型潜水排污泵、潜水排污泵 | B | 内回流泵泵型未写明，同属泵类；不能确认同结构，按 B 级参考；第 65 次复用 1 次（Flygt 3102 low-flow c6 叶轮磨损），现共 6 次引用；第 67 次复用 1 次（Flygt 3153 low-flow c6 内回流泵叶轮磨损→输送流量大幅下降，换叶轮后参数正常） |
| `tang-jian-2011` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `tangshan-sanyou-lubricant-temp-2026` | 卧螺离心机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `tangshan-runtao-blower-bearing-2025` | 罗茨鼓风机 | B | 唐山城发集团官网新闻（2025-06-30，水务集团/城投官网），排水润涛公司核心进口鼓风机（未写品牌/型号，未确认是否罗茨风机），突发故障停机，拆检定位风机轴承磨损，更换轴承和密封件、清洁油路并重新加脂后恢复；原文未写“电机不转/手盘不动”、未区分电机轴承或风机轴承，仅“轴承磨损→故障停机/更换轴承”弱旁证，不套两天等时间数值；1 次引用（HDSR motor-not-turn c5） |
| `tangxia-wwtp-aeration-retrofit-2022` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `tapu-bay-pump-station-riser-2005` | 潜水排污泵 | B | 新西兰 Tapu Bay 污水泵站 PVC 升液管组件失效致泵不能有效输送、部分来水回流，计划更换升液管；原文未写泵品牌型号、未测流量/扬程，属泵站管路附件问题，按 B 级参考，不套管材等级/期限；2 次引用（KSB no-liquid 8-r9、low-flow 8-r9） |
| `terneuzen-wwtp-pcp-backpressure` | 潜水排污泵、螺杆泵（污泥/加药输送） | A（螺杆泵）/C（潜污泵） | 对螺杆泵条目为 A 级同类型；对潜水排污泵条目为 C 级跨泵型（容积式螺杆泵→离心潜污泵） |
| `thief-river-falls-lift-station-bearing-2013` | 切割型潜水排污泵、潜水排污泵 | A | Thief River Falls 9 号提升站 75 hp 潜水污水泵与潜水切割泵同类型；原文只写 bearing failure 未写“电机轴承”，仅“轴承故障→显著噪声”参考，不套 75/80 hp 或流量数值 |
| `tianzhuang-coal-prep-filter-press-2013` | 板框压滤机 | B | 快开式压滤机与板框压滤机结构不同，按 B 级参考 |
| `tongliao-pump-station-2020` | 切割型潜水排污泵、潜水排污泵 | B | 泵站止回阀故障非泵本体，按 B 级参考 |
| `tongxiang-lift-pump-impeller-2021` | 切割型潜水排污泵、潜水排污泵 | A | 同功能同结构同类型跨品牌（ABS 潜水提升泵），仅“叶轮磨损→流量偏小、换叶轮恢复”机理；不套型号/数值；第 66 次复用 1 次（Flygt 3127 low-flow c6 叶轮磨损），现共 8 次引用；第 68 次复用 1 次（Flygt 3171 low-flow c6 叶轮磨损→流量偏小、换叶轮恢复）；第 67 次复用 1 次（Flygt 3153 low-flow c6 叶轮磨损→流量偏小、换叶轮恢复） |
| `tongxiang-shenhe-screw-pump-wear-2021` | 螺杆泵（污泥/加药输送） | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `toronto-trunk-sewer-bypass-air-entrapment` | 切割型潜水排污泵 | C | 多伦多施工旁通立式涡轮泵与污水厂固定潜水切割泵跨应用/跨结构，仅“排出管高点积气→性能下降”通用机理；原文另列多项系统缺陷，C 级低置信 |
| `urumqi-petrochemical-decanter-bearing-2021` | 卧螺离心机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `villagecreek-belt-filter-2014` | 带式压滤机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `weicun-waterworks-screw-pump-seal-2024` | 螺杆泵（污泥/加药输送） | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `wenjiang-tech-park-wwtp-feed-optimization-2024` | 卧螺离心机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `wenzhou-central-wwtp-overload-noise-2024` | 卧螺离心机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `westfalia-ucc450-motor-failure-2021` | 卧螺离心机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `williams-monaco-wwtp-bearing-wear-2012` | 切割型潜水排污泵、潜水排污泵 | B | Williams-Monaco 污水厂干坑安装潜水排污泵与湿式潜水切割泵安装/冷却工况不同，仅“密封失效→轴承加速磨损→振动”参考；不套 60 hp/节电数值，B 级 |
| `wuhan-yingwuhu-screen-overload-2018` | 转鼓式格栅除污机 | B | 链条式格栅与转鼓格栅结构不同，按 B 级参考 |
| `wunan-wwtp-open-phase-2015` | 潜水排污泵 | A | 安全管理网转载技术文章（原期刊题录未显示），武南厂进水潜污泵雨季大修后两次故障：一相绕组断开、电缆接线有水珠、定子烧毁；同类型潜污泵跨品牌，仅“内部绕组/电缆损坏→电机不能运行”参考，不套数值；不挂 EBARA 外部缺相 12-r5，1 次引用（KSB no-liquid 8-r15） |
| `wusong-wwtp-screw-pump-1998` | 螺杆泵（污泥/加药输送） | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `wwdmag-flygt-james-island-2015` | 切割型潜水排污泵、潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `wwdmag-flygt-ottawa-2020` | 切割型潜水排污泵、潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `xian-14th-reclaimed-water-plant-screw-press-clog-2025` | 转鼓式格栅除污机 | C | 网板式螺旋压榨机与转鼓格栅属不同设备，C 级 |
| `xian-ning-2020` | 切割型潜水排污泵、潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `xian-qujiang-waterworks-scraper-washer-2014` | 中心传动刮泥机 | B | 双钢丝绳牵引刮泥机与中心传动刮泥机结构不同，按 B 级参考 |
| `xiangban-belt-filter-2002` | 带式压滤机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `xiangyang-mawangmiao-pump-screw-2024` | 叠螺式污泥脱水机 | C | 水厂排污泵泵体螺丝松动与叠螺机属不同设备，C 级 |
| `xiannvhe-waterworks-inverter-parameter-2025` | 卧螺离心机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `xinjiang-huatai-filter-press-2012` | 板框压滤机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `xu-jia-jian-2001` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `yangzi-petrochemical-830-bearing-2017` | 潜水排污泵 | B | 水厂排江泵与 WQ 潜污泵泵型不同，仅轴承润滑脂乳化机理通用，按 B 级参考 |
| `yibin-4th-waterworks-scraper-motor-line-2017` | 中心传动刮泥机 | B | 平流/桁架式刮泥机与中心传动刮泥机结构不同，按 B 级参考 |
| `yibin-check-valve-2015` | 切割型潜水排污泵、潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `yiyang-zilongjun-2025` | 切割型潜水排污泵、潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `yu-ming-2012` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值；5 次引用（HDSR noise c5/c11、JGR noise、BK noise、BKW noise c5/7-r8 等） |
| `yuan-bao-guo-2023` | 切割型潜水排污泵、潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `yuanling-waterworks-phase-reversal-2023` | 切割型潜水排污泵、潜水排污泵 | C | 供水泵房泵与切割潜污泵跨泵型/跨行业，仅相序改变→反转机理通用，C 级；第 62 次复用 1 次（CNP WQ low-flow c1/44-r1）；第 63 次复用 1 次（Grundfos SL1/SLV low-performance c2/10.4-r2）；第 65/66 次各复用 1 次（Flygt 3102/3127 low-flow c1 转向错误），现共 11 次引用；第 68 次复用 1 次（Flygt 3171 low-flow c1 相序改变→反转→供水不畅，跨行业/跨泵型 C 级弱旁证）；第 67 次复用 1 次（Flygt 3153 low-flow c1 相序改变→反转→供水不畅，跨行业/跨泵型 C 级弱旁证） |
| `zhaner-shenyang` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `zhang-hui-2024` | 切割型潜水排污泵、潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `zhang-shuhong-2004` | 回转式格栅清污机 | B | 背耙式格栅与回转式格栅结构不同，按 B 级参考 |
| `zhongtai-coking-quick-open-filter-press-2018` | 板框压滤机 | B | 快开式压滤机与板框压滤机结构不同，按 B 级参考 |
| `zhongtian-wwtp-2026` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值；3 次引用（FSR impact c3、vibration c1/c2；匿名污水厂、多因并存） |
| `zhuyingchun-andritz-d5lx-2022` | 卧螺离心机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `ganquanpu-industrial-park-sludge-pump-head-2016` | 潜水排污泵 | B | 甘泉堡工业园初沉池排泥潜污泵（项目方案文档、未写品牌型号），污泥粘度高/管路长/系统阻力大且设计扬程 6 m 小于所需约 6.24 m→流量约 5 m³/h；仅“系统扬程过高→流量不足”参考，不挂完全无流量，不套数值；3 次引用（EBARA DKEU low-flow c2、EBARA DL W/C low-flow c5、Wilo Rexa PRO-S03 low-performance c6/10-r21） |
| `leiden-noord-wwtp-sludge-viscosity-2009` | 潜水排污泵 | C | 荷兰 AWZI Leiden-Noord 初沉污泥泵为偏心螺杆泵（后改软管泵），跨泵型，仅“污泥粘度/过滤性变化→泵送能力下降”通用机理；不套含固率/流量数值；1 次引用（EBARA low-flow c8） |
| `rutherglen-ksb-pump-station-contactor-2026` | 潜水排污泵 | A | KSB Ama-Porter 601 NE 单泵污水泵站与 EBARA 同属潜污泵，控制柜接触器故障临时修复恢复；原文未逐字写无法启动且浮球/接线盒多故障并存，仅作控制柜内部故障/磁力接触器故障弱旁证；不套数值；2 次引用（EBARA DKEU no-start c2、EBARA DL W/C no-start c9） |
| `shenyang-xinwuai-pump-station-closed-gate-2017` | 潜水排污泵 | B | 沈阳新五爱污雨水合建泵站事故调查报告（未写泵品牌型号/泵型），雨水泵启动时 3 个出水闸门关闭→无法排出溢流；仅“出口阀门关闭→泵运行但无法排出/达不到工况”参考，不套事故损失数值；4 次引用（EBARA no-function c6、Wilo Rexa PRO-S04 low-performance c2、Wilo Rexa PRO-S03 low-performance c2/10-r17、Grundfos SL1/SLV no-water c1/10.5-r1）；第 65/66 次各复用 1 次（Flygt 3102/3127 low-flow c2 出口阀门/闸门未打开），现共 8 次引用；第 68 次复用 1 次（Flygt 3171 low-flow c2 出水池闸门关闭→无法排出）；第 67 次复用 1 次（Flygt 3153 low-flow c2 出水池闸门关闭→无法排出） |
| `taiyuan-jinyang-grit-pump-sand-2026` | 潜水排污泵 | C | 太原晋阳区域保障所 4 号吸砂泵（曝气沉砂池排砂泵，跨设备、未写品牌型号），叶轮被泥沙+塑料袋/纤维缠绕→转动受阻、电流偏高；非单纯混砂唯一原因，不套数值；1 次引用（EBARA overcurrent c2）；第 65/66 次各复用 1 次（Flygt 3102/3127 trip c2 叶轮缠绕/转动受阻、电流升高），现共 5 次引用；第 68 次复用 1 次（Flygt 3171 trip c2 吸砂泵叶轮缠绕→转动受阻、电流升高；未写保护跳闸/盘车困难）；第 67 次复用 1 次（Flygt 3153 trip c2 吸砂泵叶轮缠绕→转动受阻、电流升高；未写保护跳闸/盘车困难） |
| `tulln-wwtp-highwater-pump-2026` | 潜水排污泵 | B | MOLL-MOTOR 官方案例，奥地利 Tulln 污水厂 37 kW 潜水防洪泵（未写品牌型号、37 kW 超出 SE/SL 9–30 kW），保护开关损坏→两相运行→电机绕组热过载/绝缘损坏；跨系列、原发原因非供电缺相，仅“两相/缺相运行→绕组热损坏”参考，不套数值；1 次引用（Grundfos trip c1） |
| `hardenberg-de-aak-pump-vibration-2020` | 潜水排污泵、叠螺式污泥脱水机 | B（潜水排污泵）/ C（叠螺式污泥脱水机） | Xylem 官方案例，荷兰 Hardenberg de Aak 干式泵站旧泵（未写品牌型号，换用 Flygt 13.5 kW N 液压新泵），旧泵电机故障+长期磨损→振动/共振、居民投诉；对潜水排污泵按跨结构 B 级参考；对 MDS410 叠螺式污泥脱水机按跨品牌/跨结构/跨设备 C 级弱旁证，仅支持“电机故障/磨损→振动/共振”，原文未拆检具体电机故障部位、电机故障与泵体磨损并存，不认定单一根因，不套数值、不折算型号级覆盖；2 次引用（Grundfos noise c4、MDS410 `motor-vibration` c2/trouble-r11） |
| `taiyuan-longcheng-no1-pump-trip-2025` | 潜水排污泵 | A | 太原龙城一号泵站 2 号污水泵（未写品牌型号），水泵倾倒→电缆进水→控制柜缺相→跳闸且无法重启，另见耦合器/导轨断裂；同类型潜污泵跨品牌，仅“缺相→跳闸/无法启动”与“电缆受潮→缺相”参考，c7 原文非护套/芯线破损已注明，不套数值；3 次引用（Grundfos trip c1/c7、Wilo Rexa PRO-S04 no-start c2）；第 65/66 次各复用 1 次（Flygt 3102/3127 trip c3 电缆进水致控制柜缺相跳闸），现共 7 次引用；第 68 次复用 1 次（Flygt 3171 trip c3 电缆进水致控制柜缺相→跳闸、无法重启）；第 67 次复用 1 次（Flygt 3153 trip c3 电缆进水致控制柜缺相→跳闸、无法重启） |
| `yangzhou-laiyinyuan-garage-pump-2026` | 潜水排污泵 | B | 扬州莱茵苑小区 46# 车库积水坑排污泵（未写品牌型号、住宅小区而非污水厂），一台对地短路烧毁、另一台叶轮轴磨损空转无法抽水；跨场景，仅“叶轮/轴磨损→空转无法抽水”参考，不套数值；1 次引用（Grundfos low-flow c2） |
| `taiyuan-fendong-check-valve-reverse-2025` | 潜水排污泵 | B | 太原汾东污水处理厂 MBR 膜池产水泵（未写品牌型号，非潜水排污泵），逆止阀突发故障伴电机倒转→流量下降、异常声响，更换逆止阀恢复；跨结构，仅“反转→流量下降/异常声响”参考，原文反转非相序错误已注明，不套数值；7 次引用（Grundfos low-flow c1、noise c2、SL1/SLV noise c1/10.7-r1；KSB Amarex N S vibration-noise 8-r12；EBARA DL W/C vibration-noise c1；Wilo Rexa PRO-S03 low-performance c4/10-r19、noise c5/10-r31） |
| `taihe-wwtp-pump-coupling-loose-2025` | 潜水排污泵、叠螺式污泥脱水机 | A（潜水排污泵）/ C（叠螺式污泥脱水机） | 江西泰和污水处理厂二期 3 台自耦安装提升泵（未写品牌型号），安装不规范→自耦装置底座完全松动→晃动剧烈、噪声大、水量减少，切除旧螺栓重新固定并水泥浇筑修复；对潜水排污泵为同类型跨品牌 A 级，仅“自耦装置安装/固定不良→水量减少/振动噪声”参考，原文为底座松动而非泵体接口未到位；对 MDS410 叠螺式污泥脱水机为跨设备 C 级弱旁证，仅支持“固定螺栓松动→晃动/振动/噪声→紧固后恢复”，松动部位是自耦底座而非电机、无振动测值，不套数值、不折算型号级覆盖；3 次引用（Grundfos low-flow c8、noise c8、MDS410 `motor-vibration` c1/trouble-r10） |
| `changqing-drilling-lw600-centrifuge-faults-2018` | 卧螺离心机 | A | 《设备管理与维修》2018 年第 1 期，长庆钻井 LW600（未写厂家，油田钻井固控），差速器输出轴承碎裂→安全销剪断，滚针轴承损坏散落卡在滚筒轴与螺旋之间→两者同转；同功能同结构跨品牌/跨行业，不套数值；3 次引用（智楷 diff-speed c3、no-discharge c4、diff-temp c4；diff-temp 仅作内部轴承损坏机理，原文未测温度） |
| `dushanzi-petrochemical-sludge-centrifuge-vibration-2023` | 卧螺离心机 | A | 企业技术文档（原刊未标注），独山子石化 GEA Westfalia 离心机，油泥/PAM 黏附堵塞螺旋槽并伴螺旋叶片不规则磨损→间隙变大、固体输送与分离效果下降；同功能同结构跨品牌/跨行业，不套数值；1 次引用（智楷 cake-wet c7） |
| `lanzhou-petrochemical-wwtp-centrifuge-instrument-faults-2010` | 卧螺离心机 | A | 《甘肃科技》2010 年第 23 期，兰州石化污水处理厂卧螺离心机，PAM 在液位计传感器探头结块→指示不准→设备误动作；同功能同结构跨品牌/跨行业，不套数值；1 次引用（智楷 shutdown c9） |
| `wuhu-haichuang-flyash-lw580-feedpipe-2023` | 卧螺离心机 | A | 期刊网 2023，芜湖海创环保 LW580（未写厂家），飞灰在进料管与螺旋间隙板结形成硬块→摩擦致进料管断裂；同功能同结构跨品牌/跨行业，不套数值；1 次引用（智楷 overload-no-discharge c3） |
| `zhongyuan-dahua-bird-sc4-01-faults-2004` | 卧螺离心机 | A | 《化工设备与防腐蚀》2004 年第 3 期，河南中原大化 BIRD SC4/01，652# 堰板干燥区长→分离效果差、母液三胺含量高；同功能同结构跨品牌/跨行业，不套数值；1 次引用（智楷 clarified-solids c7） |
| `zouxian-power-plant-sludge-centrifuge-diff-low-2009` | 卧螺离心机 | A | 2009 年协作网年会论文，华电国际邹县发电厂四期中水脱泥机 Westfalia UCD536-00-04，进泥量过大/不均匀→过力矩、辅电机过负荷→差速低报警，均化进料后噪声振动降低；同功能同结构跨品牌/跨行业，不套数值；3 次引用（智楷 diff-speed c1、noise c1、vibration c1） |
| `offshore-115-dehydration-screw-pump-bearing-seal-2018` | 螺杆泵（污泥/加药输送） | C | 中国期刊网 2018-02-12 技术文章，海洋石油 115 电脱螺杆泵（油工艺、泵型未确认、非 NETZSCH），主轴轴承保持架整体破碎/轴向定位失效→主轴窜动 4 mm→机械密封弹簧松动漏油，返修装回漏装垫圈后长期无漏油；跨行业/跨泵型仅“轴承损坏/轴向定位失效→机械密封泄漏”通用机理，根因含维修装配失误，不套 0.2/0.15/1/4/5 mm 等数值；1 次引用（NM BY shaft-seal-leak 8-r22） |
| `urumqi-chengbei-wwtp-netzsch-screw-pump-blockage-2021` | 螺杆泵（污泥/加药输送） | B | 《中国给水排水》官网 2021-10-25 发明专利应用报道（专利权人供稿），乌鲁木齐城北再生水厂耐驰牌污泥螺杆泵（同品牌、非 NEMO NM BY 系列/型号，跨系列/跨型号），脱水污泥黏稠架桥堵塞+喂入不足干磨损→定转子磨损严重/频繁更换，改造后 6 个月称降低磨损并防堵；来源缺型号与逐条检修记录，仅作同大类结构未确认参考，不套 2.0–5.03 m³/h、1.2 m/s、3/6 个月、每周一次等数值；1 次引用（NM BY short-stator-life 8-r7） |
| `ca-carbonate-paper-machine-screw-pump-hardening-seal-2021` | 螺杆泵（污泥/加药输送） | A | 《中华纸业》2021 年第 16 期 36–39 页（奥赛罗密封网站全文转载），某造纸机匿名液体碳酸钙螺杆泵（未写品牌/型号，定子/转子提示单螺杆结构），停机不洗刷→液钙在管道/盲管沉积越积越硬→机械密封弹簧失效、石墨端面嵌入颗粒→机封损坏泄漏、供料不稳；改管路并改填料密封后泄漏改善、供料稳定；同功能同结构同类型跨行业（造纸，非污水污泥）、匿名厂，不套数值/改造方案；2 次引用（NM BY shaft-seal-leak c1/8-r8、short-stator-life c5/8-r8；后者原文“损伤定子”，未将转子损坏归因于沉积硬化） |
| `shida-shenghe-hwd100-40-bearing-gear-noise-2008` | 螺杆泵（污泥/加药输送） | C | 《化工装备技术》2008 年第 29 卷第 2 期 71–73 页，山东石大科技集团胜华教学实验厂黄山泵业 HWD100-40 双螺杆泵（跨泵型双螺杆、跨行业炼油燃料油），投运 28 天后杂音、轴承温度升，两天后杂音变大，拆检同步齿轮断齿、双列角接触球轴承保持架破裂/滚动体脱落，两只轴承报废；C 级跨泵型仅通用“轴承损坏→杂音”机理，不套数值/油位/改造方案；1 次引用（NM BY loud-noise 8-r22） |
| `shijiazhuang-gxq-wwtp-pipe-leak` | 罗茨鼓风机 | C | 石家庄高新区污水处理厂 DN1200 曝气螺旋钢管受损漏气，改造更换/焊接管道、安装盲板并紧固法兰后 3 台鼓风机启动、试运行无漏气；系统级、无风机品牌型号、未记录低流量实测/检漏方式，漏点为管体而非法兰/接头，仅部分满足“管道漏气”confirm，属跨品牌 C 级弱旁证，不套数值；2 次引用（JGR low-flow c1/9-r20、HDSR low-flow c1、BKW low-flow c1/7-r20、BK low-flow c1/7-r20） |
| `zhou-zhaoju-pipe-noise-2000` | 罗茨鼓风机 | B | 周兆驹等《污水处理厂罗茨风机噪声的综合治理》，《中国给水排水》2000 年第 11 期，山东某污水厂 9 台德国 RV73.5L2G 射流曝气罗茨风机（跨品牌、非 JGR/HDSR）；原文为排气管道再生噪声与固体传声、非严格声学共鸣，扩大汇流管/改支撑/加橡胶阻尼/加装消声器后噪声明显下降，与“管道共鸣”confirm 部分相近，B 级弱旁证，不套数值；2 次引用（JGR noise c8/9-r11、HDSR noise c8） |
| `jiande-civil-defense-pump-discharge-pipe-fracture-2022` | 切割型潜水排污泵 | B | 杭州市人防办工作动态，建德市人防工程 1 号排水泵（未写泵型/品牌型号，非污水厂），排出管焊接部位断裂、抽水管移位致接口破损→集水井水位几乎不降、出水管上部大量水回流，抢修 2 小时后恢复；跨行业/跨结构，仅“排出管泄漏→排水能力下降/水位不降”弱旁证，原文未测流量，不双挂 low-flow c6、不套 2 小时/24 小时，1 次引用（EBARA DL W/C low-flow c8/12-r28） |
| `jiaqing-feed-pump-motor-oil-leak-2022` | 叠螺式污泥脱水机 | C | 刘明明、李伟《加氢进料泵电机油封漏油原因及安装改进建议》，《河南化工》2022 年第 5 期 38–39 页，加氢裂化装置加氢进料泵 P1001A 电机（原文未写厂名/电机品牌型号，非污水厂/非叠螺机）：运行中电机轴承箱油封漏油，电机底部排污口/主接线盒端面渗油；拆检油封梳齿磨损，油封定位销与轴承箱上盖定位销开孔不同向致油封强压变形、圆度下降，内侧油封无回油孔、最外侧回油孔朝上；更换带回油孔油封并正确安装后漏油解决、连续运行 4 个多月；跨行业/跨设备 C 级弱旁证，仅支持“电机油封/回油问题→电机侧漏油→更换并正确安装后恢复”，不等同 MDS410“电机故障/更换电机”，不套油封型号/65/75℃/0.11 MPa/4 个月等数值，不折算型号级覆盖；1 次引用（MDS410 `motor-oil-leak` c1/trouble-r12） |
| `courtry-float-jam-2026` | 切割型潜水排污泵 | B | 法国 Courtry 住宅雨水提升泵站（维修企业项目案例，未写泵型/品牌型号），泵从支架脱落歪倒、浮球被井壁卡住→系统不能正常触发，排空解卡并固定泵/排出管后恢复；原文同时有支架脱落/排出管连接不完整，不能全归因浮球卡阻，不挂 no-start c10，不套 2 m/10 m，1 次引用（EBARA DL W/C no-start c1/12-r1） |
| `hebei-flood-pump-voltage-drop-2017` | 切割型潜水排污泵 | B | 河北某选矿车间 110 kW 防汛泵（星三角启动，未写泵型/品牌型号），电源线路 200 多米外+新增负荷→角运行时电压严重下降、接触器线圈电压过低无法保持吸合、启动失败；跨行业/跨结构，不挂 no-start c3，不套 300 V/110 kW，2 次引用（EBARA DL W/C no-start c4/12-r4、CNP WQ no-start c6/44-r14；后者为带载电压降、原文未测进线电压值）；第 65/66 次主审各补挂 1 次（Flygt 3102/3127 rapid-cycle c2 接触器线圈电压低无法保持吸合，原文为启动失败非快速循环），现共 6 次引用；第 68 次复用 1 次（Flygt 3171 rapid-cycle c2 启动压降→角接触器线圈电压过低无法保持吸合；原文为启动失败非快速循环）；第 67 次复用 1 次（Flygt 3153 rapid-cycle c2 启动压降→角接触器线圈电压过低无法保持吸合；原文为启动失败非快速循环） |
| `qingxi-top-cover-drainage-fuse-2002` | 切割型潜水排污泵 | B | 《广东电力》2002 年 15 卷 2 期，青溪水电厂水轮机顶盖排水泵控制回路（未写泵型/品牌型号），1995–1996 控制电源保险熔断 9 次（整流二极管击穿/控制电源接地短路），改 PLC 后控制回路故障归零；熔断的是控制电源保险非主回路且未逐字写不能启动，仅极弱旁证，不挂 c9/c6/c7，不套次数/220 V，1 次引用（EBARA DL W/C no-start c8/12-r8） |
| `wang-youjun` | 潜水排污泵 | A | 王友军、朱军《潜水泵的常见故障及对策》（网络收录 PDF，原刊未标注，题录不全；青岛炼化公司污水处理装置/雨水提升装置潜水泵，未写品牌/型号，汇总型非单次事故）：流量不足五类原因；其中“泵与管道之间泄漏严重”述自耦装置密封面不严/卡紧不牢→泵出口与输水管道泄漏→出水量降低，严重时卡爪断裂、泵与出口管道完全脱离→运行参数可能一切正常但出水量为零；跨品牌同功能同结构潜水泵，A 级弱旁证，不套数值、不计型号级覆盖，不把自耦结构/卡爪断裂当作 KRT 必然步骤，不挂 low-head；4 次引用（KRT low-flow c5/8-r9、no-liquid c3/8-r9；既有 Sulzer J low-flow c1 口环磨损、c5 叶轮堵塞；第 62 次复用 CNP WQ low-flow c8/44-r8 后共 5 次） |
| `wuhan-zoo-float-switch-failure-2026` | 切割型潜水排污泵 | B | 长江网报道，武汉动物园片区一体化泵站（未写泵型/品牌型号），智控浮球故障不能及时检测水位→泵机无法自动启动，更换浮球并修复线路后恢复；辅助仪表跨品牌弱旁证，不挂 no-start c1，不套抢修时长，1 次引用（EBARA DL W/C no-start c10/12-r10）；第 63 次复用 1 次（Grundfos SL1/SLV no-start c4/10.1-r4），共 2 次引用；第 65/66 次各复用 1 次（Flygt 3102/3127 no-start c2 浮球故障不能自动启动，未写手动可启动），现共 6 次引用；第 68 次复用 1 次（Flygt 3171 no-start c2 浮球故障→无法自动启动；未写手动可启动，部分满足）；第 67 次复用 1 次（Flygt 3153 no-start c2 浮球故障→无法自动启动；未写手动可启动，部分满足） |
| `guo-liyu-2022-water-source-heat-pump-seal-binding` | 切割型潜水排污泵 | B | IOP 会议论文（J. Phys.: Conf. Ser. 2174:012084），水源热泵机组水泵（未写泵型为潜污泵、无品牌型号），停机三季后机械密封动静环粘连→启动扭矩超过电机启动转矩→不能启动，解体清洁后恢复；跨行业仅机理弱旁证，不推断结垢周期/清洗方式，不套 4 台/三季，1 次引用（EBARA DL W/C no-start c15/12-r15） |
| `shengli-offshore-sand-pump-50hz-on-60hz-2025` | 切割型潜水排污泵 | B | 《海洋石油》2025 年 45 卷 1 期，海洋钻井平台离心式砂泵组（50/60 Hz 双频 75 kW 电机），按 50 Hz 电网配置用于 60 Hz 平台电网→转速/轴功率增加、热继电保护频繁断开，叶轮车小后恢复；跨行业/跨结构，不改写为 50 Hz 专用电机，不挂 low-flow c4，不套数值，1 次引用（EBARA DL W/C overcurrent c4/12-r36） |
| `h2o-china-branch-in-impeller-2026` | 切割型潜水排污泵 | B | 中国水网转引监测服务商案例，西北某厂提升泵房 1# 提升泵（匿名、未写泵型/品牌型号），叶轮与密封环间卡树枝→振动上升，清理后恢复；原文只写振动未写噪声，不带宣传性推演入条目，不套振动/时间数值，1 次引用（EBARA DL W/C vibration-noise c2/12-r42） |
| `huangbeng-shaanxi-reverse-wiring-2022` | 切割型潜水排污泵、螺杆泵（污泥/加药输送） | C（切割型潜污泵）/ A（螺杆泵） | 黄山黄泵官网技术服务案例，陕西某现场匿名单螺杆排泥泵 HDLE105S1/HDLZ095S1（厂名匿名），4 台明显异响且无流量/压力为零，点动测试确认电机接线错误→反转，烘干接线盒并重新正确接线后恢复；对切割潜污泵 C 级仅“反转→明显异响”通用机理，原文未测噪声、非切割潜污泵；对螺杆泵同结构跨品牌 A 级，但原文未提机械密封，只作“转向错误/改接线→无吸液、无流量”弱旁证，不套数值/接线步骤；2 次引用（Wilo Rexa PRO-S04 noise c5/10-r31、NM BY no-suction c7/8-r28） |
| `baijiacheng-basement-pump-noise-2012` | 切割型潜水排污泵 | B | 浙江扬子江泵业官网技术文章，百嘉城小区 10 号楼 4 单元地下室污水坑两台污水泵（未写泵品牌/型号/是否切割式，住宅小区跨应用），启动时一层房间噪声大，排除空气传播后确认泵振动经两根导轨固定架传至墙体并共振放大；软管/厚橡胶垫/4 个减振弹簧/悬挂吊装/穿墙脱开/吊卡加泡沫后噪声降低至少 90%；原文未用“夹紧安装”原词、未测 dB，仅“刚性接触传振→隔振软连接改造后噪声下降”弱旁证，不套 10 cm/400 元/90% 等数值，2 次引用（Wilo Rexa PRO-S04 noise c8/10-r34、Wilo Rexa PRO-S03 noise c8/10-r34） |
| `daliuta-wwtp-lw350-centrifuge-debug-2022` | 卧螺离心机 | A | sxkeda.com 技术文章（2022-05-06，未署名/原刊未标注），大柳塔生活污水厂 LW350 卧螺离心机（未写厂家），主变频报过载 E013、监控电流远高于正常，检查内腔积水/出水口堵塞，疏通出水管后恢复；同功能同结构跨品牌、市政污水，原文未写“转鼓故障”，只作“排液侧堵塞→负荷与电流升高”弱旁证，不套 22/5.5 kW、E013、频率等数值；1 次引用（智楷 main-motor-overcurrent F-r24 c1） |
| `hebei-shenghua-lw720a-pvc-overload-2009` | 卧螺离心机 | B | 江苏华铖宝亿机械网站转载技术文章（网页 2021-12-02，未署名/原刊未标注），河北盛华化工 LW720AⅢ 2# 离心机（未写厂家，PVC 行业，限矩保护+差速器传动与智楷双电机不同），排水口堆树脂、转鼓与螺旋间约 0.7 cm 塑化片→差速器扭矩过大、电动机负荷过高（>190 A）跳车，3 次调整间隙后 1 个月未再跳车；原文未写“转鼓故障/主电机过流保护”，跨品牌/跨行业结构有差异仅参考，不套 190 A、720 mm、2300 r/min、2310、0.7 cm 等数值；1 次引用（智楷 main-motor-overcurrent F-r24 c1） |
| `zhikai-jinzhou-lw355-soft-joint-2011` | 卧螺离心机 | B | 《辽宁师专学报（自然科学版）》2011 年 13 卷 2 期 82–84 页，锦州石化精细化工磺酸盐装置 LW355×1160-NC（非智楷）：排渣口不锈钢双法兰膨胀节偏硬，与下方螺旋输送机形成振动共携体、振动干涉，改氟橡胶衬里软体双法兰膨胀节后切断振动联系；原文非“软连接损坏/避震器失效”、无振动值，只支持“隔振软连接未起隔振作用→振动”弱旁证，不套数值、不计型号级覆盖；1 次引用（智楷 vibration F-r4 c9） |
| `zhikai-lianyungang-lw760-bearing-noise-2021` | 卧螺离心机 | B | 《纯碱工业》2021 年第 2 期 39–41 页，连云港碱业 CS26-4T、LW760×3040NY 氨碱厂盐泥离心机（非智楷）：大端轴承进水→轴承锈蚀、间隙增大→轴承异响、噪音大、温度偏高（60℃）、振动大；改骨架油封/挡水环/排气孔/二硫化钼锂基脂后噪音正常；跨行业、无噪声分贝值，只支持“转鼓/螺旋轴承损坏→异常噪音”弱旁证，不套数值、不计型号级覆盖；1 次引用（智楷 noise F-r6 c6） |
| `zhikai-jianghan-lw450-clearance-vibration-2017` | 卧螺离心机 | B | 《当代化工研究》2017 年第 4 期 166–167 页，江汉盐化工总厂漂粉精 LW450×730（非智楷）：长期磨损使带轮孔、差速器法兰孔、螺旋轴瓦等配合间隙增大→轴承跳动明显→整机振幅增大；焊补/换轴瓦/喷涂加工后恢复配合；原文是配合间隙增大非螺栓松动，只支持“旋转部件连接/配合处松动→振动”弱旁证，不套 φ108H7、0.04–0.08 mm 等数值、不计型号级覆盖；1 次引用（智楷 vibration F-r4 c5） |
| `zhikai-chinalco-lw530-separation-2009` | 卧螺离心机 | B | 《中国有色金属》2009 年第 13 期 76–77 页，中铝山东 LW530×2270NY 循环水污泥离心机（非智楷）：试运行 1800 r/min 时滤液浊度太高；提高转鼓转速至 2100～2500 r/min、降差速并配合滤液回流重力浓缩后滤液液固比约 80:1；多措施并行，提转速后泥饼含固率约 48%、回收率<50%，仅挂 clarified-solids c5、不挂 cake-wet c6，不套数值、不计型号级覆盖；1 次引用（智楷 clarified-solids F-r21 c5） |
| `zhikai-shenhua-lw760-differential-2021` | 卧螺离心机 | B | 《设备管理与维修》2021 年第 24 期 67–69 页，神华鄂尔多斯煤制油 LW760×3120NS（非智楷）：辅电机正接、转鼓 28 Hz、螺旋 8 Hz、差速 16 r/min、阀位 24% 运行 102 min 堵料；改辅电机反接并调频、提差速至 35.2 r/min、阀位 40% 后满负荷连续 36 h 不堵料；原文现象为堵料非完全不排料，只支持“参数设定不正确→差速偏小→排渣不畅/堵料”弱旁证，不套数值、不计型号级覆盖；1 次引用（智楷 no-discharge F-r16 c7） |
| `zhikai-urumqi-ptadiff-temperature-2021` | 卧螺离心机 | B | 《聚酯工业》2021 年 34 卷 2 期 55–57 页（DOI 10.3969/j.issn.1008-8261.2021.02.018），乌鲁木齐石化 PTA 氧化装置 M1-1411A（Thomas Broadbent，非智楷）：高负荷/进料量增加→螺旋扭矩增大，2020 年因差速器温度高、电机过载、扭矩保护动作停机 3 次；叠加扭矩保护器失效、螺栓剪断、轴承润滑失效，非单因果；只作“负荷太大→差速器温度高/停机”弱旁证，不套 550/490/510 N·m、91 A 等数值、不计型号级覆盖；1 次引用（智楷 diff-temp F-r9 c1） |
| `zhikai-zibo-wwtp-lw420-housing-buildup-2004` | 卧螺离心机 | B | 《给水排水》2004年第30卷第1期85-87页，淄博市污水处理公司 3 台国产 LW420×1750BD 卧螺离心机（2 用 1 备，未写制造厂家，非成都智楷同品牌/同型号）：运行中排泥不畅，转鼓和罩壳之间堵满泥→主电机过载、离心机组不能正常运行；对策为保证排泥管畅通、排泥阀门开启灵活、严格控制进泥量避免瞬间过大；原文未写单次检修记录、电流/电压数据及品牌型号，只作“外壳与转鼓间有料堆积→负荷大不排料/主电机过载”B 级弱旁证，不套 10 万 m³/d、3 台、型号等数值，不计型号级覆盖；1 次引用（智楷 overload-no-discharge F-r23 c2） |
| `netzsch-nemo-coating-wwtp-rotor-stator-wear-2018` | 单螺杆泵 | B | 《中国给水排水》2018 年第 14 期 115–119 页（开放获取全文），上海某汽车塑料零配件公司匿名涂装废水站板框进泥螺杆泵（2 台 1 用 1 备，未写品牌/型号，非 NETZSCH NEMO NM BY）：运行近四个月泵声音异常、进泥压力约 0.6→0.4 MPa、进泥量减小，拆检碳钢转子与橡胶定子均严重磨损并出现多处较深沟痕，更换新转子及定子后恢复正常；转子与定子同时磨损并同时更换，不能单独归因，c5 置信度弱于 c3；原文未测噪声值、未分析磨损根因、厂名匿名；只作 `loud-noise` F/8-r16 c3（定子磨损）与 8-r18 c5（转子磨损）组合磨损弱旁证，不套 0.6/0.4 MPa、近 4 个月等数值，不把碳钢/橡胶当 NM BY 材质，不计型号级覆盖；2 次引用（NM BY loud-noise c3/8-r16、c5/8-r18） |
| `rexa-s03-xiajiagang-thermal-relay-2011` | 切割型潜水排污泵 | C | 《江苏水利》2011 年第 12 期第 28、31 页（田芝龙、赵正荣，扬中市水利工程管理所；豆丁网作者修改稿全文预览），江苏扬中夏家港泵站 2 台 1600-QGL-100 双向潜水贯流泵（400 kW/660 V/500 A，水利泵站，跨行业/跨泵型）：热继电器整定值 350 A 低于电机额定电流 500 A，运行中电流升至 365 A 时跳闸，按规范将整定电流改为 500 A 并调整软启动/进线保护后恢复；原文为运行中随水位差上升跳闸、非“启动后很快”，不套数值，不计型号级覆盖，1 次引用（Wilo Rexa PRO-S03 trip c1/10-r4）；第 63 次复用 1 次（Grundfos SL1/SLV trip c1/10.2-r1），共 2 次引用；第 65/66 次各复用 1 次（Flygt 3102/3127 trip c1 热继电器整定过低），现共 6 次引用；第 68 次复用 1 次（Flygt 3171 trip c1 热继电器整定 350 A 低于额定 500 A→跳闸）；第 67 次复用 1 次（Flygt 3153 trip c1 热继电器整定 350 A 低于额定 500 A→跳闸） |
| `grundfos-townsville-2024` | A | 11 次引用 | Grundfos 官方案例（2024-08-01）：澳大利亚 Townsville 污水泵站潜污泵被抹布等缠绕轴和叶轮后方，电机过载、软启动器偶发过载跳闸；第 65/66 次新增 2 次（Flygt 3102/3127 trip c2/7.5-r2 用手盘叶轮困难/叶轮卡阻），原文未写盘车，原泵品牌/型号未写，只作缠绕→过载跳闸旁证，不将软启动过载等同于热继电器整定过低，不套数值，不计型号级覆盖；第 68 次复用 1 次（Flygt 3171 trip c2 缠绕轴/叶轮→电机过载、软启动过载跳闸；未写盘车）；第 67 次复用 1 次（Flygt 3153 trip c2 缠绕轴/叶轮→电机过载、软启动过载跳闸；未写盘车） |
| `mount-clemens-wwtp-pump-wear-2019` | B | 3 次引用 | Kennedy Industries 官网项目报告（2019-06）：美国 Mount Clemens 污水厂三台主泵蜗壳、耐磨板、口环配合间隙偏大→运行仅约半容量并频繁堵塞，修复后流量提高近 50%；第 66 次挂 Flygt 3127 low-flow c6/7.6-r6（部分满足，原文未写泵壳磨损、未写泵型/品牌/型号，非潜污泵，只作磨损/间隙→流量下降旁证，不套 11000/6000 m³/d 数值，不计型号级覆盖）；第 68 次复用 1 次（Flygt 3171 low-flow c6 蜗壳/耐磨板/口环磨损或间隙偏大→流量下降，部分满足）；第 67 次复用 1 次（Flygt 3153 low-flow c6 蜗壳/耐磨板/口环磨损或间隙偏大→流量下降，部分满足） |
| `flygt-3127-wenzhou-feiyun-pipe-repair` | B | 3 次引用 | 温州公用集团官网/公众号（页面未标日期）：瑞安飞云 1 号污水泵站 3 台潜水泵出水管破损→污水输送和处理效率大幅下降，更换 3 条出水管并维护泵后运行平稳；第 66 次新增并挂 Flygt 3127 low-flow c5/7.6-r5（部分满足，原文是管体破损更换整管，不是接头泄漏或堵漏，未写品牌/型号，不套 3 台/2 天等数值，不计型号级覆盖）；第 68 次复用 1 次（Flygt 3171 low-flow c5 出水管破损→输送效率下降，换管后恢复；非接头泄漏，部分满足）；第 67 次复用 1 次（Flygt 3153 low-flow c5 出水管破损→输送效率下降，换管后恢复；非接头泄漏，部分满足） |
| `flygt-3127-guangze-wenchang-blockage-2023` | B | 3 次引用 | 南平市城市管理局官网（2023-12-15，来源：光泽县城管局）：福建光泽文昌泵房污水出水量小，前池油污淤泥、垃圾堵塞抽水泵下方及前池管涵，清淤约 16 m³ 后管涵恢复通畅、泵站恢复正常；第 66 次新增并挂 Flygt 3127 low-flow c4/7.6-r4（部分满足，堵塞在前池/管涵而非泵后压力出水管，未写泵型/品牌/型号，不套 16 m³/人次等数值，不计型号级覆盖）；第 68 次复用 1 次（Flygt 3171 low-flow c4 前池/管涵堵塞→出水量小，清淤后恢复；非泵后压力管，部分满足）；第 67 次复用 1 次（Flygt 3153 low-flow c4 前池/管涵堵塞→出水量小，清淤后恢复；非泵后压力管，部分满足） |
| `flygt-3127-anqing-low-level-air-2022` | C | 1 次引用 | 安庆市城市管理局官网（2022-07-20）：安庆首创二期剩余污泥泵因污泥泵房液位偏低、进水管夹气→进水量不足、出泥量小、电流异常，拆泵排气后恢复；第 66 次新增并挂 Flygt 3127 low-flow c7/7.6-r7（跨泵型，原文为剩余污泥泵、未写液位设定/引水措施/品牌型号，只作低液位夹气→出力不足旁证，不套数值，不计型号级覆盖） |

| `jiujiang-longyuan-shaftless-screw-jam-2025` | 无轴螺旋输送机（杜安 WLS） | B | 龙源环保官网 2025-07-16，科环龙源环保九江公司污泥掺烧系统双向无轴螺旋输送机（非杜安 WLS 单轴、电力跨行业）：高温发酵致污泥黏度骤增，在螺旋叶片和下料口挂壁堆积并彻底堵塞；只旁证 5-r22 物料粘附堆积与 5-r25 堵塞，跨现象低置信，不套 2 小时/清理频次等数值，不计型号级覆盖；2 次引用 |
| `shenzhen-guanlan-shaftless-screw-bend-2021` | 无轴螺旋输送机（杜安 WLS） | A | 《净水技术》2021 年 40 卷 1 期 121–128 页，深圳市观澜茜坑水厂污泥处理升级改造（单轴无轴螺旋，非杜安 WLS）：污泥黏性大、出泥槽积泥把螺旋顶起、卡横梁，设计减速比与过扭保护不足，堵塞时叶片扭矩增大变形；只旁证 5-r16 螺旋体弯曲、5-r22 物料粘附堆积，跨现象低置信，不套 3 道加压板、电机移位等改造参数，不计型号级覆盖；2 次引用 |
| `wenzhou-sludge-shaftless-screw-bend-2017` | 无轴螺旋输送机（杜安 WLS） | B | 《中国给水排水》2017 年 33 卷 2 期 90–95 页，温州市污泥集中干化焚烧工程（原文“双轴无轴螺旋输送机”，结构与杜安 WLS 单轴不同）：干污泥固结在内壁，引起螺旋弯曲变形卡死甚至断裂；只旁证 5-r16 螺旋体弯曲，跨现象低置信，不把断裂一律等同弯曲、不挂 5-r22/5-r25，不套改造配置与数值，不计型号级覆盖；1 次引用 |

## 2026-12-29 全库机理复核（第 104 次）

> 上表为 2026-12-28 时点快照。本节记录 2026-12-29 用户追问“跨设备案例机理相同吗”后的全库复核与修正，结论以本节为准。

- **核查范围**：511 条故障条目、2121 条原因、1253 次案例引用；程序全量扫描后，逐条复核 89 个 C 级/未入表跨设备、跨类型案例的 266 次引用（并抽核任务 98–103 新增的跨设备挂载）；A/B 级同型/同结构案例沿用原复核，不重复推翻。
- **裁决标准**：案例原文必须覆盖该 `cause_key` 的手册原因本体或同一失效链条；仅有同类症状、相近设备、相邻部位，或原文自己声明“未写某动作/某部位”的，不得挂在该具体原因下。允许保留元件级同失效模式，但必须标注仅覆盖子项、低置信、不套数值。
- **撤下 10 个案例的 14 次引用**：

| 案例 ID | 撤下次数与目标 | 撤下理由 |
|---|---|---|
| `henderson-segler-wrf-mixer-moisture-2012` | KSB Amaprop 不出流 8-r12、8-r13 各 1 次 | 原文无泄漏监控传感器/继电器动作，仅证明电机进水/轴封渗水，不能支撑“泄漏监控动作停机” |
| `plant-city-wilo-mixer-seal-moisture-2025` | KSB Amaprop 不出流 8-r12、8-r13 各 1 次 | 原文无泄漏监控动作，仅证明机械密封失效进水；保留其挂 KSB Amamix 8-r15 “电机腔进水” |
| `hu-kai-2025` | Flygt 3202/3301 低流量 c7、Sulzer J trip c4 各 1 次 | 原文干转报警诱因为起停频繁、超出选型，未证明低液位或过滤器堵塞后长时间干转 |
| `qi-jie-2024` | 兰江格栅 chain-deviation c1 1 次 | 原文为链条松弛/张紧不足→脱轨，未证明“两侧张紧度不一致” |
| `yang-honghui-2021` | 兰江格栅 chain-deviation c2 1 次 | 原文为导轨磨损、链轮中心距偏小、齿耙变形，未证明“安装偏移” |
| `xian-14th-reclaimed-water-plant-screw-press-clog-2025` | 如克转鼓格栅 bushing-loose c2 1 次 | 原文为纤维/絮状物附着网板、V 型槽堵塞，非料槽与螺旋体之间堆积，亦无衬套松动证据 |
| `zhengzhou-xinqu-wwtp-tob52-commissioning-2024` | ZCX 吸泥机 skimming-abnormal c1 1 次 | 原文仅写撇渣板卡滞，未证明刮板与液面距离太低或太高 |
| `taihe-wwtp-pump-coupling-loose-2025` | Grundfos SE/SL low-flow c8 1 次 | 原文为自动耦合装置底座螺栓松动，非“泵未与自动耦合器正确连接”；保留其挂振动条目 |
| `miao-ping-2023` | 同臣 TECH 滤饼不排出 c1（5.3-r6）1 次 | 原文为出泥端堵轴，非“反应槽进入滤体管道被堵塞”；保留其挂其余同型号条目 |
| `anqing-sludge-pump-2022` | 同臣 TECH 絮凝槽无污泥 c3（5.3-r3）1 次 | 原文为低液位、进水管夹气致进泥不足，未证明“污泥输入泵故障”；保留其挂其他条目 |

- **保留但标注为低置信的相邻机理**：如加药系统气锁/DDA 计量头积气（同属气锁但部位不同）、热继电器整定偏小/过载保护跳闸（同属电气保护）、加药管路阀件堵塞（同属加药管线堵塞）、轴承/齿轮损坏致噪声/温升/振动（同元件同失效模式）、底座/安装松动致振动（同紧固失效）。这些已逐条在 `note` 标明边界，不再当作型号级或同结构结论。
- **复核后全库统计**：案例 323 篇（已引用 276、未挂载 47），引用 1239 次；有案例条目 359/511、原因 903/2121；零原因 1218、整条零案例 152。撤下直接减少 7 条原因覆盖（8-r12、Sulzer J c4、兰江 c2、如克 bushing-loose c2、ZCX c1、TECH 5.3-r6、TECH 5.3-r3），新增 2 条整条零案例（`screen-ruke-bushing-loose`、`suction-dredger-zcx-skimming-abnormal`）。
- **文件改动**：10 个 `references/faults/*.yaml`、`README.md`、`SKILL.md`、`references/catalog.yaml`、本文件；未改任何案例正文，未删任何案例文件。

## 2026-12-29 任务 102 Martin 零案例回补（第 102 次）

- **范围**：`belt-conveyor-martin` 25 条整条零案例条目 / 115 条原因（Table 1 25 个现象 × Table 2 35 个原因代码逐条展开）。
- **新增案例**：33 篇跨品牌/跨行业、无型号弱旁证（炼铁水渣、焦化、选矿、电厂输煤、煤矿主斜井/可逆/上山/井下、港口可逆尾车、钢厂、烧结、菱镁矿、选煤厂、露天矿等散料带式输送机），均只作机理旁证；复用既有 `wanli-no1-mine-conveyor-belt-break-2011` 2 次（旧文件未改）。合计 64 次引用。
- **挂载结果**：17/25 条条目、37/115 条原因有案例；8 条条目整条零案例（合计 29 条原因）、全系列 78 条原因仍零案例（accessory-damage、bottom-cover-grooving、cover-checked-brittle、cover-swells、excessive-stretch、fabric-decay、ply-separation、top-cover-grooving）。同品牌同型号四要素公开案例 0 篇。
- **未挂载候选（移至 `子agent交接/未挂载候选案例/`）**：`el-brocal-overland-conveyor`、`tata-jamshedpur-st1800-pipe-conveyor`、`ulan-west-conveyor-over-tension-2019` 原网页/PDF 抓取失败，未取得可核对逐字英文原句，不写入仓库、不挂载；`tuke-154-belt-cracking-2025` 原文仅归因“长期高负荷”，未确认磨料/热/化学等具体损伤因子，不硬套 `cover-checked-brittle` 的 cause，只记边界。
- **机理审查口径**：逐条按具体 cause_key 核对原文，不以“设备同型/症状相似”泛化；仅挂原文明确覆盖的失效链条（如清扫器布置/清理不到位→积料顶带跑偏、滚筒包胶磨损→摩擦不足/启动打滑、料位计/速度传感器/堵料器失效→监测失效、湿粘物料→堵槽、滚筒轴线偏斜→头/尾/全线跑偏、硫化接头施工不良→开胶分离、托辊积煤/卡死→下覆盖胶磨损及打滑、受热/摩擦老化→表层硬化等）。跨现象引用同一原因代码（如 #35 监测装置失效同时挂堵槽与大块撒料）均在 note 标低置信并说明案例未证明另一现象；不套用带宽/带速/输送量/功率/温度/长度/硫化参数等任何数值，不计型号级覆盖。
- **文件改动**：新增 33 个 `references/cases/*.md`；修改 17 个 `references/faults/belt-conveyor-martin-*.yaml`；同步 `README.md`、`SKILL.md`、`references/catalog.yaml`、`docs/audits/cross-brand-audit.md`。
- **合并后全库统计**：案例 359 篇（已引用 312、未挂载 47），引用 1308 次；有案例条目 379/511、原因 943/2121；零原因 1178、整条零案例 132；`validate.py` 511/511、`eval.py` 4165/4165 全过。

## 2026-12-29 任务 104 杜安 WLS 无轴螺旋输送机零案例回补

- **范围**：`screw-conveyor-duan-wls` 的 9 条整条零案例条目 / 26 条原因（5-r1–5-r22、5-r25–5-r28）；只收杜安 WLS，不并入 LS 有轴、GX 或其他厂家系列，不把 LS 故障表套到 WLS。
- **新增案例**：3 篇跨品牌/跨行业同型低置信弱旁证——`wenzhou-sludge-shaftless-screw-bend-2017`（《中国给水排水》2017，温州污泥干化焚烧，原文“双轴无轴”）、`shenzhen-guanlan-shaftless-screw-bend-2021`（《净水技术》2021，深圳观澜茜坑水厂污泥无轴螺旋）、`jiujiang-longyuan-shaftless-screw-jam-2025`（龙源环保官网 2025，九江公司污泥掺烧双向无轴螺旋）。同品牌同型号四要素公开案例 0 篇。
- **既有案例复用**：`lv-wei-shaftless-screw-idle-wear-2007` 原挂 5-r24 不变（1 次引用），未改旧文件。
- **挂载结果**：新增 5 次引用覆盖 3 条目标原因——5-r16 螺旋体弯曲（温州 1 次 + 观澜 1 次）、5-r22 物料粘附堆积（观澜 1 次 + 九江 1 次）、5-r25 堵塞（九江 1 次）；均为跨现象低置信，原文现象分别为弯曲卡死/停产、积泥/堵泥、未直接写“衬套松开”或“不出料”，已在各 fault YAML note 说明。WLS 现 4/10 条条目、4/28 条原因有案例、6 次引用（去重 4 篇：新增 3 篇、复用 1 篇）、24 条零原因、6 条整条零案例（motor-not-start、motor-reverse、fuse-relay-trip、motor-overload、gearbox-fault、safety-pin-sheared）。
- **C3 边界**：采购/招标公告（晋阳污水处理厂、石柱污水处理厂、广州净水猎德、镇江征润洲等）只作边界不挂，其中石柱采购公告虽有“内螺旋磨损严重、衬板磨穿”近失信息，但属采购公告不采用；鸡西污水处理厂污泥间无轴螺旋绞龙断裂、岳阳长炼水务二污 J2616 螺旋断裂均未对应“弯曲/磨损/堵塞”等原因代码，不挂；锦州女儿河北控水务、烟台辛安河等未注明无轴，不挂；辽宁/浙江/江苏等水利生态页面及英文监管报告未给出具体无轴螺旋案例，采购公告/论坛/UGC/厂商匿名案例不入。
- **文件改动**：新增 3 个 `references/cases/*.md`；修改 `references/faults/screw-conveyor-duan-wls-blockage.yaml`、`-bushing-loose.yaml`、`-low-output.yaml`；同步 `README.md`、`SKILL.md`、`references/catalog.yaml`、`docs/audits/cross-brand-audit.md`。
- **合并后全库统计**：案例 359 篇（已引用 312、未挂载 47），引用 1308 次；有案例条目 379/511、原因 943/2121；零原因 1178、整条零案例 132；`validate.py` 511/511、`eval.py` 4165/4165 全过。

## 2026-12-29 任务 105 上海沪工 HD741H 液动止回蝶阀零案例回补

- **范围**：`valve-hugong-hd741h` 的 9 条整条零案例条目 / 21 条原因（7.1-r1–7.1-r8、7.2-r1–7.2-r10、7.3-r1–7.3-r3）；只收上海沪工 HD741H 液动止回蝶阀，不并入电动/手动蝶阀、闸阀、其他止回阀型号、其他厂家/执行机构，不套数值、不计型号级覆盖。
- **新增案例**：6 篇跨品牌/跨型号/跨行业低置信弱旁证——`leizhou-1000mw-hydraulic-check-butterfly-valve-2021`（雷州电厂 DN2400 全液控止回蝶阀，油缸密封外漏、滤芯碎屑堵节流阀/溢流阀等）、`xizhijiang-pump-station-hydraulic-butterfly-valve-2006`（西枝江泵站 DN1400 液压缓闭蝶阀，调节阀堵塞、PST 继电器线圈烧毁、O 形圈漏油）、`xianan-pump-station-hydraulic-check-butterfly-valve-2015`（峡南泵站 DX7K41X-10，吸油滤油器堵塞、溢流阀未调定、油位低、油泵平键/滑靴损坏、阀内杂物致频繁打压）、`yulong-waterworks-filter-valve-leak-2021`（玉龙水厂电动蝶阀盘根磨损渗漏）、`luoyang-hongxing-cooling-water-butterfly-valve-2024`（洛阳炼化宏达蝶阀填料压盖螺栓锈蚀断裂）、`jtekt-hydraulic-pump-reverse-rotation-2026`（JTEKT 匿名客户液压泵电机配线相反→反转不吸油无压力）。同品牌同型号 HD741H 四要素公开案例 0 篇。
- **复用既有案例**：`shanghai-xinghuo-centrifuge-solenoid-leak`（7.1-r1）、`hangzhou-xiaoshan-airport-gate-valve-2025`（7.1-r2）、`jinbang-chemical-fbxy-filter-press-2023`（7.1-r7/r8、7.2-r3/r5/r6）、`zhongtai-coking-quick-open-filter-press-2018`（7.1-r7、7.2-r5/r6）、`qingxi-top-cover-drainage-fuse-2002`（7.3-r2/r3）、`rutherglen-ksb-pump-station-contactor-2026`（7.3-r2），旧文件未改。
- **挂载结果**：28 次引用 / 12 篇去重案例，覆盖 18/21 条原因、9/9 条条目脱离整条零案例——seat-leak c1/c2/c4；stem-leak c1/c2；hydraulic-noise c1/c2；no-pressure c1/c2/c3；pump-noise c1/c2/c3/c4；pressure-drop c1；oil-leak c2；control-failure c2；solenoid-no-power c1。均为跨品牌/跨型号/跨行业低置信旁证（如雷州/西枝江仅支持“关闭不到位”状态而非限位螺栓；洛阳螺栓为断裂非松动；青溪为控制电源保险/中间继电器整流二极管而非电磁阀整流回路），不套数值、不计型号级覆盖。
- **仍零案例原因**：7.1-r3（密封面过盈量太小/紧定螺钉松动）、7.2-r9（手册该行“外漏—整流回路保险管烧坏”原因/排除疑错位）、7.3-r1（振动致触头及接线松动→控制失灵）。8 类渠道实检未见四要素案例，通用产品页/维护手册/培训文只作边界；既有同类阀门案例（yibin-check-valve 阀芯脱落、太原汾东/Sheboygan 逆止阀堵塞等）不满足本轮具体原因，未挂。
- **C3 边界**：绍兴柯桥柯西泵站止回阀漏水（换密封圈无效后改造）缺明确检查原因，只记边界；德国莱克/维替液控蝶阀故障表与 HD741H 手册表格同源，不属公开维修案例；采购公告、论坛 UGC、通用阀门故障表不入。
- **文件改动**：新增 6 个 `references/cases/*.md`；修改 9 个 `references/faults/valve-hugong-hd741h-*.yaml`（seat-leak、stem-leak、hydraulic-noise-bubbles、no-pressure、pump-noise、pressure-drop、oil-leak、control-failure、solenoid-no-power）；同步 `README.md`、`SKILL.md`、`references/catalog.yaml`、`docs/audits/cross-brand-audit.md`。
- **合并后全库统计**：案例 365 篇（已引用 318、未挂载 47），引用 1336 次；有案例条目 388/511、原因 961/2121；零原因 1160、整条零案例 123；`validate.py` 511/511、`eval.py` 4165/4165 全过。

## 2026-12-29 任务 106 格兰富 SMART Digital S DDA 剩余零案例回补

- **范围**：`dosing-pump-grundfos-dda` 原 52 条零原因（21 条目 / 60 原因：15 条整条零案例条目 34 条原因 + 5 条部分覆盖条目剩 18 条原因）；只收 Grundfos SMART Digital S DDA（DDA 7.5-16、12-10、17-7、30-4；AR/FC/FCM），不并入 DDC/DDE/DDA XL/DMH、ProMinent S2Ba 及其他厂家；9.2.5–9.2.10 流量/压力监测报警仅 FC/FCM，AR 不套用。
- **新增案例（4 篇，均跨品牌、未写泵型号，不计型号级覆盖）**：
  - `maple-lodge-stp-ferric-dosing-clogging-2016`：Pumps & Systems（2016-05-24，Blue-White 技术文，行业媒体/厂商技术文），英国 Thames Water Maple Lodge 污水厂硫酸铁加药隔膜泵吸入管及阀件堵塞、吸入口高于罐底约 2 m、低罐位报警停机，后改软管蠕动泵。原文直接支持 9.1.2-r6（吸入管线堵塞）、9.1.2-r7（吸程过高）、9.1.6-r3（阀门脏污，跨现象低置信，原文为 clogging in valves 未写“不吸入液体”）；不挂 9.1.2-r8 黏度、9.2.4 压差低、9.2.1 缺水。
  - `rathangan-wtp-chlorine-dosing-line-split-2020`：EPA Ireland 官方审计报告（2020-08-18，SV20409），Rathangan WTP 加氯备用泵腐蚀接头致加药管线开裂、氯液漏入围堰、不能正常投氯并低余氯/Boil Water Notice；挂 9.1.2-r3 计量管线泄漏或损坏；不挂 9.1.2-r2（值班泵隔膜问题已有旧挂载）、不挂 DDA 报警（低氯报警被改 0 与 PLC 模拟卡维护非 DDA 报警）。
  - `smear-wtp-gowna-coagulant-line-failure-2021`：EPA Ireland 官方审计报告（2021-05-26，SV22417），Smear WTP（Gowna PWS）混凝剂储罐至室内加药泵之间临时黄铜接头腐蚀断裂、混凝剂泄漏、加药泵无流量致全厂自动停机，改用不锈钢接头；挂 9.1.2-r3；不挂 9.1.2-r6 堵塞、9.1.5 泵头/阀门未拧紧（漏点在储罐至泵管线）。
  - `tomich-wtw-hypochlorite-siphon-overdose-2023`：DWQR 官方事件报告（2023-04-28，事件 13368，Inspector Moira Malcolm），Tomich WTW 井口单向阀未正确回座，水厂停运时原水主管倒排形成负压头，压力大于加氯阀开启压力，次氯酸钠从储罐虹吸进原水主管，复厂后管网氯 >2.2 mg/L；挂 9.1.1-r1（跨现象低置信：原文未写“入口压力高于背压”，按入口侧常压储罐相对高于排放侧负压主管→未启泵也持续吸药/过量投加的机理弱挂）；不挂 9.1.1-r2 校准、9.1.2-r3、DDA 9.2.x 报警。
- **复用既有案例（旧文件未改）**：`south-uist-wtw-hypochlorite-airlock-2021` 新增挂 9.1.2-r7（同“吸程过高”机理，原已挂 9.1.6-r1；跨现象低置信）；`xiaolan-waterworks-b353p-pac-2019` 新增挂 9.1.3-r1（原文“背压阀、单向阀容易堵塞造成流量不稳定”，未写“计量头”，按单向阀属计量泵阀件、堵塞→流量不稳的机理低置信弱挂；不挂 9.1.3-r2，9.1.2-r4 旧挂载不改）。
- **挂载结果**：新增 8 次引用（4 新 + 2 复用），覆盖 6 条原零原因（9.1.1-r1、9.1.3-r1、9.1.2-r3/r6/r7、9.1.6-r3）；DDA 现 7/21 条条目、14/60 条原因有案例、20 次引用（去重 12 篇）、46 条零原因、14 条整条零案例（bubble-warning、bus-error-alarm、cavitation-warning、discharge-valve-leak-warning、drain-leak、ebox-fault-alarm、flow-deviation-warning、liquid-leak、maintenance-due-warning、motor-blocked-alarm、pressure-sensor-warning、sensor-signal-alarm、suction-valve-leak-warning、water-shortage-alarm）。
- **C3 边界与 8 类渠道**：①中国城镇供水排水协会 `site:cuwa.org.cn` 格兰富/计量泵/加药泵 故障维修 水厂 → 无合格案例；②开放获取期刊 `site:jsjs1982.com` → 无新增，仅复用既有小榄 2019《净水技术》；③水务集团/水司/国资委/水务局/城投官网 → 咸宁联合水务温泉水厂 2022 加矾泵变频器死机（VFD 故障非 DDA 本体/报警）、天津塘沽中法供水 2025 格兰富加药泵维保招标（采购公告）、安庆三水厂旧边界，均不挂；EPA Ireland 多份 WTP 审计报告、DWQR 苏格兰报告补到 Rathangan、Smear、Tomich、Maple Lodge 等；④机械/环保行业协会与学会 → 仅 HJ/T 369-2007、HCRJ 068-1999 等标准/行业资料，无具名水厂 DDA 故障案例；⑤厂商技术文/维修商/备件商/授权服务商 → Grundfos 官方案例仅 BJWSA 正面对照、Ikeja 替换旧泵无 DDA 故障；Blue-White/Pumps & Systems Maple Lodge 被采纳，其余 FAQ/匿名/无四要素不入；⑥会议论文/学位论文/专业书 → 无具名 DDA 故障四要素案例；⑦GitHub → 仅手册/工具，不作主源；⑧全网多轮中英文检索（`Grundfos SMART Digital DDA` / `DDA-FCM` / 9.2.x alarm 名 / `DDA 7.5-16` `12-10` `17-7` `30-4` / dosing pump repair/failure/case study；`site:epa.ie`、`site:dwqr.scot`、`site:dwi.gov.uk` 等）→ 仅发现上述 4 篇可采纳案例；9.2.4–9.2.15 无数电子报警名/对应机理公开具名案例，均维持零。其余候选 Cootehill WTP 2021（duty coagulant pump partial blockage ~30%、清 dosing line、换 footvalve/diaphragm，但未明确“吸入管线堵塞”）、Mannofield 2017、Loch Calder 2017/2020、Knowehead 2011、Picketlaw 2020、Clatto 2025、An Daingean 2020、Vartry 2021、South Moorhouse 2017、Glenville 2025、Marchbank 2025、Sandy Loch 2025、Rawburn 16313/16174、Rosebery 15950、Powassan 2025、Pegwell 2022 等均因非 DDA 报警/非目标机理/原因未明确，只列边界不挂。
- **文件改动**：新增 4 个 `references/cases/*.md`；修改 `references/faults/pump-grundfos-dda-low-flow.yaml`、`-no-suction.yaml`、`-high-flow.yaml`、`-irregular-metering.yaml`；同步 `README.md`、`SKILL.md`、`references/catalog.yaml`、`docs/audits/cross-brand-audit.md`。
- **合并后全库统计**：案例 369 篇（已引用 322、未挂载 47），引用 1344 次；有案例条目 389/511、原因 967/2121；零原因 1154、整条零案例 122；`validate.py` 511/511、`eval.py` 4165/4165 全过。

## 2026-12-29 任务 107 SPX/Marley NC 系列钢结构冷却塔零案例回补

- **范围**：`cooling-tower-marley-nc` 的 43 条零原因（6 条整条零案例条目 + 5 条部分覆盖条目剩余原因）；只收 NC 系列钢结构开式蒸发冷却塔，不并入斯频德、Marley 27T/AV/QuadraFlow/NC84、循环水泵、水处理设备等，不套数值、不计型号级覆盖。
- **新增案例（9 篇，均跨品牌/跨型号/无型号弱旁证）**：`hanaro-cooling-fan-vibration-2007`（KAERI HANARO 二次冷却塔 4 格，减速器固定螺栓紧固不足/歪斜约 5°、轴联器不对中与橡胶套损坏→振动高跳闸，换高强螺栓找正后恢复）、`wayang-windu-cooling-tower-recirculation-2019`（印尼地热 1 号塔 6 ft 矮风筒乱风回流→进塔湿球温度升高→冷却性能下降，加高风筒后逼近温度降 1.44°C；原文 1 号塔品牌/型号未明，不认定 Marley NC）、`novovoronezh-npp-cooling-tower-deposits-2020`（俄核电厂自然通风塔水化学偏差→配水系统/填料碳酸盐沉积→空气通透性受损、冷却水温超设计）、`petrorabigh-cooling-tower-gearbox-2010`（沙特炼化 Sumitomo SFC-070 齿轮箱内部噪音/振动/小齿轮背隙大，拆检中间轴顶部小推力滚子轴承严重损坏；第三方 pdfcoffee 转载）、`jilin-petrochemical-cooling-tower-fan-bolt-2022`（吉林石化大循环水塔 L1--2 变频风机叶片根部 U 型固定螺栓断裂脱落→声音异常，更换螺栓恢复）、`waterford3-dry-cooling-tower-fan-bolt-1988`（美国 NRC 文件：Waterford 3 干式冷却塔 Fan 4B 部分螺纹螺栓误装→松动/叶片失效，换全螺纹螺栓加锁紧垫圈）、`allied-marley-27t-driveshaft-2018`（Marley 27T 非 NC：轮毂匹配标记错装→1X 电机转频振动偏高，重新匹配找正后消失；轴/联轴器无损伤）、`watts-bar-crd-fan-overgrease-2005`（TVA/Watts Bar CRD 风扇电机轴承过度加脂→轴承腔过压/护盖压入保持架→轴承失效，过量脂入绕组致电机失效）、`vogtle-containment-cooler-fan-grease-1986`（美国 NRC 文件：Vogtle 安全壳冷却风机 5/8 台轴承混用/未按要求用手册推荐 Chevron SRI #2，评估可致轴承磨损/腐蚀/过热并预防性更换轴承）。同品牌同型号 NC 四要素公开案例 0 篇。
- **既有案例复用（旧文件未改）**：`keqiao-zhanglou-pump-station-power-outage-2026`（30-r1）、`hebei-flood-pump-voltage-drop-2017`（30-r3）、`wunan-wwtp-open-phase-2015`（30-r4、30-r19）、`westfalia-ucc450-motor-failure-2021`（30-r5、30-r23、30-r25 旁证、30-r26）、`huang-gang-xinqiaojie-2026`（30-r5 低置信，原文未明确电机轴承）、`tahsis-lift-station-single-phase-2024`（30-r7，原文无噪音，症状缺口）、`huangbeng-shaanxi-reverse-wiring-2022`（30-r8、30-r29）、`zhuhai-xinqing-lift-pump-overheat-2020`（30-r15，跨设备；“叶轮线圈堵塞”原文不标准）、`bkw-shandong-wwtp-noise-2000`（30-r20，跨设备隔声罩通风）、`tulln-wwtp-highwater-pump-2026`（30-r19）、`yangzi-petrochemical-830-bearing-2017`（30-r25）、`yuanling-waterworks-phase-reversal-2023`（30-r29）、`jingong-nitrogen-test-2018`（31-r3）、`anyang-steel-oxygen-cooling-tower-blade-shroud-2014`（31-r5 扩展，旧备注只挂 31-r9）、`aux-sable-cooling-tower-motor-reducer-bearing-2008`（30-r11 扩展，旧备注只挂 30-r9/31-r6）。均为跨品牌/跨型号/跨行业低—极低置信机理旁证，不套数值。
- **挂载结果**：新增 30 次引用（9 新 + 21 既有复用/扩展），加既有 6 次引用共 36 次引用 / 27 篇去重案例，覆盖 29/48 条原因、10/11 条条目：`motor-wont-start` r1/r3/r4/r5；`motor-abnormal-noise` r7/r8/r9/r11；`motor-overheating` r15/r17/r18/r19/r20/r23/r25/r26；`motor-reverse-rotation` r29；`reducer-noise` r1/r2；`fan-drive-vibration` r3/r4/r5/r6；`fan-noise` r9/r10；`water-system-scale-debris` r12；`cold-water-overheat` r13/r17；`excess-drift-loss` r19。仍 19 条原因零案例：30-r2/r6/r10/r12/r13/r14/r16/r21/r22/r24/r27/r28，31-r7/r8/r11/r14/r15/r16/r18；1 条条目整条零案例（`motor-speed-low` 2 原因）。
- **C3 边界**：30-r2 错误接线（黄泵 1 台无法启动是进水，4 台接线错误为反转伴异响，不挂）；30-r6 转子破裂电刷条/电刷环（无案例）；30-r10 电路失衡（无三相不平衡实测案例）；30-r12 转子失衡（安阳为风扇叶轮失衡，非电机转子）；30-r13 风扇碰擦风扇网（安阳为叶片碰擦风筒，属 31-r9）；30-r14 电压错误或不平衡（EMPATH 为电流谐波/低 True PF，不等同电压不平衡）；30-r16 马达转速错误（安阳六级 989 r/min 与设计四级 1470 r/min 不匹配属选型问题，旧备注不挂）；30-r21 线圈绕组错误（无）；30-r22 马达轴弯曲（Westfalia 轴挠度 3～5 mm 为轴承无油抱死后的拆检后果，非初始原因）；30-r24 启动/变速频繁（濮阳为温度报警频繁启动，反向因果）；30-r27 线路压降致终端电压过低（河北仅无法启动，未写转速难升额定）；30-r28 转子电刷条开裂（无）；31-r7 马达失衡（无）；31-r8 减速器轴弯曲（ALLIED 27T 明确未发现轴/联轴器损伤）；31-r11 排污不充分（Novovoronezh 为水化学偏差/补排水方式变化，未明确排污不充分）；31-r14 设计湿球温度过低（无）；31-r15 实际负荷大于设计（无）；31-r16 泵抽量过大（无）；31-r18 配水盆溢流（苏国华《对冷却塔“抽空”、溢水故障的分析与解决办法》，《石油化工建设》2013(3):111–112，维普/豆丁，为并联塔单塔运行冷集水盘“抽空/溢水”，非配水盆溢流且无具名厂/日期，只记边界）；元宝山 4 号冷却水塔改造（内蒙古新闻网 2025-05-16）只写老化/结垢/堵塞/出塔水温高，未明确因果链；某电厂 #16 冷却塔风机电机相间开路报告根因为冷却器隔板焊缝开裂、雨水吸入，非“线圈绕组开路”；某石化四循环 chinaqikan 8974844 匿名厂名；FanTR/BAC/Maya/SKF 通用手册仅边界。
- **检索渠道留痕（C3，8 类）**：①中国城镇供水排水协会 `site:cuwa.org.cn` 冷却塔/风机/循环水 故障 维修 → 无四要素合格案例（汾东推流器稿为搅拌器、不挂）；②开放获取期刊官网《净水技术》《中国给水排水》《给水排水》《工业水处理》→ 无新增合格案例；③水务集团/水司/国资委/水务局/城投 → 无；④机械/环保行业协会与学会 → 无具名冷却塔四要素案例；⑤厂商/维修商/备件商/授权服务商 → ALLIED Reliability（Marley 27T）、Wilcoxon/Aux Sable 既有、pdfcoffee 转载 Aramco 报告、Pulsarlube TVA 技术文、Jilin 新闻等；⑥会议论文/学位论文/专业书 → KNS 2007（HANARO）、NZ Geothermal 2019（Wayang Windu）、Nuclear Energy and Technology 2020（Novovoronezh）、苏国华 2013（边界）；⑦监管/政府档案 → US NRC ML20148R237、ML20215C544；⑧GitHub/通用搜索/多轮中英文关键词（冷却塔 风机 振动/地脚螺栓/联轴器/电机过热/轴承/缺相/叶片螺栓/填料结垢/布水/喷头/漂水/配水盆溢流；cooling tower fan vibration case、Marley cooling tower fan case、cooling tower gearbox bearing noise、motor bearing overgrease wrong grease、cooling tower recirculation case、fill deposits air permeability 等）→ 仅采用上述 9 篇，其余零结果/边界如实记录。
- **文件改动**：新增 9 个 `references/cases/*.md`；修改 9 个 `references/faults/cooling-tower-marley-nc-*.yaml`（motor-wont-start、motor-abnormal-noise、motor-overheating、motor-reverse-rotation、reducer-noise、fan-drive-vibration、fan-noise、water-system-scale-debris、cold-water-overheat）；同步 `README.md`、`SKILL.md`、`references/catalog.yaml`、`docs/audits/cross-brand-audit.md`。
- **合并后全库统计**：案例 378 篇（已引用 332、未挂载 46），引用 1374 次；有案例条目 394/511、原因 991/2121；零原因 1130、整条零案例 117；`validate.py` 511/511、`eval.py` 4165/4165 全过。

## 2026-12-29 任务 109 TEIO ZDY 带式压滤机零案例回补

- **范围**：`belt-filter-teio-zdy` 的 32 条零原因（4 条整条零案例条目 14 条原因 + 5 条部分覆盖条目 18 条原因）；只做 TEIO ZDY 型带式压滤机，不并入龙粤 `longyue-belt-filter`、TEIO HTE3、叠螺、板框、离心脱水机，6.8 Centrifuge Separator 按本机转鼓浓缩机/离心分离器内网处理，不按卧螺离心机扩类。
- **新增案例（1 篇，跨品牌/无型号/无型号级弱旁证）**：`teio-zdy-sichuan-zhongdian-fuxi-2025`（廖世清，四川中电福溪电力开发有限公司，期刊网公开论文页 2025-04-11，原刊题录未显示；污水处理厂 #1、#2 带式压滤脱水机 2 月 1 日—2 月 6 日异常记录；滤布跑偏四因、上滤布集水槽堵塞排水不畅→冲洗疏通）。原文未写品牌/型号，不是 TEIO ZDY，不套任何数值、不计型号级覆盖。
- **主审采纳（17 条次，覆盖 12/32 条零原因）**：
  - 6.1-r1 ← `luoyang-drainage-qw-pump-faults`（空气断路器急停脱扣→不能启动；非漏电/损坏）；
  - 6.1-r4 ← `rexa-s03-xiajiagang-thermal-relay-2011`（热继整定偏低→过载跳闸）、`flygt-3127-suzhou-bicester-thermal-relay-2026`（热继损坏→保护失效；非跳闸停整机）；
  - 6.1-r6 ← `qingxi-top-cover-drainage-fuse-2002`（控制电源保险熔断；非主回路）；
  - 6.2-r1 ← `luoyang-drainage-qw-pump-faults`（缺相报警、泵无法启动）；
  - 6.2-r2 ← `rexa-s03-xiajiagang-thermal-relay-2011`（过载→热继跳闸）、`zhengzhou-xinqu-wwtp-tob52-commissioning-2024`（轴承卡死/负载过大→启动保护跳闸）；
  - 6.2-r3 ← `meishan-sc303-screw-press-2016`（过载/缺相烧毁电机）、`tahsis-lift-station-single-phase-2024`（单相烧毁定子）、`weihui-tangzhuang-surface-aerator-motor-burn-2024`（电机接地线包烧损）；
  - 6.4-r2 ← `xiangban-belt-filter-2002`（气动元件内部密封圈磨损→堵塞/漏气；未明确气缸 O 形圈）；
  - 6.4-r4 ← `teio-zdy-sichuan-zhongdian-fuxi-2025`（光电传感器偏移→感应装置故障；非方向控制阀传感器）；
  - 6.4-r5 ← `xiangban-belt-filter-2002`（气路接口/阀门漏气、老化松动；非气压管破损）；
  - 6.5-r1 ← `eastman-belt-filter-2000`（轴承失效/卡死为多数辊失效根因；未单列纠偏辊/异响）；
  - 6.5-r2 ← `teio-zdy-sichuan-zhongdian-fuxi-2025`（轴承润滑不良→滚筒卡涩；未写异常噪声，主审按成因层弱旁证采纳并保留未写噪声的边界）；
  - 6.9-r2 ← `teio-zdy-sichuan-zhongdian-fuxi-2025`（上滤布集水槽堵塞→排水不畅→冲洗疏通）、`xiangban-belt-filter-2002`（重力区支撑筋条污泥堆积难清洗→滤水通道堵塞；无溢流）。
- **主审驳回/只进 C3 边界**：`zhuhai-jinwan-fgd-belt-filter-2019`（摘要点名珠海/金湾电厂，正文匿名“某电厂”，四要素归属不确定，只进 C3）；`jiangsu-fangyang-dnyb2000-belt-filter-2018`（作者单位江苏方洋水务，正文仅“某厂 1# 带机 DNYB2000-N”，按匿名“某厂”只进 C3）；印尼 PT. XYZ 匿名纺织废水带式压滤机、Alfa Laval 匿名炼厂 Klampress、博联/厦迪亚斯/合肥新林等厂商通用文、EPA 通用设计报告、浙江/DB4401 规范导则、二手故障表均不新建案例、不挂载。`daqing` 的匿名“某厂进口带机限位停机”例子按旧案例边界不复用；6.3-r2/r3、6.4-r3、6.5-r3/r4/r5、6.6-r2/r3/r4、6.7-r1/r2/r4/r5、6.8-r1/r2/r3、6.9-r1 共 20 条原因本轮仍零结果，逐条记录于施工单 C3。
- **文件改动**：新增 `references/cases/teio-zdy-sichuan-zhongdian-fuxi-2025.md`；修改 5 个 `references/faults/belt-filter-teio-zdy-*.yaml`（not-work、drive-motor-mixer-drum-not-work、rectification-roller-not-work、rectification-roller-noise、drain-blockage-overflow）；同步 `README.md`、`SKILL.md`、`references/catalog.yaml`、`docs/audits/cross-brand-audit.md`。
- **合并后全库统计**：案例 379 篇（已引用 334、未挂载 45），引用 1391 次；有案例条目 397/511、原因 1003/2121；零原因 1118、整条零案例 114；`validate.py` 511/511、`eval.py` 4165/4165 全过。

## 2026-12-29 任务 108 立丰 MDS410 叠螺脱水机剩余零案例回补

- **范围**：`lifeng-mds410` 原 23 条零原因（17 条含零原因条目：11 条整条零案例 14 条原因 + 6 条部分覆盖条目 9 条原因；r1、r7、r9、r13、r14、r15、r16、r17、r18、r19、r20、r21、r22、r26、r27、r29、r30、r31、r33、r35、r37、r39、r40）；只做浙江立丰 MDS410 系列叠螺式污泥脱水机，不并入 MDS100/130/200/510/1451、上海同臣 TECH、其他厂家叠螺机或卧螺离心机；只收设备本体故障，不写工艺异常诊断，不套数值、不计型号级覆盖。
- **既有案例复用审查**：`luzhou-luth-screw-press-2024` 原文含水率偏高统计表列“背压板松动”2/12 次，未写固定螺丝松动、无调整/拧紧处置，只作 r22 B 级跨品牌弱旁证；`wenjiang-tech-park-wwtp-feed-optimization-2024` 温江科技园韦斯伐利亚离心机进泥量 >24 m³/h 后上清液含固率升高、降低进泥量改善，只作 r29 跨设备 C 级弱旁证，不挂 r26；`zhikai-chinalco-lw530-separation-2009`（离心机低转速→滤液浊度高）与 `meishan-sc303-screw-press-2016`（螺旋轴纤维缠绕、电气腐蚀/停程序等）不挂本轮 r9/r16–r21/r30，避免把离心机转速或螺旋轴缠绕/电气绝缘腐蚀扩写成 MDS410 同因；`miao-ping-2023`“拧松压板螺丝”是主动调整非螺丝松动，不挂 r22；`daliuta`、`beikouquan`、`xiannvhe`、`lanzhou`、`luoyang-drainage`、`kang-ning` 等既有案例均不满足对应原因四要素，只作边界。
- **新增案例（8 篇，均跨品牌/跨设备/维修商低置信弱旁证）**：`dongguan-fifth-waterworks-timer-relay-2015`（东莞市东江水务第五水厂一期配水泵房 10 kV/800 kW 水泵机组，时间继电器 KT 烧毁或断电后延时断开常闭触点一直闭合，开机断路器合闸即跳闸、备用机组无法开启；增 KA5 改进后故障率降低；只挂 r14，未写时间设定偏差/接触不良）；`siemens-m430-pump-vfd-parameter-mismatch-2025`（旭兴达维修商案例，西门子 M430 30 kW 变频器拖动 17.5 kW 水泵，电机改 25 kW 后未改参数，频率升到 40～43 Hz 受电流限制/报 F0005、压力不达标，按 25 kW 设工作电流后正常；只挂 r15）；`huichuan-md300-vfd-panel-cable-loose-2026`（东莞永兴机电维修商案例，汇川 MD300 面板与控制板连接网线松动，上电有继电器吸合声但面板无显示/时有时无，重新拔插整理后恢复；只挂 r20）；`danfoss-vlt2822-apartment-booster-black-screen-2026`（韩国 SERVO E.N.G 维修商现场案例，公寓增压泵房丹佛斯 VLT2822 主电源正常但 LCP 完全黑屏、泵不能运行，SMPS 电解电容老化致 5 V/24 V 待机缺失，换电容/整修电源板后显示与运行恢复；只挂 r21）；`yangzhou-no1-waterworks-solenoid-microswitch-2026`（扬州国资委官网，长江水务第一水厂臭氧系统 2 号内循环水泵出口电磁阀接收启动指令后不能完全开启、“开到位”信号灯不亮，微动开关弹簧片老化松动，调整凸轮限位后阀门全开、2 号泵自动启动恢复；挂 r35）；`yibin-qingyuan-no5-waterworks-solenoid-valve-2023`（宜宾清源水务官网，五水厂排泥系统直动式电磁阀阀芯锈蚀卡滞、密封圈老化窜水，排泥池底阀不能正常开启或关闭、排泥不畅，改用先导型电磁阀并全部替换后动作灵敏、排泥恢复；挂 r35）；`jinyun-shuangtan-waterworks-valve-body-rupture-2021`（丽水市住建局官网，缙云双潭水厂一期清水池 DN800 进水阀阀体破裂严重漏水，停水更换整只阀门后恢复供水；挂 r40）；`huanggang-no2-waterworks-butterfly-valve-gland-bolt-2024`（黄冈市自来水官网，二水厂取水船 3 号机组蝶阀填料压盖螺丝断裂漏水，关总闸、排水、拆吊更换蝶阀后恢复通水；挂 r40，损坏部位是压盖螺丝非阀体、不挂 r39）。
- **挂载结果**：新增 10 次引用（8 新 + 2 既有复用），覆盖 8/23 条原零原因（r14、r15、r20、r21、r22、r29、r35、r40）；5 条原整条零案例条目脱离整条零案例（timer-setpoint-mismatch、vfd-setpoint-mismatch、vfd-display-off、backplate-gap-off、piping-valve-broken）；MDS410 现 18/24 条条目、25/40 条原因有案例、27 次引用（去重 21 篇案例）、15 条零原因、6 条整条零案例（control-cabinet-light-off、flocculation-tank-sludge-buildup、piping-valve-looseness、timer-stuck、vfd-overheat、vfd-vibration）。其中 r22 为 B 级同功能叠螺机跨品牌弱旁证，其余 9 条为 C 级跨设备/跨行业低置信弱旁证；r14/r15/r20/r21 为维修商/技术论文案例，未写水厂名但不套数值，r35/r40 为水务官网具名水厂案例，均仅作机理旁证、不计型号级覆盖。
- **C3 边界与仍零原因**：r1 电控柜灯不亮-灯泡超寿命（无四要素案例）；r7 电机异常发热-电压太高/低（动力分厂 420 V 仅为多因事故次要因素，且主因高温水/选泵，不挂；Guam 电压不平衡非高/低压）；r9 电机异常杂音-叶轮处异物混入（咸宁王英水厂潜污泵叶轮异物、太原晋阳 4 号吸砂泵叶轮异物均设备结构与症状不匹配，只 C3；梅山螺旋轴纤维缠绕不改写为叶轮）；r13 定时器不动-接触不良（时间继电器 KT 烧毁/断电为 r14，消防泵控制柜通用分析无具体厂/机）；r16 变频器异常发热-频繁启停（西门子论坛 G120 提问无处置、频繁启停导致电机过热，不挂）；r17 变频器异常发热-电压太高/低（无对应 L2）；r18 变频器振动-固定螺丝松动（杭州三科、日本失败学会均为厂商/事故分析非具体 L2）；r19 变频器振动-变频器故障（无对应 L2）；r26 滤缝漏泥太多-进泥太多（梅山系统配置失配只写混合槽溢流/泵频繁启动，非滤缝漏泥；温州排水经验只给定性处置，不挂）；r27 滤缝漏泥太多-螺旋转速太慢（无直接案例）；r30 滤液含固率太高-螺旋转速太慢（帕勒斯坦 Jabal Asfar 中试慢速提高泥饼干度，未测滤液含固率；KUOSI 厂商指南把滤液脏归因于转速过高，与手册方向相反，不硬挂）；r31 电磁阀不动-配线不良（惠州江北水厂为电压波动烧线圈，非配线不良；不挂）；r33 电磁阀不动-闸门关闭（仅 GA 手册通用说明，无 L2）；r37 絮凝混合槽平流管/电极污泥堆积（眉山液位探测杆缠渣非同一部位，原表原因栏“-”照录）；r39 配管阀门松动（封江水厂闸门启闭机连接杆螺栓松动、宜宾法兰螺栓被盗均为非配管阀门，只 C3）；r40 已按“阀门破裂、破损→更换破损处”挂跨设备弱旁证，未补造 MDS410 具体原因。
- **8 类渠道留痕**：①中国城镇供水排水协会 site:cuwa.org.cn（叠螺/脱水机/污泥 故障 维修）→ 无新增合格案例；②开放获取期刊（净水技术 jsjs1982.com、给水排水、中国给水排水、工业水处理）→ 叠螺运行总结、离心机调试、PAM 选型等，可采纳 Wenjiang 复用及边界，无新增 MDS410；③水务集团/水司/国资委/水务局/城投官网 → 新增东莞第五水厂、扬州第一水厂、宜宾五水厂、缙云双潭水厂、黄冈二水厂 5 篇；④机械/环保行业协会与学会 → 无具名 MDS410 故障案例；⑤厂商技术文/维修商/备件商/授权服务商 → 新增西门子 M430、汇川 MD300、丹佛斯 VLT2822 3 篇维修商案例；其余通用 FAQ/匿名维修/备件页只作边界；⑥会议论文/学位论文/专业书 → 叠螺机手册/规范/中试论文，无 MDS410 故障四要素；⑦GitHub → 仅手册/工具/案例库，无 MDS410 具名维修案例；⑧全网多轮中英文检索（叠螺 背压板/滤缝/进泥量/转速/电磁阀/变频器/定时器/电压/指示灯/异物；VFD no display、VFD parameter mismatch、screw press filtrate solids、screw press backplate、timer relay waterworks 等）→ 仅采纳上述 8 篇新增；维修商案例以具体型号+现象+原因+处置四要素收录，未写厂名已在 note 标明。
- **文件改动**：新增 8 个 `references/cases/*.md`；修改 7 个 `references/faults/screw-press-lifeng-mds410-*.yaml`（timer-setpoint-mismatch、vfd-setpoint-mismatch、vfd-display-off、solenoid-incomplete-switch、piping-valve-broken、backplate-gap-off、filtrate-solids-high）；同步 `README.md`、`SKILL.md`、`references/catalog.yaml`、`docs/audits/cross-brand-audit.md`；更新共享施工单 108 C 区。
- **合并后全库统计**：案例 387 篇（已引用 342、未挂载 45），引用 1401 次；有案例条目 402/511、原因 1011/2121；零原因 1110、整条零案例 109；`validate.py` 511/511、`eval.py` 4165/4165 全过。

## 2026-12-29 任务 111 如克 RZGS 转鼓式格栅除污机零案例回补

- **范围**：`ruke-drum-screen` 15 条零原因（4 条整条零案例条目 9 条：motor-no-start r1–r3、motor-reverse r4、fuse-trip r5–r7、bushing-loose r19–r20；2 条部分覆盖条目 6 条：motor-overload r8/r10、spiral-blockage r14/r16/r17/r18）；只做江苏如克 RZGS 转鼓式格栅除污机，不并入南京兰江回转格栅、GSM81830 微滤机、其他厂家转鼓格栅或独立螺旋输送机/压榨机/减速机/控制柜；均不套数值、不计型号级覆盖。
- **既有案例复用审查**：既有 7 篇 ruke 弱旁证仅覆盖 r9/r11/r12/r13/r15/r21/r22，不能用于本轮；全库另复用 4 篇（`yuanling-waterworks-phase-reversal-2023` 挂 r4、`qingxi-top-cover-drainage-fuse-2002` 挂 r5、`xylem-swan-river-3171-2015` 挂 r6、`meishan-sc303-screw-press-2016` 挂 r7），未改旧案例文件。
- **新增案例（5 篇，均跨品牌/跨设备/跨行业 C 级低置信弱旁证）**：`guowang-manao-irrigation-contactor-2025`（国网四川南充蓬安马脑村提灌站 30 kW 机井水泵按启动无反应，交流接触器 C 相端子烧灼、连接螺栓松动、铜触片氧化，换端子+紧固恢复；挂 r3）；`guangming-dairy-motor-fan-2011`（光明乳业一工厂冷却泵电机频繁跳闸/外壳烫/焦糊味，风叶老化碎掉无法散热致局部短路烧坏，换配套电机并重换线圈恢复；挂 r10）；`wenzhou-dongpian-sludge-screw-bending-2017`（温州东片污水厂干污泥无轴螺旋输送机内壁固结泥团→螺旋弯曲变形卡死甚至断裂，改振动给料机+Z 型斗提稳定；挂 r14）；`guanlan-xikeng-waterworks-sludge-screw-buildup-2021`（深圳观澜茜坑水厂污泥无轴螺旋输送机污泥黏性大、出泥槽积泥顶起螺旋、摩擦盖板卡住横梁，改拉料螺旋+移电机+加支架加压板稳定；挂 r20）；`dresden-nuclear-valve-motor-overvoltage-1976`（美国 Dresden 核电站 2/3 号机组 LPCI 阀门 440VAC 铭牌电机在 480VAC 运行高约 9.1%，按 440V 电流选配过载加热器偏小→热过载跳闸，按 480V 电流换大容量加热器；挂 r8）。
- **挂载结果（9 条原因 / 9 次新引用）**：
  - 5-1-r3（接触器接头松动或不动作）← `guowang-manao-irrigation-contactor-2025`；
  - 5-1-r4（接线相序不正确）← `yuanling-waterworks-phase-reversal-2023`（原文为外部电路整改造成供电相序改变→电机反转，非自身接线接错，主审保留为 C 级弱旁证并标注）；
  - 5-1-r5（电气线路短路）← `qingxi-top-cover-drainage-fuse-2002`（仅控制回路短路→控制电源保险熔断，挂 r5 不挂 r1）；
  - 5-1-r6（电机短路）← `xylem-swan-river-3171-2015`（暴雨后受潮→旧泵电机短路，原文未写旧泵品牌型号）；
  - 5-1-r7（电机过载）← `meishan-sc303-screw-press-2016`（停机程序+热继/变频器参数不合理→过载烧毁）；
  - 5-1-r8（主电压超出技术参数5%）← `dresden-nuclear-valve-motor-overvoltage-1976`（电压高于铭牌约 9.1%→电流增大→热过载跳闸；原文整改为加大热过载加热器而非降低电压，不挂 r6/r7）；
  - 5-1-r10（电机风叶坏）← `guangming-dairy-motor-fan-2011`（风叶老化碎掉→散热差→烧坏）；
  - 5-1-r14（螺旋体弯曲）← `wenzhou-dongpian-sludge-screw-bending-2017`（泥团固结→螺旋弯曲变形）；
  - 5-1-r20（物料粘附、堆积在料槽和螺旋体之间）← `guanlan-xikeng-waterworks-sludge-screw-buildup-2021`（出泥槽积泥顶起螺旋）；**未复用被撤下的 `xian-14th-reclaimed-water-plant-screw-press-clog-2025`**。
- **仍零原因（6 条）**：5-1-r1 保险丝熔断、5-1-r2 热继电器跳开、5-1-r16 物料冻结、5-1-r17 衬套松开、5-1-r18 物料挤入料槽与衬套之间、5-1-r19 连接螺钉松动或脱落；无整条零案例条目。r1 宝应日报鱼塘潜水泵家用泵仅 C3；r16 哈尔滨冬季污泥料斗冻结后加装无轴螺旋非螺旋本体冻结，只 C3；r17/r18/r19 无具名四要素 L2。余边界：`xuxingda` 冷却泵热保护跳闸查为绕组断路、`rexa` 热继整定过低非无法起动、`gengche` 粗格栅保险断裂、`yantai` 辛安河格栅更换螺旋/衬板、`yycljd` 岳阳长炼无轴螺旋断裂原因不明、KWS/chemicalprocessing 技术文均只 C3。
- **8 类渠道留痕**：①中国水协 site:cuwa.org.cn → 无新增；②开放期刊官网（净水技术、中国给水排水、给水排水、工业水处理、设备管理与维修）→ 新增温州东片、观澜茜坑 2 篇；③水务/国资委/住建/水司官网 → 本轮无新增合格（国网四川属电力系统，用于 r3）；④机械/环保协会与学会 → sbwx 一汽轿车电压偏低文不适用于 r8，无新增；⑤厂商技术文/维修商 → DYZV 光明乳业 1 篇，其余通用/匿名 FAQ 只 C3；⑥会议/学位/专业书 → 无新增；⑦GitHub → 无；⑧全网多轮中英文检索 → 采纳上述 5 篇新增，其余零结果/边界。
- **文件改动**：新增 5 个 `references/cases/*.md`；修改 6 个 `references/faults/screen-ruke-{motor-no-start,motor-reverse,fuse-trip,motor-overload,spiral-blockage,bushing-loose}.yaml`；同步 `references/catalog.yaml`（ruke note）、`CHANGELOG.md`、`docs/audits/cross-brand-audit.md`、`docs/STATUS.md`（`stats.py --write` 生成）、共享施工单 111 C 区/主审区。
- **任务 111 单独增量与校验**：案例 387→392（已引用 342→347、未挂载 45），引用 1401→1410；有案例条目 402→406/511、原因 1011→1020/2121；零原因 1110→1101、整条零案例 109→105；ruke 8/8 条目、16/22 原因、17 次引用（去重 16 篇）、6 条零原因、0 条整条零案例。`validate.py` 511/511、`eval.py` 4165/4165、`stats.py --check` 通过。工作区另含并行任务 110（景津 KZG-U）未提交改动，`docs/STATUS.md` 现值（396 篇/1429 次/409 条/1031 原因/1090 零/102 整条零）为两项合计；任务 111 未改动任务 110 文件，未提交、未推送（用户全库审计中）。

## 2026-12-29 任务 113 Martin CEMA 散料带式输送机整条零案例回补

- **范围**：`belt-conveyor-martin` 8 条整条零案例条目 / 29 条零原因：accessory-damage 3（r25 c1/c2/c3）、bottom-cover-grooving 3（r18 c1/c2/c3）、cover-checked-brittle 2（r16 c1/c2）、cover-swells 1（r14 c1）、excessive-stretch 5（r8 c1–c5）、fabric-decay 6（r19 c1–c6）、ply-separation 5（r20 c1–c5）、top-cover-grooving 4（r17 c1–c4）；只做 Martin CEMA 散料带式输送机，不并入如克 PD-500、杜安/其他厂家 PD、轻型物流线、滤带、螺旋/刮板/斗提/辊道输送机或独立控制柜/电机；不改其他 12 条部分覆盖条目的剩余 51 条零原因；均不套数值、不计型号级覆盖。
- **既有案例复用审查**：通读既有 21 篇重点候选及该 line 既有案例，只采纳 1 次复用：`changshun-tail-belt-age-hardening-2026` 挂 `cover-checked-brittle` c1/`72-r16-c8`（原文“橡胶表层逐步老化硬化，局部磨损变薄”，长期落煤冲击、物料摩擦、持续高负荷；属覆盖胶表层受磨料/冲击老化硬化，C 级弱旁证；原文未明写“覆盖胶龟裂/变脆”及单一酸/化学品/热/霉/油因子，旧案例文件未改，仅在新 source note 说明）。其余候选不采纳：`daliu`/`songzao`/`xuchang`/`guohua` 的托辊卡死、积料、包胶磨损仅证据下覆盖磨损/磨穿，未写下面胶纵向沟槽或开裂；`jisan` 挡煤皮直接磨损胶带两侧、撕裂，仅边缘磨损/撕裂，未写上面胶纵向沟槽或开裂；`xuchang` 边缘分层附属于接头撕裂/挡煤皮摩擦裂纹，未明确层位与“边缘磨损/破损→分层”，不挂 ply-separation；`huanghua`/`wanli`/`gahe` 等鼓包为硫化接头鼓包/离层，不挂 cover-swells/ply-separation；`guohua` 受热形变伸长伴张紧不足，不属 excessive-stretch 五条原因；`shendong-upper` 承载面局部磨损/露芯为覆盖胶磨损，不挂 cover-checked-brittle/fabric-decay；`wulanmulun`/`jingdezhen`/`ansteel`/`shicaocun`/`datang` 等为撒料/清扫器/导料槽磨损，非本轮原因；`xilinhaote`/`suzhou-1` 卡死、积料未写覆盖胶沟槽/开裂或带芯损伤；`baoyuan` 停机倒转仅人员随石料碰撞溜嘴，无接触附件损坏；`lijialou`/`madiliang` 打滑未写由伸长引起；`guqiao`/`shaoguan` 包胶磨损仅打滑，未写下面胶沟槽/开裂。既有案例文件均未改。
- **新增案例（1 篇，C 级跨品牌弱旁证）**：`pingzhuang-yuanlutu-316-belt-delamination-2025`（国家能源集团报 2025-05-26《走好脚下长征路——记2025年全国劳动模范禹长征》，通讯员赵鹏飞、付泽；同事件另见国家能源集团官网 2020-07-27）。2018 年平庄煤业元宝山露天矿（元露天矿）316 号输煤胶带在重锤张紧装置附近跑偏极为严重，胶带边缘经常与机架摩擦，出现分层现象，严重影响设备安全运行；跑偏主要原因：托辊粘煤、滚筒包胶不均匀及落料点偏移；原跑偏开关仅设机头机尾，中间段异常无法监测；处置：在胶带中段重锤区域两侧加装跑偏开关，形成全线路实时监控网络；后续效果：胶带损伤风险降低 80%、年维护成本减少逾 50 万元、输煤系统连续 5 年“零非停”。原文未写“边缘磨损/破损”字样、未说明分层具体层位、未写该分层胶带修补/更换；仅作“跑偏→边缘与机架摩擦→分层”的 C 级弱旁证。
- **挂载结果（2 条原因 / 2 次新引用）**：
  - `belt-conveyor-martin-cover-checked-brittle` c1 `72-r16-c8`（磨料、酸、化学品、热、霉、油造成损伤）← `changshun-tail-belt-age-hardening-2026`（复用；仅借磨料/冲击/高负荷→覆盖胶表层老化硬化，不借 145 ℃/45 min 硫化参数）；
  - `belt-conveyor-martin-ply-separation` c3 `72-r20-c11`（胶带边缘磨损或破损）← `pingzhuang-yuanlutu-316-belt-delamination-2025`（新增；跑偏致边缘与机架摩擦出现分层，处置为加装跑偏开关，不套 80%/50 万元/5 年等数字）。
- **仍零原因（27 条）**：accessory-damage c1/c2/c3；bottom-cover-grooving c1/c2/c3；cover-swells c1；excessive-stretch c1–c5；fabric-decay c1–c6；ply-separation c1/c2/c4/c5；top-cover-grooving c1–c4。`cover-checked-brittle` c2（储存或搬运不当）仍零。
- **C3 边界与近失候选**：①accessory-damage：`baoyuan` 停机倒转只造成人员随石料下滑碰撞溜嘴、无接触附件损坏；`beltcon` 四矿回流失效飞车损坏液力偶合器/电机（驱动件非与胶带接触附件，且匿名矿）；safehoo“某电厂 0 号甲皮带长期跑偏撕裂”清扫器移位/变形/卷入尾部滚筒但匿名“某电厂”，只 C3；`晋煤靖丰“1·20”`、`林华“1·9”`事故为人员违章/皮带固定伤人，不是接头不良或边缘破损致附件损坏；`中煤 4 上煤 1 米皮带`卡子失效皮带下滑 300 m 无附件损坏；②bottom-cover-grooving：`daliu`/`songzao`/`xuchang`/`guohua` 只证下覆盖磨损/磨穿/托辊卡死/积煤/包胶磨损，未写纵向沟槽或开裂；`煤矿在用钢丝绳芯输送带损伤机理分析`（煤炭科技 2020）表列“下覆盖胶磨损或开裂/托辊不转”为通用技术文、无具体厂/机四要素，只 C3；③cover-checked-brittle：`福达煤业 2026-12-18`（胶带出现裂纹，长期落煤冲击/重载摩擦+卸载滚筒磨损跑偏）未写覆盖胶老化/龟裂/变脆，只 C3；`国电电力酒泉 2020` 5 号乙侧皮带裂纹、起皮、撕边、接头开胶，但未写原因，只 C3；`甘庄煤矿`、`唐家会煤矿`、`岳城煤矿`皮带胶面老化/龟裂为询价/采购公告，只 C3；④cover-swells：`湖北荆门发电 2020` #6A 皮带中间对穿、鼓包夹积煤，为冷修补处鼓包/夹煤且未写覆盖胶起泡原因；`huanghua`/`wanli`/`胜利能源 M813` 为硫化接头鼓包离层，均只 C3；SINOCONVE/暖帘等厂商技术文“覆盖胶鼓包/耐热龟裂”无具名四要素，只 C3；⑤excessive-stretch：`guohua` 受热伸长+张紧不足、`嵩屿电厂 #11` 液压张紧伸缩量过大/张紧系统故障、Pragma CNV 202 张紧小车超行程（匿名煤矿）均非手册五条原因或四要素不全；⑥fabric-decay：`shendong-upper`/`songzao` 只写覆盖胶磨穿露钢丝绳，未写带芯/布层损伤或软斑；`晋煤靖丰`/`东沟煤矿“10·30”` 夹矸石使皮带凸起但未写带芯损伤；`热补技术`（选煤技术 2017）阳煤各矿为面胶/接头/撕裂修补、无带芯老化或软斑原因；⑦ply-separation：`xuchang` 边缘分层未写层位/边缘磨损原因、`huanghua`/`wanli`/`gahe`/`胜利能源 M813` 为接头鼓包离层，均不挂；⑧top-cover-grooving：`济三煤矿选煤厂`（选煤技术 2015）挡煤皮3～5倍磨损胶带两侧并撕裂，无上面胶纵向沟槽/开裂；`神东`（神华科技 2012）承载面局部磨损/露芯，无纵向沟槽或开裂；`鸡西矿业机电总厂`、`枣庄矿业`等刮板/带式通用文只 C3；SINOCONVE 港口装船机裙板磨 8 mm 沟槽属匿名厂商博客，只 C3；`福达煤业` 2018 皮带裂纹/滚筒磨损只 C3；`煤矿在用钢丝绳芯输送带损伤机理分析` 表列“上盖胶边部沟槽—裙边挡板安装不妥”为通用技术文，只 C3。
- **8 类渠道留痕**：①中国水协 site:cuwa.org.cn → 无带式输送机本轮原因案例；②开放期刊官网（选煤技术、煤炭科学技术、煤炭加工与综合利用、中国给水排水、给水排水、工业水处理）→ 选煤技术 2015 济三煤矿挡煤皮磨损、选煤技术 2017 热补技术阳煤各矿修补、神华科技 2012 神东磨损机理只作 C3 边界，无四要素直接案例；③水务/国资委/住建/水务局/城投及国企官网 → 新增平庄元宝山露天矿 316 号胶带分层 1 篇；福达煤业、酒泉公司、荆门发电、胜利能源 M813 只作边界；④机械/环保/煤炭行业协会与学会（coalchina、sbwx、cgmia 等）→ 仅通用技术文/培训讲义，无具名四要素；⑤厂商技术文/维修商/服务商（Martin、Kinder、SINOCONVE、Huatao 等 conveyor belt cover grooving/frozen idler 指南）→ 仅匿名/通用培训/厂商博客，只 C3；⑥会议/学位/专业书 → 无具名四要素；⑦GitHub → 无公开具名维修案例；⑧全网多轮中英文检索（Martin conveyor、CEMA belt conveyor、conveyor belt cover grooving/top cover grooving/bottom cover grooving、cover cracked brittle、cover blisters、belt excessive stretch/elongation、fabric decay、ply separation、delamination、frozen idler、material buildup、pulley lagging worn、skirt board、belt rollback、under-belted、dual pulley differential、convex vertical curve、belt storage handling；中文：覆盖胶鼓包/起泡/龟裂/变脆/老化、上/下覆盖胶纵向沟槽/开裂、托辊卡死、积料、包胶磨损、导料槽裙板、胶带伸长/张紧行程、层间分离/脱层、带芯开裂/软斑、胶带倒转、接头卡子、边缘破损等）→ 仅采纳新增 1 篇（平庄元露 316）+ 既有复用 1 篇（changshun），其余零结果或 C3 边界。
- **文件改动**：新增 `references/cases/pingzhuang-yuanlutu-316-belt-delamination-2025.md`；修改 `references/faults/belt-conveyor-martin-cover-checked-brittle.yaml`（c1 加 changshun 复用）、`references/faults/belt-conveyor-martin-ply-separation.yaml`（c3 加 pingzhuang 新增）；`references/provenance.yaml` 登记新案例；同步 `references/catalog.yaml`（martin note）、`CHANGELOG.md`、`docs/audits/cross-brand-audit.md`、`docs/STATUS.md`（`stats.py --write` 生成）、共享施工单 113 C 区/主审区。
- **任务 113 单独增量与校验**：案例 389→390（已引用 335→336、未挂载 54），引用 1039→1041；有案例条目 351→353/511、原因 815→817/2121；零原因 1306→1304、整条零案例 160→158；Martin 19/25 条条目、37/115 条原因、62 次引用（去重案例 35 篇）、78 条零原因、6 条整条零案例（22 条原因）。`validate.py` 511/511、`eval.py` 4165/4165、`stats.py --check` 全过；同品牌同型号 Martin 四要素公开案例 0 篇，均不套数值、不计型号级覆盖。

## 2026-12-29 任务 114 Grundfos SMART Digital S DDA 全系列零案例回补

- **范围**：`dosing-pump-grundfos-dda` 当前 19 条涉及零原因条目 / 47 条零原因（15 条整条零案例 34 原因 + 4 条部分零案例 13 原因）；只做 DDA 7.5-16/12-10/17-7/30-4（AR/FC/FCM），不并入 ProMinent Sigma/2 Basic S2Ba、Grundfos DDC/DDE/DDA XL/DMH、其他厂家计量泵或独立控制柜/传感器/加药系统；不改既有已覆盖原因引用与未涉及条目。
- **既有案例复核**：仅复用 `maple-lodge-stp-ferric-dosing-clogging-2016`（未改旧文件）挂 `cavitation-warning` c1/c2/c3：原文明确泵吸入管线和阀件堵塞（“Clogging occurred in the pump suction line and valves”）、隔膜泵吸入/排出侧单向阀在含颗粒硫酸铁中易堵塞、泵吸入口高于 60 m³ 罐底约 2 m，罐位低于 2 m 时需提升更浓硫酸铁并触发报警/堵塞；按 9.2.6 三条物理原因作 C 级跨品牌弱旁证；不挂 9.2.6-r4 粘度（原文只写浓度变化），不挂 9.2.5/9.2.4（无 DDA 电子报警）。其余 10 篇既有案例不新增：anqing-no2 仅既有 9.2.3-r3（背压阀损坏不改写为排放阀阻塞）；Crossmolina 仅 9.2.4-r3（另一台泵 discharge leak 不跨泵混挂）；jinyang 无渗漏原文；lanzhou 仅既有低流量/不规则计量；rathangan/smear 无低差压报警；sanhe 积气在阻尼器；south-uist 低液位进气气锁非气蚀/空箱；xian-jingfa 气泡在 Y 型过滤器；xiaolan 仅既有阀堵塞。
- **新增案例（2 篇，C 级跨品牌弱旁证）**：
  - `pangnirtung-wwtp-diaphragm-leak-2024`（Nunavut Water Board 公共登记册第三方工程顾问现场总结报告，EXP Services Inc.，Project No. FRE-00232735-A5，2024-02-06，现场访问 2023-09-19 至 09-28）：加拿大 Pangnirtung 污水处理厂加药泵老旧，原文“the dosing pump is old and has an intermittent leak behind the pump diaphragm (leakage hole)”；挂 `drain-leak` c1 / 9.1.4-r1 计量隔膜损坏→排水口泄漏液体；未拆机确认隔膜破裂形态，不挂 9.1.5（未写计量头螺丝/阀未拧紧）、不挂 9.2.x；同报告吸入口 foot/check 阀可能关闭不严（可能轻微开裂）致引液不良、除氟泵排出侧裂纹只作 C3 边界。
  - `mt-buller-chlorine-dosing-gas-lock-2021`（Alpine Resorts Victoria 官网公开年度报告，Mount Buller and Mount Stirling Alpine Resort Management Board，2020-21，2021-05-09）：2021-01-18 Telephone Box Junction 样品初检 E. coli 12 org/100 mL 后调查，根因为氯加药泵气锁（gas lock），提高脱气设定（degas setting）降低复发；挂 `bubble-warning` c2 / 9.2.5-r2 对计量介质充分脱气（原文含义：介质脱气不足→泵内气锁）；原文未写“气泡警告”字样、未写 DDA-FC/FCM 或计量头、未写品牌型号，不挂 9.2.5-r1/r3、不挂 9.2.6，不套 E. coli/余氯/75 m/5 kL 等数值。
- **挂载结果（5 条原因 / 5 次新引用）**：
  - `pump-grundfos-dda-cavitation-warning` c1/9.2.6-r1 ← `maple-lodge-stp-ferric-dosing-clogging-2016`（复用）；
  - `pump-grundfos-dda-cavitation-warning` c2/9.2.6-r2 ← `maple-lodge-stp-ferric-dosing-clogging-2016`（复用）；
  - `pump-grundfos-dda-cavitation-warning` c3/9.2.6-r3 ← `maple-lodge-stp-ferric-dosing-clogging-2016`（复用）；
  - `pump-grundfos-dda-drain-leak` c1/9.1.4-r1 ← `pangnirtung-wwtp-diaphragm-leak-2024`（新增）；
  - `pump-grundfos-dda-bubble-warning` c2/9.2.5-r2 ← `mt-buller-chlorine-dosing-gas-lock-2021`（新增）。
- **仍零原因（42 条）**：整条零案例 12 条 26 原因（bus-error-alarm 1、discharge-valve-leak-warning 4、ebox-fault-alarm 2、flow-deviation-warning 2、high-flow 2、liquid-leak 2、maintenance-due-warning 1、motor-blocked-alarm 5、pressure-sensor-warning 3、sensor-signal-alarm 1、suction-valve-leak-warning 2、water-shortage-alarm 1）；部分覆盖 6 条 16 原因（bubble-warning 剩 c1/c3 2、cavitation-warning 剩 c4 1、low-differential-alarm 剩 c1/c2/c4/c5 4、low-flow 剩 c5/c8/c9/c10 4、no-suction 剩 c2 1、overpressure-alarm 剩 c1/c2/c4/c5 4）。
- **C3 边界与近失候选**：Tomich 9.1.1-r1 已撤不重挂（负压头虹吸未直接写入口压力高于背压）；anqing-no3 对 DDA 仅 C3；太原晋阳污水厂泵体隔膜破损“极易引起药剂渗漏”为隐患非已漏；Pangnirtung foot/check 阀轻微开裂无泄漏/报警原文，不挂 9.2.7；Assynt WTW 2023（错误软件设定过投非校准错误）、Assynt 2024（石灰泵堵塞反压无排放阀阻塞报警）、Tullich 2020（污泥堵塞非粘度）、Clatto 2025（吸入需求阀故障气锁无气泡警告）、Afton 2020（压力开关/液位传感器故障非 DDA 压力传感器/4-20mA）、Craighead 2021（流量开关短路非 4-20mA/总线）、Kiltimagh 2022（分析仪试剂堵塞）、G.E. Booth WRRF 2025（SBS 泵隔膜故障无流量已属既有 low-flow c2 机理）均只 C3；Loch Calder 错装脱气头气锁无气泡警告/品牌只 C3；曹寨水厂改造概述、Blue-White St. Helens 频繁泄漏（无部位/紧固原因）、SINOCONVE/厂商技术文/手动 FAQ/论坛/采购公告只 C3。
- **8 类渠道留痕**：①中国水协 site:cuwa.org.cn 及省级水协 → 无命中；②开放期刊官网（净水技术 jsjs1982.com、中国给水排水、给水排水、工业水处理、水处理技术等）→ 仅设计/设备配置文，无故障四要素；③水务/国资委/住建/水务局/城投及水务集团官网 → 晋阳污水厂（隐患）、曹寨水厂（改造概述）只 C3；④机械/环保/煤炭行业协会与学会（cgmia 泵业分会、sbwx 等）→ 仅产品/知识合集；⑤厂商技术文/维修商/服务商（Grundfos、Blue-White、SINOCONVE、Pumps & Systems 等）→ 通用技术文/FAQ 只 C3；⑥会议/学位/专业书 → 无具名四要素；⑦GitHub → 无 DDA 公开故障记录/工厂数据；⑧全网多轮中英文检索（Grundfos DDA alarm/troubleshooting/E-Box/motor blocked/flow deviation/calibration/pressure sensor/4-20mA/fieldbus/bubble warning/cavitation/maintenance due；diaphragm metering pump diaphragm rupture leak/overpressure/airlock/low differential/suction valve leak/discharge valve leak；中文：DDA 计量泵 报警/隔膜破损/排水口漏液/计量头螺丝/阀门泄漏/缺药/气泡/汽蚀/低差压/过压/校准/压力传感器/电机堵转/总线/E-Box/维护到期；另查 DWQR、EPA Ireland、Alpine Resorts Victoria、Nunavut Water Board 等公开监管/水务档案）→ 新增 2 篇（Pangnirtung、Mt Buller）+ 复用 1 篇（Maple Lodge），其余零结果或 C3 边界。
- **文件改动**：新增 `references/cases/pangnirtung-wwtp-diaphragm-leak-2024.md`、`references/cases/mt-buller-chlorine-dosing-gas-lock-2021.md`；修改 `references/faults/pump-grundfos-dda-cavitation-warning.yaml`（c1/c2/c3 加 Maple Lodge 复用）、`pump-grundfos-dda-drain-leak.yaml`（c1 加 Pangnirtung）、`pump-grundfos-dda-bubble-warning.yaml`（c2 加 Mt Buller）；`references/provenance.yaml` 登记 2 篇新案例；同步 `references/catalog.yaml`（DDA note）、`CHANGELOG.md`、`docs/audits/cross-brand-audit.md`、`docs/STATUS.md`（`stats.py --write` 生成）、共享施工单 114 C 区/主审区。
- **任务 114 单独增量与校验**：案例 390→392（已引用 336→338、未挂载 54），引用 1041→1046；有案例条目 353→356/511、原因 817→822/2121；零原因 1304→1299、整条零案例 158→155；DDA 21 条条目、18/60 条原因有案例、24 次引用（去重 13 篇）、42 条零原因、12 条整条零案例（26 条原因）。`validate.py` 21/21 + catalog + provenance、`eval.py --series dosing-pump-grundfos-dda` 133/133、`stats.py --check` 已过；同品牌同型号 DDA 四要素公开案例仍 0 篇，均不套数值、不计型号级覆盖。

---

## 任务 117 NETZSCH NEMO NM BY 最终审计回退：2 条挂载撤回，2 篇降为 C3 边界（2026-12-29）

- **最终裁决**：C1 新增合格案例 0 篇；C2 挂载 0 条（原 2 条均驳回）；已覆盖原因维持 27 条；63 条零原因全部维持零结果；新增型号级覆盖 0。
- **驳回明细**：
  - `qingcheng-shale-espcp-stator-swelling-jam-2024` → 原拟挂 `screw-pump-netzsch-nemo-nm-by-stuck` c3/8-r6：原文只写“电潜螺杆泵”，无具体型号/系列；为庆城油田页岩油水平井群场级多井汇总，非单起事件；原刊 PDF 版面未取得，逐字引文仅来自第三方转载页（未与原刊核对）。按任务 117 红线不进 C2，降为 C3 边界材料。
  - `daqing-glb200-stator-swelling-current-2016` → 原拟挂 `screw-pump-netzsch-nemo-nm-by-drive-overload` c6/8-r6：原文仅电流由 8~9 A 升至 11~12 A，未给额定电流，未写驱动过载/跳闸/电机过热，不成立 `drive-overload` 现象；且只有检泵判断与选胶对策，无更换/调整后复测或处置结果。按任务 117 红线不进 C2，降为 C3 边界材料。
- **回退结果**：
  - `references/faults/screw-pump-netzsch-nemo-nm-by-stuck.yaml` 移除 c3 的 `qingcheng-shale-espcp-stator-swelling-jam-2024` 引用；
  - `references/faults/screw-pump-netzsch-nemo-nm-by-drive-overload.yaml` 移除 c6 的 `daqing-glb200-stator-swelling-current-2016` 引用；
  - 两篇 `references/cases/` 文件保留为未挂载 C3 边界材料（不作合格案例引用，不计覆盖）；`references/provenance.yaml` 注记“最终审计不挂载”；`references/catalog.yaml` note 同步刷新统计与结论。
- **NETZSCH 系列现状**：11 条条目 / 90 条原因中 27 条有案例、39 次引用（去重 23 篇）、63 条零原因、1 条整条零案例（`unstable-flow`，4 原因）；既有 23 篇案例逐篇复核无可新增复用。
- **任务 115 一致性核对**：当前库内任务 115 已是 `huang-jie-2001` 的 `pump-flygt-3312/3356/3306-trip` c5 各 1 条（期刊论文跨品牌弱旁证），未发现 `chengdu-xiaojiache-np3315-overload-2025` 引用或该案例文件；无需再回退任务 115。
- **文件改动**：上述 2 个 fault YAML、2 篇 case 边界标注、`references/provenance.yaml`、`references/catalog.yaml`、`CHANGELOG.md`、`docs/audits/cross-brand-audit.md`、`docs/STATUS.md`（`stats.py --write` 刷新）、共享施工单 117。
- **校验**：`validate.py` 511/511、`eval.py --series netzsch-nemo-nm-by` 144/144、全量 `eval.py` 4165/4165、`stats.py --check`、`git diff --check` 通过。

---

## 2026-12-29 任务 119 Martin 散料带式输送机剩余零案例回补

- **范围**：`belt-conveyor-martin` 原 78 条零原因（25 条条目 / 115 条原因，其中 6 条整条零案例 / 22 条原因）；只做 Martin CEMA 散料带式输送机，不并入其他厂家、轻型物流线、滤带、螺旋/刮板/斗提/辊道输送机或独立控制柜；不回改任务 113 已覆盖的 37 条原因；全部不套数值、不计型号级覆盖。
- **既有案例复用审查**：通读该 line 既有案例及 34 篇重点候选，0 篇可新增复用：`lijialou-main-incline-start-slip-2018` 为液压张紧低致启动打滑，不能证明配重过轻，不挂 `slip-on-starting` c1；`thuddungra-ps25-chute-blockage-2023` 是清堵作业伤人，不能反证“应急抢修造成溜槽堵塞”，且既有已挂打滑/夹料；`songzao-9-27-conveyor-fire-2021` 是撒煤掩埋卡死托辊摩擦起火，未写给料不当/缓冲层缺失/相对速度过大，不挂 `excessive-belt-wear`；其余 31 篇无对应零原因落点。
- **新增案例（10 篇，均 B 级低置信跨品牌/跨行业/无型号机理旁证）**：
  - `brelko-samancor-doornbosch-side-loading-edge-damage`（Brelko 项目案例页，Samancor Doorn Bosch 铬选厂 CV-10 侧向给料导致胶带边缘损伤，页面无日期）：`edge-wear` 72-r13-c26（侧向给料）、`whole-line-runoff` 72-r2-c26（侧向给料）；
  - `martin-luling-coal-misalignment-edge-wear`（Martin Engineering 案例页，淮北矿业芦岭矿选煤厂输煤带机，物料粘结积料致跑偏、边缘磨损，页面无日期）：`edge-wear` 72-r13-c21（物料粘结积料）；
  - `hami-power-plant-tail-loading-runoff-2024`（黄德华，中煤哈密发电设备维护部，期刊网 2024-06-14 技术文章，未显示正式刊名/卷期）：`tail-pulley-runoff` 72-r1-c17（给料不当、撒料）；
  - `tata-steel-jamshedpur-pipe-conveyor-breaker`（Tata Steel India，ASQ/ASQRD 公开案例研究 PDF，路径 2023-02，管带机 breaker 中断）：`fabric-decay` 72-r19-c5（缓冲层缺失/不足）；
  - `namakwa-sands-dcc-drive-overload-splice-2015`（Beltcon 18 会议论文 B18-06，2015-08，Graham Spriggs/LSL Tekpro）：`vulcanized-splice-separation` 72-r10-c13（张力过大）；
  - `minera-spence-cv004-belt-stretch-fire-2023`（智利阿塔卡马大学 2023 工程学位论文，Camila Acuña Guzmán）：`excessive-stretch` 72-r8-c10（驱动选型带强不足/under-belted；注意论文对“配重触地”写未能核实、保护响应迟滞为直接原因，note 已保留）；
  - `rtc-luka-leget-slip-idler-buildup-2021`（IMK-14 27(2021)1 论文，Dragan Živanić 等）：`belt-slip` 72-r6-c7（配重过轻）、`specific-idlers-runoff` 72-r5-c21（物料粘结积料）；
  - `martin-marietta-hunter-cement-b06-gouging-2014`（CemenTürk 英文版转载 Martin Engineering 案例研究，事件 2014，页面更新 2022-12-30）：`top-cover-grooving` 72-r17-c12（物料或接头受冲击过大）、`bottom-cover-wear` 72-r12-c20（胶带与滚筒之间夹料）；
  - `msha-fairfax-no3-spillage-switch-2002`（MSHA 官方非伤亡矿井火灾事故报告，Fairfax Mining Co. #3 Mine，2002-09-16）：`lumps-spillage` 72-r23-c35（监测装置失效）；
  - `msha-jim-walter-no7-spillage-switch-2004`（MSHA 官方死亡事故报告，Jim Walter Resources No.7 Mine，Fatality #8，2004-04-22）：`lumps-spillage` 72-r23-c35（同一原零原因第二案例，仅用于监测开关停用，不写“大块煤”）。
- **挂载结果（12 条原因 / 13 次新引用）**：`edge-wear` 72-r13-c26 ← brelko；`edge-wear` 72-r13-c21 ← luling；`whole-line-runoff` 72-r2-c26 ← brelko；`tail-pulley-runoff` 72-r1-c17 ← hami；`fabric-decay` 72-r19-c5 ← tata；`vulcanized-splice-separation` 72-r10-c13 ← namakwa；`excessive-stretch` 72-r8-c10 ← spence；`belt-slip` 72-r6-c7 ← rtc；`specific-idlers-runoff` 72-r5-c21 ← rtc；`top-cover-grooving` 72-r17-c12 ← hunter；`bottom-cover-wear` 72-r12-c20 ← hunter；`lumps-spillage` 72-r23-c35 ← fairfax、jim-walter。
- **仍零原因（66 条）**：整条零案例 3 条 7 原因（`accessory-damage` 3、`bottom-cover-grooving` 3、`cover-swells` 1）；部分覆盖条目剩余 59 条原因。全部维持零结果，未硬挂。
- **8 类渠道留痕**：①中国水协 site:cuwa.org.cn → 无 Martin 本轮原因案例；②开放期刊官网（选煤技术、煤炭科学技术、煤炭加工与综合利用、中国给水排水、给水排水、工业水处理等）→ 仅通用/非四要素或非本轮原因，只 C3；③水务/国资委/住建/水务局/城投及国企官网 → 仅边界材料；④机械/环保/煤炭行业协会与学会 → 无具名四要素；⑤厂商技术文/维修商/服务商（Martin、Brelko、Kinder、ASGCO 等）→ 采纳 brelko、luling 2 篇，其余匿名或非单起只 C3；⑥会议/学位/专业书 → 采纳 Beltcon 18 Namakwa、阿塔卡马大学 Spence、Tata Steel/ASQ 案例研究、IMK-14 RTC 4 篇；⑦GitHub → 无公开具名维修案例；⑧全网多轮中英文检索（side loading edge damage、material buildup misalignment、tail loading spillage、fabric decay/carcass damage、splice separation tension、belt stretch under-belted、slip counterweight too light、idler buildup runoff、top cover gouging impact、bottom cover trapped material、spillage switch monitoring failure 及中文对应词）→ 采纳 Hami、2 篇 MSHA 等，其余零结果或 C3 边界。
- **C3 边界与近失候选**：Fairfield Quarry RSHQ 2018（给料槽过充满，未证明胶带过载）、Martin Witbank（客户匿名）、Pooley/NIBA 配重过重（匿名 plant+行业通讯）、IJRASET EP-UHR belt joint（无厂名）、Beltcon B18-05（陶瓷包胶缺片无具名单一事故）、B21-03（东非匿名水泥厂）、B8-02 runback（损坏驱动部件非附件/撒料）、首阳山发电（未定位机头滚筒）、Fenner Northern Star（未定位特定托辊）、Martin Brennand Cimentos（偏载非侧向给料）、Tata Steel Joda East（未归因侧向给料/单侧受拉）、ASGCO Southwest（匿名）等均不挂载。
- **文件改动**：新增上述 10 篇 `references/cases/*.md`；修改 11 个 `references/faults/belt-conveyor-martin-*.yaml`；`references/provenance.yaml` 登记 10 条；同步 `references/catalog.yaml`（Martin note）、`CHANGELOG.md`、`docs/audits/cross-brand-audit.md`、`docs/STATUS.md`（按干净基线 `stats.py --write` 生成）、共享施工单 119 C 区/主审区。工作区另有未提交 Fudi 旧改动，不纳入本次提交。
- **任务 119 单独增量与校验**：案例 394→404（已引用 338→348、未挂载 56），引用 1049→1062；有案例条目 359→362/511、原因 825→837/2121；零原因 1284、整条零案例 149；Martin 22/25 条条目、49/115 条原因有案例、75 次引用（去重 44 篇）、66 条零原因、3 条整条零案例（7 原因）。`validate.py` 511/511、`eval.py --series belt-conveyor-martin` 174/174、`stats.py --check`、`git diff --check` 通过；同品牌同型号 Martin 四要素公开案例 0 篇，均不套数值、不计型号级覆盖。

---

## 2026-12-30 任务 120 Xylem Flygt N3531 零案例回补

- **范围**：`flygt-3531`（N3531 单型号，5 条条目 / 23 条原因）原 22 条零原因；只做 N3531，不并入 C3531 或其他 Flygt N 型号；不回改既有已覆盖的 `low-flow` c7；全部不套数值、不计型号级覆盖。
- **C 岗结果**：新增 0 篇；提出 6 条复用既有案例的弱旁证建议（C2-01–C2-06），并记录 8 类渠道检索留痕与 C3 边界；16 条零原因维持零结果。
- **主审裁决（采纳 5 条、退回 1 条）**：
  - C2-01 `taishan-crf-pump-overload-2023` → `pump-flygt-3531-trip` c4/7.4：核电站 CRF 潜水泵 2CRF1270PO 两个月内多次启动十多分钟后跳闸、控制柜过载报警，额定 55A、实际 84A，直接支持“相电流数值过大→过载保护跳闸”；跨行业/跨品牌 B 级弱旁证，不借核电工况/数值/车削叶轮处置，不扩挂其他原因。
  - C2-02 `huang-jie-2001` → `pump-flygt-3531-trip` c5/7.4：泰安市污水处理厂 Hidrostal H12K-MD1 离心螺旋式潜污泵运行一天即跳闸，实测绕组相间/对地绝缘均不达标；与 Flygt 3306/3312/3356 既有 trip c5 挂载口径一致，跨品牌 A 级弱旁证，不套绝缘数值或干燥工艺；挂后 5 处达 2–5 上限。
  - C2-03 **退回 C3**：`taiyuan-fendong-check-valve-reverse-2025` 原文“逆止阀突发故障，并且伴有电机倒转”未写相序接错/接线反向，反转由止回阀故障伴生，与 low-flow c1“叶轮转向错误（调相对线）”机理不等同，不写入 YAML。
  - C2-04 `flygt-3127-wenzhou-feiyun-pipe-repair` → `pump-flygt-3531-low-flow` c5/7.5：瑞安飞云 1 号污水泵站 3 台潜水泵出水管破损、污水输送和处理效率大幅下降，更换出水管后运行平稳；跨品牌 B 级部分满足，明确为管体破损换整管、非接头泄漏/堵漏，不套数值；挂后 4 处。
  - C2-05 `jiuquhe-lift-pump-impeller-wear-2020` → `pump-flygt-3531-low-flow` c6/7.5：重庆九曲河污水处理厂提升泵（论文未写品牌/型号/泵型）叶轮口缘磨损、与密封环间隙变大，提升效率降低、振动增大、无法正常运行；耐磨钢圈修复恢复尺寸；跨品牌 B 级弱旁证，不套 0.25–1.10 mm/3–5 mm/2205 等参数；挂后 3 处。
  - C2-06 `jiande-civil-defense-pump-discharge-pipe-fracture-2022` → `pump-flygt-3531-wont-stop` c1/7.2：建德市人防自建工程 1 号排水泵 24 小时运转、集水井水位几乎没有下降、出水管上部大量回流，排出管焊接部位断裂/接口破损，抢修 2 小时后恢复；跨行业/跨品牌 B 级弱旁证，只挂 c1、不与 low-flow c5 双挂，不套 2 小时/24 小时数值；挂后 2 处。
- **仍零原因（17 条）**：`no-start` c1–c4（4）、`wont-stop` c2–c3（2）、`rapid-cycle` c1–c2（2）、`trip` c1/c2/c3/c6/c7（5）、`low-flow` c1/c2/c3/c4（4）；整条零案例 2 条（`no-start` 4、`rapid-cycle` 2）。`rexa-s03-xiajiagang-thermal-relay-2011`（9 处）、`tongliao-pump-station-2020`（8 处）、`yuanling-waterworks-phase-reversal-2023`（13 处）、`taiyuan-fendong-impeller-2026`（6 处）等因超 2–5 条上限不启用；`xian-ning-2020`（5 处）达上限不启用；`trip` c1 维持零。
- **文件改动**：修改 `references/faults/pump-flygt-3531-trip.yaml`、`pump-flygt-3531-low-flow.yaml`、`pump-flygt-3531-wont-stop.yaml`（各追加 case source，共 5 次引用）；同步 `CHANGELOG.md`、`docs/audits/cross-brand-audit.md`、`docs/STATUS.md`（按干净基线 `stats.py --write` 生成）、共享施工单 120 主审区；无新增案例、无 provenance/catalog 改动。
- **任务 120 单独增量与校验**：案例 406 篇不变（已引用 350、未挂载 56），引用 1074→1079（期刊/会议论文 +3、政府/水务/国企/协会官方材料 +1、行业媒体/门户/自媒体 +1）；有案例条目 362→364/511、原因 849→854/2121；零原因 1272→1267、整条零案例 149→147；Flygt 3531 6/23 条原因有案例、6 次引用（5 条跨品牌/跨行业弱旁证 + 既有 low-flow c7）、17 条零原因、2 条整条零案例；同型号 N3531 四要素公开案例 0 篇。`validate.py` 511/511、`eval.py --series flygt-3531` 169/169、全量 `eval.py` 4165/4165、`unknown_diagnose.py --check` 22/22、`unknown_diagnose.py --check-paths` 2291/2291（425 终点）、`stats.py --check`、`git diff --check` 通过。

---

## 2026-12-30 任务 121 徐州泰默 LS 型有轴螺旋输送机全零案例回补

- **范围**：`screw-conveyor-ls-ramsey` 7 条条目 / 22 条原因（`5-r1`–`5-r22`），原全部零案例；只做泰默（原拉姆齐）LS100–LS1250 有轴螺旋输送机，不并入杜安 WLS 无轴、GX/LSJ/TLSS 其他厂家、刮板/皮带/给料螺旋或其他厂家 LS；不回改已覆盖条目；全部不套数值、不计型号级覆盖。
- **既有案例复核**：仅采纳 1 次复用 `petrorabigh-cooling-tower-gearbox-2010` 挂 `gearbox-noise` c2/`5-r13`：既有案例明确 six gearboxes removed due to high internal noise…且拆检见 pinion gear teeth are worn out and damaged、最大接触斑点仅约 60%，与 LS“轴承或齿轮过度磨损→噪声”机理一致；只追加 LS source、不改既有案例文件与原引用。其余既有案例不新增：`shida-shenghe-hwd100-40-bearing-gear-noise-2008` 为泵用同步齿轮箱断齿非减速器；`aux-sable-cooling-tower-motor-reducer-bearing-2008` 无噪声/油温高；`fushilan-gearbox-joint-2022` 匿名水泥厂罗茨风机齿轮箱结合面渗漏；`wulumuqi-ganquanbao-pac-mixer-reducer-bearing-2024` 仅轴承磨损无噪声；`league-city-swrf-step-screen-gearbox-2025` 无内部拆检；`anqing-san-shuichang-vertical-mixer-motor-bearing-2023` 为搅拌器电机轴承异响；`luohe-shanan-aeration-motor-overheat-2025` 为曝气机夏季高温；其余无对应零原因落点。
- **新增案例（7 篇，均 B 级低置信跨行业/跨设备/非 LS 型号弱旁证）与挂载结果（8 条原因 / 5 个条目 / 9 次新引用）**：
  - `ls-ramsey-huanghua-port-bm4-gearbox-oil-seal-2019`（刘鹏岩，国家能源集团网站黄骅港务 2019-02-14）→ `gearbox-leak` c1/`5-r10`：BM4 皮带机驱动减速机长期运行，粉尘、水汽进入致输出轴与油封磨损，油封老化变形、漏油，实际完成油封更换；跨设备弱旁证，不套油封型号/周期/漏油量；正文另有“安装新的减速机”措辞，note 已注明不能确认仅换油封，且不挂 c2。
  - `ls-ramsey-jidong-cement-mill-reducer-noise-2020`（董保军，《中国水泥》2020(3):90–92）→ `gearbox-noise` c1/`5-r12`（齿轮副啮合接触不好、偏载，修齿调啮合后无异常噪音）与 c4/`5-r15`（高速轴轴承游隙过大、超差 0.20 mm，更换轴承；原文称游隙而非 LS 轴向间隙，不把数值等同）；同案例同条目挂两条并列原因，各有独立逐字句，主审采纳双挂；不套 0.20 mm、1.2–2.5 mm/s 等数值。
  - `ls-ramsey-wu-xinfu-bevel-gearbox-noise-2016`（吴新甫，《水泥》2016(8):51）→ `gearbox-noise` c2/`5-r13`：SJ 公司生料工段 NSE1000 提升机 FLENDER B3HH14D-90 减速机带载运行出现节奏性低沉啸叫，拆检二级齿轴两圆锥滚子轴承滚子、滚道磨损严重并更换；单位原文匿名为 SJ 公司，note 已注明；不挂 c1/c4/c5。
  - `ls-ramsey-shijiazhuang-metro-shield-reducer-gear-2023`（王明亮等，中天重工署名技术文章，本溪冶金轴承网站 2023-06-20 转载）→ `gearbox-noise` c5/`5-r16`：石家庄地铁盾构中驱螺旋机减速机内部异响、机体发热、运转不畅，拆检密封严重磨损、泥沙进入、齿轮损坏，清理后更换备用齿轮；跨行业弱旁证，不套盾构唇形密封/EP2/HBW 油脂/注脂孔数量；不挂漏油 c1（隧道内未换唇形密封）、不挂杂物 c3（泥沙非金属）；原刊名/卷期缺失，note 已注明。
  - `ls-ramsey-shandong-donghua-elevator-reducer-oiltemp-2021`（娄岩文，《中国设备工程》2021年9月(上):266–267）→ `gearbox-overheat` c1/`5-r17`：水泥粉磨站熟料提升机减速机在用 CKD320 齿轮油不适配高温工况，夏季油温超 70℃、轴承超 80℃，换 BESLUX GEARSINT 320 合成油并改造润滑系统后油温/轴承温度普遍降低约 10℃；跨设备弱旁证，原文同时含环境高温、熟料辐射、无冷却水与润滑系统改造，不能把降温全归因于换油，不套 160 kW、230 L、70/80℃、10℃ 等数值；不挂 c3/噪声 c2。
  - `ls-ramsey-huludao-forestry-cement-gx-motor-overheat-1997`（詹学斌、孟祥金，《水泥》1997(9):32）→ `motor-overheat` c2/`5-r5`：GX300 生料螺旋输送机配套 2.8 kW 电机功率偏小，湿生料粘附内壁及吊挂轴承增大旋阻，工作电流 7–9 A（原文“7一9A”）长期超额定 6.8 A，三个月烧电机十几台，改 4.0 kW 后三年多未再烧；跨品牌/跨型号/跨行业弱旁证，根因含选型功率不足与物料粘附，不是单纯操作超时；不套功率/电流数值；不挂 c1/c3/c4（原文明确各轴承正常）；采用维普题录 1997 年，不使用转载页误写的 2013。
  - `ls-ramsey-huazhong-cement-bearing-seat-1993`（刘纯友，shturl.cc 期刊摘要页+厂商网站转载）→ `shaft-temp-high` c1/`5-r21`：湖南华中特种水泥厂螺旋输送机轴承座经常发热、黄油枪加油很难加入，粉尘侵入滚动轴承并积存轴承座影响散热和润滑，加长轴承座并向下开孔后恢复润滑；跨行业/非 LS 型号弱旁证，原文整改为结构改进而非单纯补油；原刊名/年期缺失且转载隐去作者单位，note 已注明；fault source 的 year 写“未注明（文中述1993年6月改造）”，不编造出版年；不套轴承座加长 70 mm、开孔位置等数值。
- **仍零原因（14 条）**：`5-r1`（供电电压太低）、`5-r2`（负荷太大）、`5-r3`（接触有故障）、`5-r4`（启动过于频繁）、`5-r6`（电动机散热状况不好）、`5-r7`（轴承缺油或损坏）、`5-r8`（单相运转）、`5-r9`（接线头不牢）、`5-r11`（箱体结合面不严/螺栓不紧）、`5-r14`（减速器内有金属等杂物）、`5-r18`（润滑油过多）、`5-r19`（轴承损坏→油温高）、`5-r20`（箱体外部被杂物或煤粉覆盖）、`5-r22`（轴承损坏→轴组温度高）；整条零案例 2 条（`motor-not-start` 3 原因、`motor-noise` 2 原因），全部维持零结果。
- **C3 边界与近失候选**：天域新实干燥绞龙减速机油封漏油处置为加装油封压盖并紧固、未写更换密封件，不挂 c1；YTC-250 案例改造结果截断且无更换密封件，不挂；盾构案例泥沙非金属且未换密封，不挂 c1/c3；GX1997 原文明确轴承正常，不挂电机轴承 c4；二线 B 水泥磨事故单位仅称“丰润公司”、无作者，且轴承损坏系液压顶拆装不当，不挂 `5-r19`；陶一奇皮带机减速机油温高归因冷却风扇不足/环境温度，不挂 c1–c4；王明万回转窑减速机油管堵塞致轴承 113℃ 非螺旋输送机轴组，不挂 `5-r22`；路鹏碳酸钾螺旋冷却机为料温 190℃/粉尘堵塞→轴承温升/油蒸发，因果反向，不挂；宋传照 LS400 吊轴承改进无轴温高/噪声，不挂；老河口纺机等 FAQ/样本、事故树匿名混凝土拌和站、B&H 匿名搅拌站等匿名/无厂名/无作者材料只入 C3。
- **8 类渠道留痕**：①中国水协 site:cuwa.org.cn → 无 LS 本轮原因案例；②开放期刊/期刊网 → 采纳董保军、吴新甫、娄岩文、詹学斌 4 篇，其余无对应零原因；③水务/国资委/住建/水务局/城投及国企官网 → 采纳黄骅港务 1 篇；④机械/环保/煤炭行业协会与学会 → 无具名四要素；⑤厂商技术文/维修商/服务商 → 盾构文（行业网站转载署名文章）1 篇，其余匿名/通用 FAQ 只 C3；⑥会议/学位/专业书 → 无新增；⑦GitHub → 无公开具名维修案例；⑧全网多轮中英文检索（LS 螺旋输送机 减速器 漏油/异响/轴承磨损/游隙/油温/油品牌号/电机过热/轴承座发热、screw conveyor gearbox oil seal leak/noise/bearing wear/overheat/motor overheat/bearing seat 等）→ 采纳刘纯友 1 篇，其余零结果或 C3 边界。
- **文件改动**：新增 7 篇 `references/cases/ls-ramsey-*.md`；修改 5 个 `references/faults/screw-conveyor-ls-ramsey-*.yaml`（gearbox-leak、gearbox-noise、gearbox-overheat、motor-overheat、shaft-temp-high）；`references/provenance.yaml` 登记 7 条；同步 `references/catalog.yaml`（LS note）、`CHANGELOG.md`、`docs/audits/cross-brand-audit.md`、`docs/STATUS.md`（按干净基线 `stats.py --write` 生成）、共享施工单 121 C 区/主审区。
- **任务 121 单独增量与校验（基线为并行任务 120 合并后的 2d4d121）**：案例 406→413（已引用 350→357、未挂载 56），引用 1079→1088；有案例条目 364→369/511、原因 854→862/2121；零原因 1267→1259、整条零案例 147→142；LS 5/7 条条目、8/22 条原因有案例、9 次引用（去重 8 篇）、14 条零原因、2 条整条零案例（5 原因）。`validate.py` 511/511、`eval.py --series screw-conveyor-ls-ramsey`、全量 `eval.py` 4165/4165、`unknown_diagnose.py --check` 22/22、`--check-paths` 2291/2291（425 终点）、`stats.py --check`、`git diff --check` 通过；同品牌同型号 LS 四要素公开案例 0 篇，均不套数值、不计型号级覆盖。
