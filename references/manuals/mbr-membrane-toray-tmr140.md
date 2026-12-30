# 手册摘录：Toray MEMBRAY TMR140 Series 浸没式平板膜组件（AIRE-064-1-6 / 2013-04）

> 来源说明：本文件为任务 151 A 岗选型与主审整合用主源摘录，覆盖 MBR 膜组件/膜架类型 `mbr-membrane` 首线 `mbr-membrane-toray-tmr140`；本文件不改 catalog/tests/faults（B 阶段由主审写入）。

## A1 手册卡

- **文档名**：Submerged Membrane Module for MBR TORAY “MEMBRAY” “TMR140 Series” Instruction Manual
- **文档号/版本**：AIRE-064-1-6；封面 `Published: April 2013`；PDF 元数据创建/修改 2021-02-16（仅文件时间，不当作版本日期）
- **页数**：69 个 PDF 页；主文封面/目录 + 印刷页 1–57（PDF 1–60），PDF 61–68 为空白页，PDF 69 为附录《The paper filtration test measurement procedure》（December 13th, 2011）；目录列 XI. APPENDIX 的 Assembly of Modules / Guide Rail System / Hangers / Paper filter test 说明为 separate-attached document，本 PDF 仅见 paper filtration test 附件，未见导轨/吊架/组装图纸
- **语言**：英文
- **URL（verbatim）**：https://www.water.toray/knowledge/manual/pdf/Instruction_Manual_TMR140Series_201304.pdf
- **来源性质**：原厂官网公开完整 PDF（official_pdf）；Toray Industries, Inc.，Water Treatment Division，日本东京；版权页明确“Unauthorized use or reproduction of this manual is forbidden.”，仅作内部故障知识库摘录/引用，不再分发原 PDF
- **覆盖品牌与系列**：Toray Industries, Inc.（东丽；TORAY MEMBRAY / 东丽水处理）TMR140 Series 浸没式 MBR 膜组件（Submerged Membrane Module for MBR）
- **覆盖型号**（Table III-3，p10 / PDF p13）：
  - `TMR140-050S`：50 张膜元件，1 EBL，L950×W810×H2100 mm，模块干重 400 kg
  - `TMR140-100S`：100 张，1 EBL，L1620×W810×H2100 mm，695 kg
  - `TMR140-200W`：200 张，2 EBLs jointed，L3260×W840×H2100 mm，1430 kg
  - `TMR140-200D`：200 张，Double Deck with 2 EBLs，L1620×W810×H4160 mm，1365 kg
  - `TMR140-400DW`：400 张，4 EBLs (2x2)，L3260×W840×H4160 mm，2710 kg
- **膜类型与成套组成**：
  - **平板膜（flat sheet），不是中空纤维膜**。膜元件 `TSP-50150`（Table III-1，p9 / PDF p12）：Flat sheet，PVDF 功能层 + PET 无纺布基布，ABS 支撑板；名义孔径 0.08 µm；单张有效膜面积 1.4 m²；尺寸 W515×H1608×T13.5 mm；干重 4.8 kg / 湿重（参考）8.0 kg
  - **结构**（p2 / PDF p5）：膜组件（module）由 `element block`（EBL，膜元件组）与 `aeration block`（曝气块）组成；EBL 内多张平板膜元件等间距叠放，每张元件两侧为平板膜，经聚氨酯产水管（polyurethane permeate tube，TPU-ARET，内径/外径/长度 8/11/380 mm，允许温度上限 60°C）接到产水集管（permeated water manifold）；曝气块为粗气泡曝气管（coarse-bubble air diffusers）提供擦洗空气；整体浸没在污泥液中运行
  - 手册未把抽吸泵、鼓风机、PLC、控制柜、加药装置作为本设备本体或故障表条目；外围设备仅在 §IV 工艺设计/§VII 控制原则中描述，**本线只收 TMR140 膜组件/膜架本体及手册列出的产水集管、聚氨酯产水管、曝气管、元件固定垫片**；不并入抽吸泵、鼓风机、加药装置、PLC 或生化池土建/工艺控制
