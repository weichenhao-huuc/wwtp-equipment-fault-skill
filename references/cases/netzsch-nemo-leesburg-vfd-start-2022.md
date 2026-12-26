# 案例（品牌级边界案例，不挂载任何 cause_key，不计合格覆盖）：美国弗吉尼亚州 Leesburg 水厂 NETZSCH NEMO 螺杆泵无法自动启动、手动盘车后才能运行（Wood Equipment Company 案例）

- 作者：Wood Equipment Company（弗吉尼亚州经销商的官网公司新闻/案例页，文末未署个人作者；文中出现 WEC Territory Sales Manager Brent Yager、NETZSCH 的 Jeff Bye / Brian Polkowski、Schneider Electric 的 Robert Burks / Mike Caccia / Scott Simpson）
- 标题：Wood Equipment Company Case Study: Town of Leesburg, VA Water Treatment Plant
- 来源：Wood Equipment Company（woodequip.com）官网 Products / Company News 案例页
- 原文：https://woodequip.com/products/case-study-town-of-leesburg-va-water-treatment-plant/
- 发布时间：2022-03-02
- 摘录日期：2026-12-26
- 来源性质：**泵经销商（NETZSCH 弗吉尼亚州经销商）发布的公开案例文章**，不是期刊论文、不是 NETZSCH 官方客户案例 PDF、不是第三方检测报告；文中未给出检测报告、故障件照片或维修记录编号可独立复核。
- 样机与对象：美国弗吉尼亚州 Leesburg 水厂（Town of Leesburg, VA Water Treatment Plant）一套（a set of）NETZSCH NEMO 渐进容积式/螺杆泵，安装在沉淀池（settling tanks）底部用于抽污泥，2009 年由外州总承包商和经销商随水厂扩建安装，2021 年春季联系 Wood Equipment Company 求助；原文只写 **NETZSCH NEMO**，**没有写具体系列/型号/口径/级数/是否 NM BY**，不能归为任何具体 line 的型号级案例。
- 现象：原文 "When the pumps are called to run, the rotors will not begin turning without forced mechanical assistance by Town maintenance personnel."；泵通常每小时自动启动一次、每次运行 5–10 分钟；运行时 "the pumps’ metal rotor and rubber stator would appear to be bound together and unable to turn freely"，维护人员需用大管钳（a large pipe wrench）把转子和定子“掰开”才能运行；停机后再次"seize up"，不能自动启动。原文未给出电流、压力、介质温度、含固率、粘度、定子外观/尺寸、是否干转、是否灌泵等数据。
- 处置经过：
  1. 先调整现有 Siemens 变频器（VFD）运行参数，未解决；
  2. 推测 Siemens VFD 偏小（7.5 HP 电机、Siemens 7.5 HP Heavy Duty VFD），更换为两台 Schneider Electric Altivar 660 10 HP Heavy Duty VFD，**新 VFD 仍不能启动泵**；
  3. 联系 NETZSCH，NETZSCH 提供新定子和一台更大的 10 HP 电机，安装后**仍不能自行启动**；
  4. 引入 Schneider Electric 技术支持，制定处理方案并调整 VFD 多个高级参数（advanced settings），泵正常启动；多次启停验证正常。原文未列出具体 VFD 参数名、调整值、最终根因，也未说清到底是哪一项改动解决。
- 结果：原文称"After more than 10 years, the problem that had plagued the Town of Leesburg’s Water Treatment Plant was finally solved."，多次启停验证正常。
- **边界说明（必须保留）**：
  - **不挂载任何 cause_key**。原文没有泵的具体型号，也**没有写明最终根因**（只说调整了 VFD 多个高级参数后正常），未说明是启动转矩设置、VFD 参数配置还是别的控制策略问题；不能把本案例硬挂到 8-r1（新泵/新定子静摩擦过大）、8-r2（电气设备与电源不匹配）、8-r12/8-r23（转速过低/过高）中的任何一条。8-r1 的处置是灌泵/手动盘车和甘油润滑，本案例最后靠 VFD 高级参数解决，并不是定子静摩擦被 8-r1 处置消除；NETZSCH 换新定子后仍不能自启，也不能反推“新定子静摩擦”是根因。
  - **品牌级、非型号级**：原文仅写"Netzsch NEMO pumps"、7.5 HP 电机、Siemens/Schneider VFD；并未写 NM BY 或任何泵规格/订货型号。按项目规则，只写品牌/系列、未写具体型号的案例只能作边界记录，不挂原因、不计任何 line 的合格覆盖；不得当作 NM BY 的型号级案例，也不得把 Leesburg 的 7.5 HP、10 HP、每小时 5–10 分钟、2009 年安装等数字当 NM BY 的参数/阈值。
  - 与手册的关系（旁证，不写成手册原因）：手册第 2–3 页 2011 年 VFD 专页要求 NETZSCH 螺杆泵必须使用 **constant torque VFD**，并解释降速时恒功率 VFD 可能扭矩不足；第 5 章要求首次启动前灌泵、检查旋向、严禁干运转/关闭阀憋压运行。本案例确实是螺杆泵启动问题、且最终通过 VFD 高级参数解决，提示现场遇到“电机和 VFD 外观/容量都正常但泵带不动/不能自启”时，除手册故障表 8-r1、8-r12、8-r2 外，还应核对 VFD 转矩/启动设置是否与螺杆泵匹配；但这只是本案例的品牌级经验，**不是手册 8-r1–8-r30 中任何一条的改写或新增原因**，也不能据此说“调 VFD 就能解决 NM BY 启动问题”。
  - 本案例还提示“换了新定子/更大电机仍不能自启”并不能单凭现象排除控制/VFD 参数问题；但该结论只作现场追问背景，不挂 cause_key、不写入型号条目阈值。

