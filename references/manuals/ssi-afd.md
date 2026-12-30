# SSI-AFD 盘式微孔曝气器安装、操作与维护手册摘录

- 文档：`SSI-AFD Aeration/Mixing System — INSTALLATION INSTRUCTIONS FOR THE SSI-AFD DISC DIFFUSER`（SSI Aeration 官方下载页列为 `Disc or Plate Diffuser – General Guide`）
- 原厂/品牌：SSI Aeration, Inc.（4 Tucker Drive, Poughkeepsie, NY 12603 U.S.A.；www.ssiaeration.com）
- 文档信息：官方 PDF 共 12 页，英文；封面/正文未印文档号、版本号或发布日期；PDF 元数据 `Title=Microsoft Word - SSI-AFDDisc O&M manuals`、`CreationDate=2021-06-11`。官方下载页将本文件作为 Fine Bubble Disc and Plate 的通用指南发布。
- 官方下载页：https://www.ssiaeration.com/en/download/installation-and-manuals/
- 主源 PDF URL（官方下载页直链，Contentstack CDN）：https://azure-na-assets.contentstack.com/v3/assets/blt30548cbd52588fc6/blt54965dca2bf42aa3/6889d71077c1b009c1412935/SSI-En-Manual-AFDDisc-OM-manuals.pdf
- 摘录日期：2026-12-30
- 来源性质：SSI Aeration 官网公开下载页直链的原厂完整 O&M PDF；托管域名为官方站点使用的 Contentstack CDN（azure-na-assets.contentstack.com）。建议主审在 provenance 中按 `official_pdf` 或 `third_party_copy` 口径复核登记。
- 说明：本文件只摘录项目引用的条文与故障排查章节，非全文。quote 一律取英文原文；中文为项目翻译，不是官方中文版。validate.py 校验的 quote 以本文件英文原文为准。
- 覆盖边界：只收 SSI Aeration AFD 盘式微孔曝气器（手册表 1 明列的 SSI - Disc Unit AFD270-1、AFD270-2、AFD350-1、AFD350-2）。不覆盖 SSI ECD650、ECO 系列、管式/板式曝气器、粗气泡曝气器、MBBR 或其他品牌（Sanitaire、川源 GSD 其他系列、江苏嘉博、宜兴华宁等）；也不覆盖表面曝气机、离心/罗茨/空气悬浮/磁悬浮鼓风机、射流曝气机、潜水曝气机。
- 手册关键参数/边界：安装水平公差 `± 3/8"`；正常运行风量与最大运行风量按表 1（SCFM）；首次启动曝气器需在水面下 `1" to 2"` 检漏；无额定电流、电压、绝缘、振动/温度报警值、膜片厚度、孔径、处理量等阈值，均不推算。
- 与候选 GSD 的关系/改选理由：任务 0 节原候选为川源 GSD；川源官网下载中心索引页列有“SSI微孔曝气器 / 安装操作维护手册”，但其详情 URL `https://www.gsd.net.cn/download/azczwhscff3/` 经本机请求只返回下载中心列表页，未能取得可核验 PDF；改选 SSI Aeration 官网公开直链的 SSI-AFD 原厂 12 页 O&M PDF 作为主源。建议 line id 由 `diffuser-gsd` 改为 `ssi-afd`（待主审确认）。

## 1. 产品识别、结构与关键参数