- **主要参数**（Table III-3，p10 / PDF p13；Table VII-1，p33 / PDF p36）：
  - 运行范围：温度 5–40°C；液体 pH 5–10（Table III-3，注*4 化学清洗指定药剂时除外）；MLSS ≤18,000 mg/L；跨膜压差 TMP ≤20 kPa（200 mbar）；化学药剂注入压力 ≤10 kPa（100 mbar）
  - 标准运行条件（Table VII-1）：MLSS 7,000–18,000 mg/L；污泥粘度 ≤100 mPa·s（B 型粘度计）/≤250 mPa·s（C 型粘度计）；DO ≥1.0 mg/L；pH 6–8；液温 15–40°C；连续平均过滤通量 ≤0.75 m³/m²/d（31.2 LMH）
  - 擦洗风量：范围（Table III-3）/标准（Table VII-1）：050S 500–1,000 / 650；100S 1,000–2,000 / 1,300；200W 2,000–4,000 / 2,600；200D 1,300–2,000 / 1,500；400DW 2,600–4,000 / 3,000（单位 NL/min/Module，NL 指 0°C、101.325 kPa）
  - 清洗药剂及浓度（Table III-3）：次氯酸钠有效氯 2,000–6,000 mg/L（pH 约 12）；草酸 0.5–1.0 wt%；柠檬酸 1.0–3.0 wt%
  - 产水水质（Table III-4）：TSS ≤3.0 mg/L；浊度 ≤1.0 NTU（在规定标准运行条件下、Toray 另行规定期间内）
  - 流量参考值（Table III-5，明确非保证值）：生活污水 050S 8–53、100S 15–105、200W 30–210、200D 30–210、400DW 60–420 m³/d；工业废水 8–35、15–70、30–140、30–140、60–280 m³/d；工业废水建议先中试
  - 材质（Table III-3）：框架 304SS（可选 316LSS）；曝气块/产水集管 304SS（可选 316LSS 或聚丙烯 Polypropylene）；元件固定垫片 EPDM；膜元件支撑板 ABS
  - 接口（Table III-3）：产水集管法兰 050S ANSI 1 1/2"、100S/200D ANSI 2"、200W/400DW ANSI 3"；曝气法兰 050S ANSI 1 1/4"、100S/200D ANSI 1 1/2"、200W/400DW ANSI 2"
  - 控制与运行参数（§VII，p35–36 / PDF p38–39）：产水抽吸泵按 9 min 开 / 1 min 停间歇运行，VFD 控流量，低液位或高 TMP 停抽吸；无空气时抽吸泵不得运行，启动 MBR 空气后延迟 1 min 才允许泵运行；曝气擦洗鼓风机 24/7 连续运行（长期停水/低液位时 5 min/h 间歇曝气）；TMP 较初始值 +5 kPa → 化学清洗报警，20 kPa 及以上 → 高报并停过滤；曝气管清洗阀按定时每天至少动作一次
  - 日常监测参数（p35 / PDF p38）：擦洗风量、扩散压力、产水流量、TMP、膜池液温、DO、pH、MLSS、原水水质（BOD/COD/浊度/T-N/T-P 等）、产水水质（BOD/COD/浊度/T-N/T-P/TSS 等）、剩余污泥排放量、污泥粘度、SV30/SV60、污泥过滤性；TMP 由产水管压力与膜池液位/浸没压力测量计算（p16–17 / PDF p19–20，公式 `dP= (P1Filtration - P1Relaxation) - (P2Filtration - P2Relaxation)`）
  - 维护周期（p40 / PDF p43；p55 / PDF p58）：曝气管清洗至少每天一次；药洗当 TMP 比初期高 5 kPa 或每 6 个月（取先到）；产水管每 3 年或劣化时更换；元件固定垫片每 3 年或劣化时更换；膜元件在药洗后仍达不到规定处理流量或劣化时更换（零件表标“Once 3 to 7 years”）；元件更换明确“only under the presence of TORAY service staff”
