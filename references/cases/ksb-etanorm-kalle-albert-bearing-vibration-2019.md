# 案例：德国 Kalle-Albert 工业园 InfraServ Wiesbaden 冷却水泵（2×KSB Etanorm 200-150-400）KSB Guard 预警异常振动、提前发现轴承损伤并于非关键时段修复（KSB 厂家官方案例，同品牌同系列旁证）

- 案例 id：`ksb-etanorm-kalle-albert-bearing-vibration-2019`
- 作者：未署名（KSB 官网 “News on Applications” 编辑；引述业主 InfraServ Wiesbaden 及其子公司 ISW-Technik）
- 标题：Predictive maintenance at the Kalle-Albert Industrial Park
- 来源：KSB 官网客户案例（News on Applications），页面日期 2025-07-24
- 年份：2019（事件发生于 2019-10；页面发布 2025-07-24）
- 原文 URL：https://www.ksb.com/en-ca/magazine/news-on-applications/ksb-guard-for-compressed-air-supply-at-the-kalle-albert
- 抓取日期：2026-12-31
- 来源性质：泵制造商官方客户案例（`manufacturer_article`；KSB 官网，非期刊、非业主独立报告；具名业主 InfraServ Wiesbaden/ISW-Technik、具名地点 Kalle-Albert Industrial Park、具名型号 Etanorm 200-150-400）
- 来源级别：**同品牌同系列（KSB Etanorm 200-150-400）系列级旁证；原文未写 ETN/ETNF 型号后缀，按非严格型号级处理，不计 ETN/ETNF 型号级覆盖**
- 对象边界：德国 Wiesbaden 的 Kalle-Albert 工业园压缩空气系统冷却水回路，2 台 KSB Etanorm 200-150-400 泵（一用一备），配 2 套 KSB Guard 监测；介质为冷却水，不是污水/污泥泵，也不是 Etanorm SYT 高温导热油泵。手册 `ksb-etanorm` 覆盖 Etanorm ETN/ETNF 及 200-150-400 尺寸区间；本条不证明 ETN/ETNF 具体后缀或整机配置。

## 1. 设备与场景

- 业主 InfraServ Wiesbaden（ISW）自 1997 年运营 96 公顷的 Kalle-Albert 工业园，为园区提供电力、压缩空气等公用工程；园区有 75 家企业、约 6000 名员工。
- 压缩空气系统全天候运行，供气约 22,000 m³/h、表压 5 bar，年供气约 2 亿 m³；冷却水回路用于带走压缩空气系统运行热量。
- 冷却水由 2 台 KSB Etanorm 200-150-400 泵输送（冗余配置，一台故障时另一台切入），并安装 2 套 KSB Guard 对泵的温度、振动和负载状态做在线监测。
- 原文未给出泵的转速、功率、流量、扬程、材质、轴封/轴承配置或控制方式；这些参数不得从手册或他厂案例回填到本案例。

## 2. 故障现象

- 2019 年 10 月，KSB Guard 监测到其中一台泵偏离正常运行状态，检测到异常偏高的振动并发出警告，系统自动通知 InfraServ Wiesbaden。
- 原文将异常振动与“即将发生的轴承损伤”（impending bearing damage）关联；未报告噪声、轴承温度、出口压力、流量不足、泄漏或电机过载数据。
- 原文未给出具体振动值、报警阈值、频谱特征或测点位置；不得套用任何振动烈度限值或监测周期到 Etanorm 条目。

## 3. 检查/原因

- KSB Guard 的振动监测提前暴露了偏离正常运行的异常，ISW-Technik 据此在早期识别出“即将发生的轴承损伤”（impending bearing damage）。
- 原文把轴承损伤描述为正常磨损现象（a normal sign of wear），并称其使轴承更换在受泵负载影响的不同周期成为必要；但原文**未提供拆检照片、轴承损坏部位（滚动体/滚道/保持架）、振动频谱结论或轴承温度记录**。
- 因此，本条只能说明“振动异常→轴承损伤风险→计划检修”的监测与处置链，不能证明具体轴承失效模式、不能推断根因是润滑/对中/汽蚀/低流量，也不能挂到其他振动原因。

## 4. 处置与结果

- ISW-Technik 在泵停运不影响关键供气的时段，于自有车间安排并实施了修复（initiated a repair in its own workshop）。
- 原文称此举及时避免了突然的系统故障、非计划停机和更大损失；由于系统为一用一备，即使一台泵突然失效，另一台也会切入维持压缩空气生产。
- 原文未写修复工单明细（是否更换轴承、是否复测振动、修后振动值）、具体日期或停机时长；不得补写“已更换轴承”“修后振动恢复正常”等原文没有的结论。
- 原文称此次效果促使 ISW-Technik 将 KSB Guard 推广到园区其他客户系统；这属于监测服务推广，不是故障案例扩展。

## 5. 与 KSB Etanorm 手册的对应与不套用

- 对应 `pump-ksb-etanorm-vibration` 的 `8-r27`（cause id `c9`，原因“轴承损坏”，confirm：“检查轴承有无异响、发热、振动或拆检发现滚动体/滚道损伤；必要时测振动/温度辅助判断。”）：本案原文直接写 KSB Guard 检测到异常振动（excessive vibrations）、提前识别即将发生的轴承损伤（impending bearing damage），与该 cause 的“振动辅助判断轴承损坏”环节对应。
- 仅作 **C2 建议挂载** 到 `pump-ksb-etanorm-vibration` / `8-r27`；不得挂到 `pump-ksb-etanorm-vibration` 的 `8-r28`（流量过低）、`8-r20`（对中不良）、`8-r21`（泵变形/管路共振）、`8-r26`（转子不平衡）等其他原因；不得挂到 `pump-ksb-etanorm-bearing-temp`（原文未给轴承温度，且该条目原因表不含 8-r27）、不得挂到 `low-flow`/`overload`/`leak`/`seal-leak`/`pump-temp`。
- 证据限制：同品牌同系列、具名业主/地点/型号、厂家官网客户案例；但原文未明写 ETN/ETNF 后缀、未拆检确认轴承实际损伤程度、未给振动实测值和修后复测，属于**系列级旁证，非严格型号级**；引用时不得把它写成“ETN/ETNF 经拆检确认轴承损坏”的强证据。
- 不套用：KSB Guard、冷却水系统、2 台配置、200-150-400 尺寸、4 缸/压力/供气量、2019-10、2025-07-24 等均为该案例背景，不是 Etanorm 条目的通用阈值、维护周期或选型参数。

## 6. 原文摘录

“ISW relies on two KSB components to keep the vital compressed air system running reliably and to cool the operating temperature continuously: Etanorm pumps and the reliable KSB Guard monitoring unit.”

“A deviation from normal operation was reported on one of the pumps in October 2019. After KSB Guard had detected excessive vibrations and output a relevant warning, InfraServ Wiesbaden was informed automatically. Thanks to KSB Guard, ISW-Technik was able to detect impending bearing damage at an early stage – a normal sign of wear that makes bearing replacement necessary at varying intervals depending on the pump’s load.”

“ISW-Technik initiated a repair in its own workshop during periods when pump operation is not essential. This helped prevent in time a sudden system failure with unplanned downtimes and far-reaching resultant losses.”

“**System** : Cooling system for compressed air supply in the Kalle-Albert Industrial Park”
“**End user** : InfraServ Wiesbaden”
“**Project data:** - 2 x Etanorm 200-150-400 - 2 x KSB Guard”