## 中文摘要

美国弗吉尼亚州 Leesburg 水厂（2021 年春季求助）有一套 2009 年装于沉淀池底、用于抽污泥的 NETZSCH NEMO 螺杆泵。泵通常每小时自动启动一次、运行 5–10 分钟，但停泵后再启动时金属转子与橡胶定子像“粘住/卡死”一样，必须维护人员用大管钳手动盘车才能转动，停机后又卡住，持续多年。经销商 Wood Equipment Company 先调整 Siemens VFD 参数无效，将 7.5 HP VFD 换成 10 HP Schneider Altivar 660 仍不能自启；NETZSCH 提供新定子和更大的 10 HP 电机更换后仍不能自启；最后 Schneider 技术支持调整 VFD 多个高级参数后泵正常启动，多次启停验证正常。原文未写具体泵型号（只写 NETZSCH NEMO），也未给出最终根因和 VFD 参数细节。本文件仅作品牌级边界记录：不挂任何 8-rN，不能当 NM BY 型号级案例或阈值来源，不计合格覆盖。

## 原文摘录（与网页正文的人工摘录，标点/拼写照原文）

> The Town of Leesburg, VA had been dealing with a problem with a set of progressive cavity pumps at their water treatment plant since shortly after the pumps were installed in 2009. The Netzsch NEMO pumps were originally supplied and installed as part of a plant expansion by an out-of-state general contractor and distributor. Town representatives contacted Wood Equipment Company (WEC), the Virginia distributor of Netzsch pumps, in the early spring of 2021 for assistance. They described the problem to the WEC Territory Sales Manager as follows: When the pumps are called to run, the rotors will not begin turning without forced mechanical assistance by Town maintenance personnel.

> For background, these Netzsch Progressive Cavity Pumps are pumping sludge off the bottom of a pair of settling tanks. Typically, the pumps are automatically called to run once per hour for 5 to 10 minutes. However, when they received the run command, the pumps’ metal rotor and rubber stator would appear to be bound together and unable to turn freely. The Town’s personnel would have to use a large pipe wrench to break the two components free from one another in order for the pump to run. After stopping, the pump would again seize up and be unable to run automatically.

> Brent first tried adjusting the run parameters in the existing Siemens Variable Frequency Drives (VFDs). This did not correct this issue, so it was theorized that the Siemens VFDs were slightly undersized for the application. Progressive Cavity pumps have an interference fit between the rotor and stator, which requires a large amount of torque to initially start the pump. The motor on the pump was 7.5HP, and the Siemens VFD was also 7.5HP Heavy Duty. The Town agreed that the VFDs were undersized, and opted to replace the Siemens VFD with a pair of Schneider Electric, Altivar 660 series VFDs in 10HP Heavy Duty. After the new VFDs were installed, Brent returned to the facility to continue troubleshooting, but unfortunately the new VFD was still not able to start the pump.

> Brent then contacted Netzsch’s excellent tech support team to help with the problem. Netzsch gladly sent a new Stator and two of their management team down to help troubleshoot the pumps. On top of that, they also supplied a larger 10HP motor to provide more starting torque. Once the parts were installed, the team tried again, but the pump still would not run on its own. The team was surprised, but undeterred.

> Schneider’s tech support gave Brent recommendations for adjusting several advanced settings within the VFD to hopefully make the pumps run as designed. Brent returned to the Town with one of the Schneider representatives to assist. They were able to make the suggested adjustments quickly, and sent the run command. The drive engaged the pump motor and it ran perfectly. Success!! Several starts and stops were made on the pump to ensure it operated correctly. After more than 10 years, the problem that had plagued the Town of Leesburg’s Water Treatment Plant was finally solved.

（页面署名/分类：Posted in Company News and tagged #Netzschpump/#schneiderelectric/#townofleesburg/#woodequip；文中未出现具体泵型号、未出现“NM BY”。）