- **章节结构**：I. INTRODUCTION（p1–4）；II. FOR SAFE OPERATION（p5–8）；III. SPECIFICATIONS AND PERFORMANCE（p9–11）；IV. MEMBRANE FILTRATION PROCESS DESIGN（p12–22）；V. INSTALLATION（p23–29）；VI. START OF OPERATION（p30–32）；VII. OPERATION CONTROL（p33–39）；VIII. MAINTENANCE（p40–54）；IX. REPLACEMENT PARTS LIST（p55）；X. TROUBLESHOOTING（p56）；XI. APPENDIX（p57）；PDF p69 附件 paper filtration test
- **结论**：**合格主源，转 active**。为原厂官网公开完整 IOM/操作维护手册，含可逐行核对的 Table X-1 Troubleshooting（4 个 Problem 栏、10 条 Cause/Action 行，p56 / PDF p59），并有完整结构、规格、控制、维护、安全警示和零件清单；覆盖 5 个 TMR140 型号，均为平板膜浸没式 MBR 膜组件。故障表只有 4 个问题/10 条原因，无控制器/电源/泵/鼓风机内部故障码或电气故障表，不扩写。建议 line id：`mbr-membrane-toray-tmr140`；cause_key：`X-r1`–`X-r10`（章节 X，Table X-1，p56 / PDF p59）。

## A2 故障表逐行清单（Table X-1 Troubleshooting，p56 / PDF p59）

原文引导句：`Most of the troubles in the operation of "TMR140 Series" are related to abnormal membrane scouring aeration, too late chemical cleaning, lack of maintenance of the pretreatment system. The following table shows such troubles and corrective actions against them:`（原文引号为弯引号 `“TMR140 Series”`；见下方逐字表）

| cause_key | Problem（原文 quote） | Cause（原文 quote） | Action（原文 quote） | 页码/表位 |
|---|---|---|---|---|
| X-r1 | `The air diffusion rate is below the standard level.` | `The blower is broken` | `Check the blower.` | p56，Table X-1，Problem 1，行 1 |
| X-r2 | `The air diffusion rate is below the standard level.` | `The air diffusers are clogged.` | `Clean the air diffusers.` | p56，Problem 1，行 2 |
| X-r3 | `The air diffusion is uneven in the module or between modules.` | `The air diffusers on the module are clogged.` | `Clean the air diffusers on the module.` | p56，Problem 2，行 1 |
| X-r4 | `The air diffusion is uneven in the module or between modules.` | `The bottom of the element block is stuck with trash.` | `Check the pretreatment system. Inspect the module. Correct operation and maintenance works of the pretreatment system.` | p56，Problem 2，行 2 |
| X-r5 | `The permeated water flow rate has decreased. Or the trans-membrane pressure has increased.` | `Membrane clogging has worsened.` | `Carry out chemical cleaning.` | p56，Problem 3，行 1 |
| X-r6 | `The permeated water flow rate has decreased. Or the trans-membrane pressure has increased.` | `Sludge accumulated on the membrane surface because of uneven air diffusion` | `Inspect the blower and clean the air diffusers to improve air diffusion. Carry out chemical cleaning.` | p56，Problem 3，行 2 |
| X-r7 | `The permeated water flow rate has decreased. Or the trans-membrane pressure has increased.` | `Abnormal properties of sludge have worsened its filterability.` | `Improve sludge properties.`（下接 4 个 bullet：`Adjust the excess sludge discharge rate.` / `Prevent entry of abnormal components, such as oils.` / `Adjust the BOD load.` / `Adjust the raw water quality (add nitrogen, phosphorous, etc.)`） | p56，Problem 3，行 3 |
| X-r8 | `The concentration of suspended solids in the permeate water has increased.` | `An element or tube has fractured.` | `Seal the element and manifold nozzle*1.` | p56，Problem 4，行 1 |
| X-r9 | `The concentration of suspended solids in the permeate water has increased.` | `A leakage has occurred in the permeated water piping.` | `Inspect the faulty part*2 and correct the fault.` | p56，Problem 4，行 2 |
| X-r10 | `The concentration of suspended solids in the permeate water has increased.` | `Germs are generated on the membrane or the permeate line.` | `To clean the permeated water piping, inject into it a sodium hypochlorite solution with an effective chlorine concentration of 100 to 200 mg/L.` | p56，Problem 4，行 3 |