- 手册标题与适用对象：`SSI-AFD Aeration/Mixing System` / `INSTALLATION INSTRUCTIONS FOR THE SSI-AFD DISC DIFFUSER`；`The SSI-AFD Disc diffuser units are furnished completely factory assembled. The only work required by the Contractor is the installation and placement of the diffuser units on the laterals piping.`
- 曝气介质：`SSI-AFD diffusers utilize rubber membranes as the air diffusion media. Alternate membrane materials are available for special applications.`
- 安装方式：`There are three methods to connect diffusers to pipe:` / `a. With a Grommet adapter` / `b. On predrilled and tapped lateral piping. The lateral piping must have a 3/4" NPT tapped outlet placed vertically in the lateral piping.` / `c. Quick connect threaded saddle`
- 安装水平公差：`For proper system operation, SSI recommends a leveling tolerance of ± 3/8" for the diffuser unit.`；`If the diffusers are mounted with excessive elevation tolerances, the airflow distribution in the system will be adversely impacted.`
- 启动检漏：`Continue filling the basin with water until the diffusers are 1" to 2" under water. In the event of air leaks, the diffusers are accessible.`；`Activate the blower and introduce air to the SSI-AFD system. Check piping and diffusers for leaks, and repair if required.`；`While maintaining air to the system, continue filling the basin until the design depth is reached.`
- 表 1 推荐风量（`TABLE 1: Recommended Airflows for SSI-AFD Disc units`）：
  - `SSI - Disc Unit AFD270-1`：正常 `0.45 to 2.5` SCFM；最大 `4.0` SCFM。
  - `SSI - Disc Unit AFD270-2`：正常 `0.75 to 3.0` SCFM；最大 `6.0` SCFM。
  - `SSI - Disc Unit AFD350-1`：正常 `0.80 to 4.0` SCFM；最大 `7.0` SCFM。
  - `SSI - Disc Unit AFD350-2`：正常 `1.25 to 5.0` SCFM；最大 `8.5` SCFM。
- 风量边界：`Excessive air flow rates will result in high-pressure drops across the diffuser and reduced oxygen transfer performance. Low air flow rates may result in incomplete utilization of the diffuser media and reduced air distribution.`；`Under no circumstances should the airflows indicated as maximum be exceeded.`；`Damage could result to the aeration diffuser if airflow is above the recommendations enclosed herein. Please consult SSI Engineering Department to confirm operating procedure before adjusting any aeration isolation/throttling valve.`

## 2. 安全、维护与关键边界原文

- 检修停气：`The air to the basin being serviced should be turned off to prevent the possibility of excessive airflows to the units or damage to the blower unit.`
- 年度检查：`SSI recommends that the SSI-AFD units be accessed on a regular basis (annually) to visually inspect the units.`
- 膜片防护：`The diffuser discs should be protected from petroleum products, ie. Mineral oils and aromatic hydrocarbons Contact with such substances will degrade the membrane.`
- 进气过滤：`The blower system should be equipped with paper inlet filters having a performance efficiency of 99.5% removal of 2 micron particles to prevent clogging of the diffuser media.`
- 原位清洗：`Biological build-up is characterized by a moss like growth.`；`The recommended cleaning procedure is to physically dislodge the growth either through gently brushing the substance off or using low or high pressure hosing.`；`Maintain minimum air rate to the diffuser during hosing operation.`
- 无机结垢：`Inorganic scaling is characterized by a granular mineral like precipitate that can form on the membrane surface.`；`If brushing and hosing the diffuser media does not remove the scaling, contact SSI for further instructions.`
- 膜片更换：`Unscrew diffuser from saddle.`；`Remove the retaining ring.`；`Gently pull the rubber disc membrane off the PP support.`；`Installation of the new sheath is done by reversing the above procedure. Apply non-petroleum lubricant such as liquid soap around the edges of membrane before tightening ring.`
- 安全门：手册未给出电气 LOTO/受限空间/坠池防护条款，只要求检修时关闭曝气池供气并排空/降水作业；条目施工时应按 CJJ 60-2011 3.2.2/3.2.4/3.2.5 设置安全门，手册自身安全原文不得弱化。

## 3. Trouble Shooting（手册印刷页 7–8；PDF 第 7–8 页）