表注（p56 / PDF p59 原文）：

- `*1: Even if a cause is found in the tube, there still is the possibility of contamination inside the element. Thus, seal the element and manifold nozzle.`
- `*2: To check the piping joints and welds for leakage with a pressure being applied, be careful not to apply pressure to the membrane modules.`

其他章节与故障表的关系（如实记录，不补造原因）：

- **无单独故障表的章节**：§VIII.2 Air Diffuser Cleaning（p41–42 / PDF p44–45）给出曝气管清洗步骤与阀门 V1–V4 操作/1–5 min 冲洗/约 30 s 吹扫；§VIII.3–6 Chemical Cleaning（p43–51 / PDF p46–54）给出 TMP 触发、药剂、注药步骤与警告；§VIII.7 Lifting Procedure（p52 / PDF p55）；§VIII.8 Storage（p53 / PDF p56）；§VIII.9 Disposing（p54 / PDF p57）；§IX Replacement Parts（p55 / PDF p58）仅列零件与更换频率。以上为维护/安全门/确认证据，不另建故障条目。
- **故障表未涉及**：控制器/PLC 内部故障、电源缺相、传感器故障码、电机/泵/鼓风机内部故障、阀门定位器故障、膜元件编号/批次缺陷、轴承温度/振动阈值；遇到这些情况不得把其他设备（泵/鼓风机/加药/自清洗过滤器）原因移入本系列。

## A3 与现有条目的差异、阈值、传感器、疑点

### 3.1 与现有类型/条目的边界与差异

- **不是 `fiber-disc-filter`**：纤维转盘滤池是池内圆盘状纤维滤布滤盘 + 中心筒/集水管 + 反抽吸泵 + PLC，处理二沉池出水降 SS；TMR140 是浸没在活性污泥液中的平板膜组件（PVDF 平板膜 + ABS 板 + 产水集管 + 底部粗气泡曝气块），靠膜过滤活性污泥混合液，无转盘/滤布/反抽吸泵。
- **不是 `self-cleaning-filter`**：自清洗过滤器是压力式筒体粗/细滤网 + 水力转子/活塞/吸嘴扫描清洗，有压差触发自动反洗/排污阀和电子控制器（Amiad M100 等）；TMR140 平板膜没有粗/细滤网、没有转子/吸嘴、没有自动反洗/排污周期，靠 9 min 过滤/1 min 松弛 + 连续空气擦洗 + 定期药洗维持膜通量，**不适用自清洗过滤器的阀门/压差/控制器故障原因**。
- **不是超滤/反渗透卷式膜系统**：TMR140 是浸没式 MBR 平板膜组件，不是压力式超滤/RO 膜壳/卷式膜元件；无高压泵、段间压差、阻垢剂/还原剂加药或 RO 膜壳密封圈泄漏条目。
- **不是转鼓格栅/转鼓微滤机**：无转鼓/筛网/反冲洗喷嘴；预处理细格栅（≤3.0 mm）只是外部前置条件，不归本线。
- **不是独立鼓风机/抽吸泵/加药装置**：Table X-1 的 X-r1 原因“The blower is broken”与行动“Check the blower.”指向擦洗鼓风机，但故障表只到“检查鼓风机”，**没有**鼓风机轴承/皮带/油位/电机过载/变频器/加药泵等条目；本线只按原文建膜组件故障条目，不搬入罗茨/离心鼓风机、潜水泵/离心泵、计量泵条目。
- **与 `uv-disinfection` 等无交叉**：本线不涉及紫外、臭氧、二氧化氯、次氯酸钠发生器本体；X-r10 的次氯酸钠只是产水管消毒清洗液，不是次氯酸钠发生器。
- **与泵类/加药类条目的差异**：抽吸泵/反洗加药装置不是 TMR140 本体；本线不设“泵不启动/泵抽空/药泵流量低/安全阀泄漏”等条目。

### 3.2 关键阈值与口径（仅照录本手册，不跨系列套用）

- 运行边界：TMP ≤20 kPa（200 mbar）；化学药剂注入压力 ≤10 kPa（100 mbar）；MLSS ≤18,000 mg/L；温度 5–40°C；pH 5–10；标准条件 MLSS 7,000–18,000 mg/L、DO ≥1.0 mg/L、pH 6–8、液温 15–40°C、污泥粘度 ≤100/≤250 mPa·s、连续平均通量 ≤0.75 m³/m²/d（31.2 LMH）
- 报警/触发：TMP 比初始值 +5 kPa → 化学清洗报警；TMP ≥20 kPa → 高报并停过滤；药洗周期：TMP 升高 5 kPa 或每 6 个月（先到）；产水管/固定垫片每 3 年或劣化更换；膜元件药洗后仍达不到规定流量或劣化时更换（零件表“Once 3 to 7 years”）
- 药剂：NaClO 有效氯 2,000–6,000 mg/L（pH 约 12）；草酸 0.5–1.0 wt%；柠檬酸 1.0–3.0 wt%；产水管路消毒（X-r10）：NaClO 有效氯 100–200 mg/L
- 清洗操作：注药压力 <10 kPa（100 mbar），不得用泵直接强压；膜组件全部浸没且液面高于模块顶部 ≥500 mm；药洗时停止曝气；浸泡 1–3 小时（p47 / PDF p50）；药洗后前 2 个以上间歇周期产水返回原水或按法规处置，并检查 pH/Cl；NaClO 严禁与重金属、酸、草酸、柠檬酸混合（产生有毒氯气）
- 曝气管清洗：每天至少一次；V2/V4 开、V1/V3 关，1–5 min 冲洗，开 V1/V3 后关 V2/V4；多模块自动方案 purge 约 30 s/次；清洗时过滤停止，过滤必须在曝气恢复后重启，防止污泥倒流入鼓风机
- 进水/预处理：膜池前细格栅开孔 ≤3.0 mm（推荐网式）；接种污泥前 5 mm 以下筛网除杂；膜池低液位停抽吸、高液位停进水；无空气不得抽吸，空气启动后延迟 1 min 再抽吸
- 压力/流量/液位/水质传感器：PIA（产水管压力、膜池压力/液位）、FI/FIC（产水流量）、LS（膜池液位高低限）、空气流量计/压力表（擦洗空气）；TMP 由两处压力/液位计算或差压装置；无厂家 PLC 代码/传感器故障码表
- 设备保护：停曝气/无空气立即停过滤（p37 / PDF p40 警告）；防虹吸 broken piping；产水管和膜元件口不得过力；旧产水管拆下后不得重用；元件更换只能由 TORAY 服务人员实施（p40 / PDF p43）；化学清洗时不得曝气；膜湿后保持湿润，干涸会严重降低渗透性；防冻；焚烧膜会产生 HF 气体须交有资质单位

### 3.3 手册内部/版本疑点（照录不统一、不推算）