- 位置与使用说明：故障排查位于运行说明 `OPERATION INSTRUCTIONS FOR AERATED BASINS` 的 `Trouble Shooting:` 小节，手册印刷页 7 开始、第 8 页续完。原文：`Below are symptoms and procedures to follow if inspection of the aeration system reveals abnormal operating characteristics.`
- 原文共 3 个现象、9 条 Possible Cause / Procedure（一个原因对应一条 Procedure；现象 3 的 c、d 两条 Procedure 均指向 `Reference items 1 and 2 above.`）。原文无印刷行号，本摘录按故障小节起始页与原文顺序编号为 `7-r1`–`7-r9`；`7-rN` 为项目编号，不是原厂编号。

### 3.1 原文现象（3 个，逐字）

- `Large volume of air in localized area:`
- `Decreased diffuser activity and increased backpressure noted at blower:`
- `Dissolved oxygen profile not satisfactory throughout basin:`

### 3.2 逐条 Possible Cause / Procedure 清单

- 现象 1 `Large volume of air in localized area:`（局部区域空气量过大）
  - `7-r1`：`Air leak in aeration piping.` → `Drain basin to access area in question. Maintain airflow to units. Inspect joints for evidence of breakage.`（曝气管路漏气 → 排空/降低池水位以接近问题区域，保持对曝气单元供气，检查接头是否有破损迹象）
  - `7-r2`：`Diffuser sheath damaged or missing.` → `Inspect diffuser units for sheath damage. Repair as required.`（曝气器膜片/护套破损或缺失 → 检查曝气单元膜片是否损坏，视需要修理/更换）
- 现象 2 `Decreased diffuser activity and increased backpressure noted at blower:`（曝气器活性下降且鼓风机背压升高）
  - `7-r3`：`Diffusers becoming fouled.` → `Access diffusers and inspect for external fouling.`（曝气器逐渐堵塞/结垢 → 接近曝气器检查外部堵塞/污垢）
  - `7-r4`：`Reduced blower discharge air volume.` → `Confirm blower operating point and rpm reading.`（鼓风机排出风量减少 → 核对鼓风机运行工况点和转速读数）
  - `7-r5`：`Restriction in air header.` → `Confirm isolation valve position on header and drops.`（空气总管/干管存在节流或堵塞 → 核对总管及下降管隔离阀位置）
- 现象 3 `Dissolved oxygen profile not satisfactory throughout basin:`（全池溶解氧剖面不理想）
  - `7-r6`：`Increased loading to system.` → `Confirm loading to system.`（系统负荷增加 → 核实进入系统的负荷）
  - `7-r7`：`Reduced blower discharge air volume.` → `Confirm blower operations.`（鼓风机排出风量减少 → 核实鼓风机运行）
  - `7-r8`：`Improper distribution of air in system.` → `Reference items 1 and 2 above.`（系统内空气分配不均/不当 → 参考上文第 1、2 项检查）
  - `7-r9`：`Air leak in system.` → `Reference items 1 and 2 above.`（系统漏气 → 参考上文第 1、2 项检查）

### 3.3 去重与解释注意点

- `7-r4` 与 `7-r7` 原文同为 `Reduced blower discharge air volume.`，但分属现象 2 与现象 3，Procedure 不同（前者查运行点/转速，后者查鼓风机运行）；B 施工应保留两条独立 cause_key，不合并、不把 7-r7 简化成无独立原文的原因。
- `7-r1` 对应曝气管路漏气，`7-r9` 对应系统漏气，原文分别位于现象 1 与现象 3；两者不互套，不把 7-r1 的检查方法直接写成 7-r9 的唯一处置。
- `Diffuser sheath` 在本手册中指橡胶膜片（前文 `utilize rubber membranes as the air diffusion media`，更换章节称 `rubber disc membrane`、`sheath`）；中文项目翻译统一写“膜片/护套”。
- 手册未给出漏气量、压力下降值、背压升高阈值、DO 剖面采样点数量/判定值、风量偏差、清洗周期、膜片寿命等数值；不得用产品样本/其他品牌手册补数值。
- 手册未列出电气控制、鼓风机内部故障或膜片材质化学耐受之外的故障表；不得把鼓风机或表面曝气机故障表搬入本系列。