1. Table III-3（p10）运行 pH 5–10 与 Table VII-1（p33）标准运行 pH 6–8 不同：前者标“Operating range”并注化学清洗时除外，后者标“Standard Operating Conditions”；条目同时保留两个口径，不合成单一 pH 阈值。
2. Table III-3 温度 5–40°C 与 Table VII-1 液温 15–40°C 不同：范围 vs 标准推荐条件；不将 15°C 写成低温停机红线。
3. Table III-3 擦洗风量给范围（050S 500–1,000；100S 1,000–2,000；200W 2,000–4,000；200D 1,300–2,000；400DW 2,600–4,000 NL/min/Module），Table VII-1 给标准单值（650/1,300/2,600/1,500/3,000）；两者均照录，写“按对应型号表核对”，不互相替代。
4. Table III-3 注*5 明确“空气供应设备（如鼓风机）应按 Table VII-1 标准运行条件设计”，因此 X-r1 只写“检查鼓风机”，不写鼓风机功率/压力/流量设定值。
5. Table III-3 中 TMR140-200W 标“2 EBLs jointed”、200D 标“Double Deck with 2 EBLs”、400DW 标“4 EBLs (2x2)”；中文“200D/400DW 上下元件块不得一起吊装”（p5/p52）与结构一致；不把 200W 当双 deck。
6. 系列名 TMR140 与元件数/面积无直接换算关系：型号后缀 050S/100S/200W/200D/400DW 与元件数 50/100/200/200/400 对应；单张膜面积 1.4 m² 见 Table III-1；Table III-3 不列模块总膜面积，本摘录不自行写“140 m²/280 m²/560 m²”作为手册 Table III-3 数值（Toray 官网 Mui Wo 案例页另述 400DW 每模块 560 m²，仅见案例页，不写入手册参数）。
7. PDF 元数据创建日期 2021-02-16、封面 Published April 2013；以封面 2013-04 为版本日期，不把 2021 当作版本年。文内 XI. APPENDIX 称另有 Assembly of Modules / Guide Rail System / Hangers / Paper filter test 附件，但 PDF 只含 paper filter test（PDF p69），不含前三份安装图；安装细节不补造。
8. 手册未给材质牌号以外的腐蚀裕量/盐度限值、未给 NaClO 对 SS316 长期接触限值；Mui Wo 案例中 18,000 ppm 盐度导致 SS316 集管腐蚀，仅作案例事实，不写成手册通用盐度阈值或“SS316 必腐”结论。
9. 手册未给膜元件品牌内其他系列（如 TMR090、NHP210、TMR140J 日文版）的通用性；本线只按 2013-04 英文 AIRE-064-1-6 的 5 个型号，不并入 NHP210/TMR090 或其他厂家（Kubota/Mitsubishi/Koch/Memstar/SUEZ 等）。
10. 手册 X-r8 行动“Seal the element and manifold nozzle*1”与 *1 注“即使原因为软管，元件内部仍可能污染，因此同时封住元件和集管喷嘴”表明现场堵漏是封堵而非更换元件；元件更换须 TORAY 服务人员在场（p40）。条目 triage 不写“自行更换膜元件”步骤。
11. 本手册无控制器故障表、无报警代码表、无泵/鼓风机/加药装置内部故障表；unknown-tree 仅做通用初筛（曝气异常、压差/流量、产水水质、预处理/污泥性状、集管/产水管泄漏），不输出本手册没有的 PLC/传感器代码或阈值。

## A4 改动文件（A 岗阶段记录）

- 新增：`references/manuals/mbr-membrane-toray-tmr140.md`（本文件）。
- 修改：共享施工单 A 区（仅 A 区；未改第 0 节/C 区/B 区/主审区）。
- 未改：`references/catalog.yaml`、`references/faults`、`references/unknown-trees`、`tests`、`README.md`、`SKILL.md`、`docs`、`references/provenance.yaml`、`references/cases`；未运行 git。
