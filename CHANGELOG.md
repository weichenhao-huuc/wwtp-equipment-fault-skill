# 变更记录

## 2027-01-02 任务 230：Cincinnati Fan Arrangement 4D 离心鼓风机（PB/PBS/SPB/LM）局部零案例回补（0 案例，3 篇边界）

- 对象：active 线 `centrifugal-blower-cincinnati-4d`（Cincinnati Fan（SPX Engineered Air Movement）Arrangement 4D 直联离心鼓风机，Models PB/PBS/SPB/LM；CF-23-IOM-24，ISSUED 05/2024；6 条故障、46 条原因；既有 8 篇跨品牌/跨系列/跨设备低置信弱旁证覆盖 12 条原因，其余 34 条原因零案例）。复核中文、英文及中国水协/省级水协、开放获取期刊、水务集团/水司/排水公司、机械/风机/环保设备协会、厂商官网与博客、会议/学位/专业书、政府公开运维与采购报告等 8 类渠道，未发现 Cincinnati Fan Arrangement 4D 同品牌同系列/同型号四要素公开维修案例，也未发现可挂到 6 条目标故障 / 34 条目标原因的合格同机理弱旁证；不新增原因、不改条目、不硬挂，目标故障与原因维持零案例。既有 8 篇弱旁证（`bkw-wulongkou-ventilation-retrofit`、`han-chuan-2025`、`huadong-motor-burn-2019`、`jingong-jsme-roots-base-vibration-2024`、`jingong-nitrogen-test-2018`、`li-lin-wwtp-2026`、`tai-yuan-wwtp-2026`、`zhongtian-wwtp-2026`）及已覆盖 12 条原因保持不动、不重挂。
- 新增 3 篇 C3 边界记录：`references/case-boundaries/beijing-9-wtp-blower-bearing-housing-2023.md`（中国水协官网 2023-09-24《情系供水三十余载 矢志守护“生命之源” --北京市自来水集团第九水厂检修分厂杨玉民》，来源北京水协，`official_public`）：第九水厂净三分厂综合池鼓风机（只写“美国产品”，无品牌/系列/型号）故障，经检测为设备轴承盒长期运行磨损、轴承间产生间隙；采用轴承盒去掉尺寸、加工镶配两个铜套修复，运行正常、提高效率、节约维修经费 3 万余元；仅写“鼓风机发生故障”，无噪声/振动/风量/过热/无法启动具体现象，非 Cincinnati 4D、非型号级，轴承盒不等于 motor bearings，不能挂 `excessive-noise` c6 或其他目标原因；`references/case-boundaries/wang-feng-2014-primary-air-fan-vibration.md`（王锋、刘新民、郎建新、李俊刚、王晓光《一次风机振动大原因分析与处理》，《内蒙古电力技术》2014, 32(03): 81-85，DOI:10.3969/j.issn.1008-6218.2014.03.006，`journal_article`）：神华内蒙古国华准格尔发电有限责任公司 1 号炉 A 一次风机（上海鼓风机厂 1788AB/1340 双支撑单吸离心风机，独立轴承箱/联轴器，非 4D）水平振动持续增大/波动最高超 100 μm，确定根本原因为质量不平衡及基础支撑刚度差，A 修紧固基础螺栓及动平衡后消除（最终水平 34 μm/垂直 22 μm）；四要素完整但跨行业跨结构，基础灌浆/地脚螺栓松动、轴承座支撑刚度变弱最接近已覆盖 `vibration` c9，原文未分别证实 c7/c8/c10，也不能挂 c4/c6；`references/case-boundaries/hangzhou-qige-blower-duct-expansion-joint.md`（中国城镇水务报《抢抓有利时机，杭州七格污水处理厂三期完成“一停多检”检修作业》，杭州排水供稿，页面未显示发布日期，`industry_media`）：三期鼓风机房 24 小时运行风机在割接停运窗口更换风管上漏气的伸缩节并紧固螺丝，避免漏气能源浪费并有效降低设备运行噪音；无品牌/系列/型号（不能确认 4D），未写风量过低/静压/噪声测量或本线故障现象，不能挂 `low-airflow` c5（Leaks or obstructions in duct work）或 `excessive-noise` 任一原因。3 篇均已登记 `references/case-boundaries/provenance.yaml`，不挂载、不计覆盖。
- 近失仅记录不建边界：中国水协 2021-05-30《未雨绸缪：污水厂关键设备预测性维护系统》（房琦等，给水排水公众号，单级离心鼓风机 860 kW/12 848 r/min、1# 鼓风机振动速度有效值 >4.5 mm/s 预测转子不对中/剩余寿命 47 d，技术综述/预测系统，无具名厂/型号/拆检修复）；Jitamitra Blowers 厂商博客三篇（vacuum-package-blower-noise、surface-coating-in-service-vibration、foundry-blower-start-method，匿名客户/营销文/非 4D）；FULI 轴承博客转述化工冷却塔皮带驱动风机轴承轴向加载案例；600 MW 一次风机主轴裂纹、300 MW 引风机基础/联轴器振动、化工尾气风机与高炉鼓风机故障等跨行业他结构论文；Cincinnati Fan 官网其他 Arrangement（1/2/4/4HM/8/9）手册、Manualslib 手册页、产品/经销页、市场报告；政府采购/运维考核/应急预案等。
- 文档：`docs/roadmap.md` C3 边界计数 150→153 并记录任务 230；`CHANGELOG.md` 新增任务 230 条目；`docs/STATUS.md` 无新增案例/引用，维持 stats 生成值；全量校验通过。

## 2027-01-02 任务 229：AAF SAAF PORTA-Scrubber 干式化学除臭装置存量补案例（1 篇弱旁证，2 篇边界）

- 对象：active 线 `dry-scrubber-aaf-porta`（AAF International SAAF PORTA-Scrubber PS-200 / PS-200NP / PS-500 / PS-500NP；7 条故障、47 条原因；既有 2 篇跨行业/跨设备弱旁证仅覆盖 `odors-smells` c1，其余 46 条原因零案例）。本轮按 8 类公开渠道检索 AAF/PORTA-Scrubber 同型号及干式化学洗涤器、水务监管、政府运行报告、开放期刊、中文文献与厂商/行业资料；未发现 AAF SAAF PORTA-Scrubber PS 系列同型号四要素公开案例。既有 2 篇弱旁证与 `odors-smells` c1 保持不动。
- 新增 1 篇跨品牌、其他干式化学洗涤器低置信弱旁证：`references/cases/gastonia-purafil-dry-scrubber-media-mismatch-2002.md`（Forbes 等，Proceedings of the Water Environment Federation 2002: 98–108，DOI 10.2175/193864702785140447，`journal_article`；题录经 Crossref 核对）。美国 Gastonia 市污水收集系统 junction manhole 的 Purafil 干式化学洗涤器（约 250 cfm，带风机）装入主要针对 H2S 的专用介质后 H2S 去除成功，但排气中硫醇和其他还原态硫化物仍残留；Purafil 提供可去除硫醇和低浓度 H2S 的不同介质混料后仍有二甲基硫醚（DMS）残留，再加二级浸渍活性炭后去除 DMS、成为该点位除臭方案。只挂 `dry-scrubber-aaf-porta-odors-smells` c3“Incorrect media installed.”（6.1-r3）中介质功能选型与臭气成分不匹配→更换适配介质的定性方向；原文并非装错床层/包装错标/滤材破损，不挂 c1/c2，不确认本线症状、不套 250 cfm/6 个月/费用/H2S 浓度或增加二级活性炭等步骤，不计型号级覆盖。
- 新增 2 篇 C3 边界：`references/case-boundaries/gastonia-2002-sulfatreat-media-bypass.md`（同论文 force main discharge point 的 SulfaTreat 500 cfm 干式化学洗涤器 H2S 去除仅约 90%，近查为气流沿罐体内壁短路旁通，加聚乙烯挡板条后 H2S 达标，再配二级浸渍活性炭除硫醇/DMS；旁通不属本线 46 条原因，不能挂 c2 或风量条目）；`references/case-boundaries/aaf-china-hospital-helipad-2009.md`（AAF 中国官网医疗中心屋顶 AHU 化学过滤改造案例：直升机尾气触发火警与恶臭，原标准化学过滤系统保护不足，AAF 称发现劣等化学过滤产品并改用定制金属模块填装 SAAFBlend GP；非 PORTA-Scrubber、匿名项目、厂商营销稿，原因不落 c2/c3，只作边界）。两篇均已登记 `references/case-boundaries/provenance.yaml`，不挂载、不计覆盖。
- 近失仅记录不建边界：AAF 中国官网 SAAFBlend GP/SAAFCarb MB/VariSorb HC 等产品页（纯产品宣传）、水协/水务报与法规维护条款（无具体厂/机故障处置）、City of Nevada 2020/2015 水务运行月报（湿式臭气洗涤器喷嘴/酸洗或泵站运行维护，非干式化学洗涤器，无故障归因）。
- 文档：`docs/roadmap.md` 基线与任务 229 摘要；`CHANGELOG.md` 新增任务 229 条目；`docs/STATUS.md` 由 stats 刷新；全量校验通过。

## 2027-01-02 任务 228：ProMinent Ultromat ULFa 连续流干粉絮凝剂制备装置局部零案例回补（0 案例，2 篇边界）

- 对象：active 线 `powder-dosing-prominent-ulfa`（ProMinent 普罗名特 Ultromat ULFa 连续流干粉絮凝剂制备装置，Powder feeder P1–P4，ULFa 0400/1000/2000/4000/6000/8000；16 条故障、55 条原因；1 篇跨型号低置信弱旁证 `jining-wwtp-atf4000-polymer-prep-2011` 覆盖 15-r1、15-r12、15-r24，整条 `dry-feeder-not-calibrated` 已覆盖，其余 15 条目标故障 / 52 条目标原因零案例）。复核中文、英文、德文及水协、开放获取期刊、水务集团/水司、行业协会、厂商技术文、会议/学位/专业书、政府监管与公开运行报告等 8 类渠道，未发现 ULFa 同品牌同系列四要素公开维修案例，也未发现可挂到 52 条目标原因的跨品牌/跨型号/跨结构同机理弱旁证；不新增原因、不改条目、不硬挂，15 条目标故障 / 52 条目标原因维持零案例。既有 `jining-wwtp-atf4000-polymer-prep-2011` 及已覆盖原因/条目保持不动、不重挂。
- 新增 2 篇 C3 边界记录：`references/case-boundaries/cao-yongjun-2023-integrated-dosing-commissioning.md`（曹永军、张德明、赵飞《一体化加药装置安装及调试技术》，《工程管理》2023 年第 4 卷第 7 期，DOI:10.12238/jpm.v4i7.6082，`journal_article`）：匿名某县城乡一体化净水厂项目一体化加药装置（三格箱体+干粉进料机+PLC，无品牌/型号），表二 9 条通用安装调试故障/原因/处理方法；非 ULFa、无具名厂站/单次事件，变频器控制方法/本地转远程、减压阀滤腔堵塞/压力改变、PLC 电源熔断器、PLC 编程器插口开关均不能挂目标原因；`references/case-boundaries/selian-2-mine-pam-dosing-tank-2021.md`（金锄头文库 2021-12-19《加药罐自动化改进设计》，作者单位鄂尔多斯市中北煤化工有限公司色连二号矿井，`third_party_copy`）：矿井水及生活污水处理站 PAM 自动加药罐（螺旋器+鼓风机投加、电动补水阀、PLC 控制，无品牌/型号），PLC 程序时序设计不合理（螺旋器与鼓风机只能同时增减、不能单独延长鼓风机）→输药管积粉堵塞→螺旋器频繁跳电/损坏、水质下降甚至出黑水，后用时间继电器/中间继电器改造旧控制柜；根因不在 52 条目标原因内、非 ULFa 结构，不能挂 `check-dry-feeder-vfd`、`powder-feeder-empty`、`stirrer-motor-protection` 或熔断器/总线等任一 cause。两篇均已登记 `references/case-boundaries/provenance.yaml`，不挂载、不计覆盖。
- 近失仅记录不建边界：澎湃新闻 2022-05-05 上海白龙港污水处理厂污泥二期供水管线用水量突变致絮凝剂制备水量波动/无法均匀混合药剂影响焚烧炉，调整离心脱水与流化床工艺 48 小时恢复（无品牌型号、无制备装置检查修复）；北京第九水厂污泥脱水系统改造（《给水排水》转载）加药螺杆泵进药口窝气干运转与离心机堰板过高（非 ULFa 干粉制备装置本体）；严凡涛等《絮凝剂制备与投加系统的设计和开发》（《中国矿业》2026, 35(6):153–159，匿名选煤厂给料器密封磨损→空穴→通风管改造，非水处理/非 ULFa/根因不在目标原因）；江西洪城水业环保官网 2025-04-13 宁都县污水处理厂配水井 PAM 加药装置螺杆泵机封损坏漏药抢修（对象为加药螺杆泵，不含）；豆丁网 PM2000 三腔絮凝装置调试说明、ProMinent 官网/文库 ULFa/ATF/ATR 手册副本、恒泰/巨川/新朗/Hydra-Pol 等其他厂家产品页与手册 FAQ、Dajiang 厂商博客匿名选煤厂案例（无具名厂/无检查修复细节）。
- 文档：`docs/roadmap.md` C3 边界计数 146→148 并记录任务 228；`CHANGELOG.md` 新增任务 228 条目；`docs/STATUS.md` 由 stats 刷新；全量校验通过。

## 2027-01-02 任务 227：Xylem/WEDECO Spektron 闭式管道 UV 反应器存量补案例（0 案例，2 篇边界）

- 对象：active 线 `uv-disinfection-wedeco`（24 条故障、65 条原因；4 篇跨品牌/同品牌不同型号低置信弱旁证覆盖 8 条原因，其余 57 条零案例；整条已覆盖的 `lamp-fault-alarm`、`lamp-lifetime-expired-warning` 及已覆盖原因保持不动）。复核英文、德文、中文及水厂/水务集团/监管审计/开放期刊/厂商公开渠道，未发现 Spektron 同品牌同系列四要素公开维修案例，也未发现可挂到 22 条目标故障 / 57 条目标原因的跨品牌同机理弱旁证；不新增原因、不改条目、不硬挂，目标条目与原因维持零案例。
- 新增 2 篇 C3 边界记录：`references/case-boundaries/epa-boyle-2026-spektron900e-wiper-warning.md`（爱尔兰 EPA 2026-05-01《Site Visit Report - SV34902 - Uisce Éireann（Boyle Regional）》，`official_public`）：同型号 Spektron 900e，审计时显示 19,180 h 和 `'wiper blade' warning alarm`，灯管小时超过 11,000 h（报告另处写 19,800 h）；未对擦拭片报警拆检/说明根因，审计后仅回复次日更换 UV 灯管，无擦拭环更换/复位/复测，不能挂 `wiper-ring-lifetime-expired-warning` c1 或 `wiper-fault-warning` c1/c2；`references/case-boundaries/falls-creek-2022-spektron250e-power-outage.md`（Falls Creek Alpine Resort Management Board《Water Quality Annual Report 2021-2022》，`official_public`）：2 台 Spektron 250e，2021-12-31 外部停电、备用发电机未启动、UPS 80 分钟后耗尽，UV 停机 57 分钟并供 8,000 L 未处理水，处置为恢复 UV、启用次氯酸钠、排查电气/SCADA/服务器并连续两天水质检测；属外部供电及备用电源失效，不属本线任何目标原因，不能挂 `power-signal-fault-warning` 或其他报警。两篇均已登记 `references/case-boundaries/provenance.yaml`，不挂载、不计覆盖。
- 近失仅记录不建边界：爱尔兰 EPA Abbeyleix 1 PWS 2025（Wedeco LBX 90e，非 Spektron 系列；14,484 h 超 14,000 h 服务阈值，56 m³/h 与 UVT 95% 验证条件同 75% 报警/70% inhibit 配置不一致，无故障处置结果）、Ballyclough WTP 2025（Spektron 25，审计日 UVT 95%、UVI 362 W/m²、流量 16.91 m³/h 均在验证范围内，无故障）、Xylem 9×Spektron 4000e 海水 RO 产水消毒正向案例、Xylem OptiDetect Cambridge 石英套管破损检测加装案例（非本线原因）、Water & Wastewater 2026 Wedeco vs Atlantium 与 Top 10 UV 通用文章（无具名厂站/型号/处置结果）。
- 文档：`docs/roadmap.md` C3 边界计数 144→146 并记录任务 227；`CHANGELOG.md` 新增任务 227 条目；`docs/STATUS.md` 由 stats 刷新；全量校验通过。

## 2027-01-02 任务 226：ProMinent OZONFILT® OZMa 1-6 A/O 臭氧发生设备局部零案例回补（0 案例，2 篇边界）

- 对象：active 线 `ozone-generator-prominent-ozma`（29 条故障、29 条原因；3 条原因已有跨品牌/无型号低置信弱旁证，其余 26 条零案例）。复核中文、英文、德文及水务/期刊/监管/厂商/行业媒体渠道，未发现 OZMa 1-6 A/O 同品牌同系列四要素公开维修案例，也未发现可挂到 26 条目标原因的跨品牌同机理弱旁证；不新增原因、不改条目、不硬挂，26 条条目 / 26 条原因维持零案例。既有 3 篇弱旁证（常州二厂 OZONIA CFL-5 滤网脏堵→r17、苏州相城水厂机柜水冷却板结垢→r18、常熟三水厂工艺用水流量低/断流→r20）及对应条目保持不动、不重挂。
- 新增 2 篇 C3 边界记录：`references/case-boundaries/tongxiang-guoyuanqiao-2009-cooling-water-retrofit.md`（中国污水处理工程网 2009-10-12《臭氧发生器循环冷却水系统改造案例》，`industry_media`）：桐乡果园桥水厂 WEDECO CFL-10 ×2、OZONIA SMO750 ×1，外部直流冷却水压力波动/夏季水温较高/微生物结垢腐蚀导致跳闸，2006 年改为内/外循环闭式冷却水系统后未再因冷却水跳闸；无 OZMa 12-r8 冷却水出口 >45 °C 或温度过高报警，处置为外部冷却水系统改造而非主机处置，不能挂 12-r8 或 12-r18；`references/case-boundaries/taihe-refinery-2023-ozone-generator-water-ingress.md`（岳阳长炼机电官网 2023-07-11 张捷，`manufacturer_article`）：塔河炼化 2# 污水臭氧发生器 B 套过电流跳闸、罐内进水，解体清洗 500 多根电极玻璃管后恢复 4.0 kg/h、VOC 达标；品牌/型号未写，OZMa 故障表无“罐内进水”原因，不能挂 12-r10 或 12-r19。两篇均已登记 `references/case-boundaries/provenance.yaml`，不挂载、不计覆盖。
- 近失仅记录不建边界：安全管理网 2007 年某炼油厂供水车间臭氧发生器视镜爆裂事故（无品牌型号/其他结构与安全泄压问题）、Xylem 赛莱默 Wedeco SMA500S 罐体底部泄漏翻新（匿名业主/厂商服务案例/无报警检查链）、兖矿能源臭氧系统漏点排查、杭州水务 BMT 臭氧浓度检测仪报警、Casper/Winfield 市政会议臭氧系统记录、Ashland 水厂臭氧系统改造、扬州国资委 2026-05-20 外置泵电磁阀微动开关（既有）、济宁中山公用进气压力偏低（既有）及采购公告（既有）。
- 文档：`docs/roadmap.md` C3 边界计数 142→144 并记录任务 226；`CHANGELOG.md` 新增任务 226 条目；`docs/STATUS.md` 由 stats 刷新；全量校验通过。

## 2027-01-02 任务 225：上海斯频德 CT/CTT 螺杆式逆流冷却塔存量补案例（1 篇跨型号弱旁证，1 篇边界）

- 对象：active 线 `cooling-tower-sprintf-ct`（3 条故障、8 条原因、原 0 条案例）。复核中文、英文、期刊、政府采购/维保、厂商与行业媒体公开渠道，未发现上海斯频德 CT/CTT 同品牌同系列四要素公开案例；新增 1 篇同品牌名称但不同法人主体、系列/型号未明写的跨型号弱旁证，仅覆盖 1/8 原因，不计同型号/型号级覆盖。
- 新增案例 `references/cases/sprintf-cub-cooling-tower-belt-slip-2025.md`（case_id `sprintf-cub-cooling-tower-belt-slip-2025`）：制冷快报 2025-08-12《售后服务快速响应解难题，获得客户高度认可》（“斯频德”供稿，`industry_media`）。服务方为大连斯频德环境设备有限公司（非本线手册主体上海斯频德），表扬信确认客户为江苏金斯瑞生物科技有限公司 CUB 冷却塔项目，未写 CT/CTT 系列/型号；现象为降温效果不佳及风机异响，现场判断皮带张力过松导致电机电流减小、风机叶片“丢转”（打滑）、风量不足，现场调节皮带张力后转速与风量提升、恢复降温工况。在 `references/faults/cooling-tower-sprintf-ct-fan-not-running-reverse.yaml` c4（风机皮带断开、裂纹或打滑）新增 case 来源，并登记 `references/provenance.yaml`；不挂其余 c1/c2/c3/c5，不挂冷却能力条目 c1，不套数值/日期/步骤，明确为非型号级弱旁证。
- 新增 1 篇 C3 边界记录：`references/case-boundaries/zyktservice-2026-qingpu-cooling-tower-bearing.md`（京乐企服 2026-09-20《上海青浦区某广场｜冷却塔减速机轴承损坏更换：从异响诊断到满载试车》，`industry_media`）：匿名某商业广场、无品牌/系列/型号，混述减速机本体/减速机轴承/电机轴承/皮带磨损，且原文自述具体检修记录需补录，不能挂 `abnormal-noise` c1/c2，只列边界。已登记 `references/case-boundaries/provenance.yaml`。
- 近失仅记录不建边界：SPX F400 冷却塔用户手册（其他品牌）、通用冷却塔维修教材/上海良一与京乐 FAQ、安庆经开区/京客隆/华润怡宝/南京一院/华润等斯频德冷却塔维保/填料/风机采购公告（无具体故障四要素）；既有 B1–B9 近失不重复。
- 文档：`references/catalog.yaml` 更新本线 note；`docs/roadmap.md` 更新案例/故障/原因/边界统计（新增 1 篇案例、1 处原因/1 条条目有弱旁证、C3 边界 141→142）并记录任务 225；`docs/STATUS.md` 由 stats 刷新；`CHANGELOG.md` 新增任务 225 条目；全量校验通过。

## 2027-01-02 任务 224：SPIRAC SPIROSEP® Grit Vortex 旋流沉砂器存量补案例（0 案例，1 篇边界）

- 对象：active 线 `vortex-grit-separator-spirac-spirosep`（7 条故障、22 条原因、0 条案例）。复核英文、中文/型号及政府水务公开来源（含市政议程与监管技术指南），未发现 SPIRAC SPIROSEP VGXX 同品牌同系列/同型号四要素公开现场故障案例，也未发现可挂的跨品牌同机理弱旁证；不新增原因、不改条目、不硬挂，7 条条目 / 22 条原因维持零案例。
- 新增 1 篇 C3 边界记录：`references/case-boundaries/ofwat-2026-inlet-works-technical-guide.md`（英国水监管机构 Ofwat《Wastewater Inlet Works – A Technical Guide》，2026-03，`official_public`）：通用介绍进水泵站沉砂（含涡流沉砂池原理）、泵/格栅/液位流量监测、失效模式与 BAU 维护/翻新改造活动；未提 SPIRAC/SPIROSEP/VGXX，无具名厂站、无故障事件、无检查原因、无处置结果，仅泛提更换老化电机/叶轮、检修轴承/齿轮箱，不能映射本线 22 条原因。已登记 `references/case-boundaries/provenance.yaml`，不挂载、不计覆盖。
- 近失仅记录不建边界：Pelican Rapids City Council 2026-11-24 agenda packet 的月度维护记录（2026-10-19 “Grit Vortex — oil level ok”，例行巡检正常项，无厂家/型号/故障）、SPIRAC 官网 SPIROSEP IOM QR 版（与主源同文手册）、SPIRAC Product Catalogue 2022（产品样本）、Envirotec/Water Projects/Modern Pumping Today 的 SPIRAC 供货与 FINEGUARD 格栅应用新闻、Readington-Lebanon 基础设计报告（Lakeside SpiraGrit 新建选型）、Wastewater Engineering 教材与 NAU 2024 学生设计；既有近失 The Dalles/Marshall PISTA 年报、重庆水务鱼洞厂扬州天雨气提式旋流沉砂器维修项目、宝应同方氾水厂管道维修采购等不重复。
- 文档：`docs/roadmap.md` C3 边界计数 140→141 并记录任务 224；`CHANGELOG.md` 新增任务 224 条目；全量校验通过。

## 2027-01-02 任务 223：Hydrotech HDF 12/16/20/24 转鼓微滤机存量补案例（0 案例，1 篇边界）

- 对象：active 线 `microfilter-hydrotech-hdf12`（2 条故障、8 条原因、0 条案例）。复核中文、英文、北欧多语种、水协、开放获取期刊与水务公开材料，未发现 HDF 12/16/20/24 同品牌同系列四要素公开案例，也未发现可挂的跨品牌同机理弱旁证；不新增原因、不改条目、不硬挂，2 条条目 / 8 条原因维持零案例。
- 新增 1 篇 C3 边界记录：`references/case-boundaries/as-2024-hydrotech-hdf1604-prefiltration-pilot.md`（Tobias Asp、Joana Nunes、Susanne Tumlin《Prefiltration pilot study with drum filters》，《Water Practice and Technology》2024, 19(5): 1836–1848，DOI 10.2166/wpt.2024.094，`journal_oa`）：瑞典 Rya 污水厂 HDF1604（Hydrotech Veolia）中试，报告高进水流量或高 SS 导致滤元堵塞与 490 mm 自动旁路及例行维护，无“水位到液位传感器仍不启动/时间继电器设定时间到仍不停机”故障和本线 8 条原因诊断；HDF1604 是否对应 HDF16 变体原文未说明，不能硬挂、不套数值。已登记 `references/case-boundaries/provenance.yaml`，不挂载、不计覆盖。
- 近失仅记录不建边界：ManualsLib 与人人文档 HDF12/16/20/24 手册副本/中文译稿（重复 p37 故障表，非现场案例）、Veolia 官方鼓式过滤器中文样本、Tidskriften Vatten 微筛综述、SINTEF 2021 Hias/IVAR 示范厂报告（反洗喷嘴/热水冲洗/结构件开裂/主驱螺栓断裂）、徐仲辉 2017 AQUA 滤布滤池改 PLC 定时反洗、POWERSTEP D1.2 中试、中信环境 GLK1600-06 纤维转盘滤池采购公告。
- 文档：`docs/roadmap.md` C3 边界计数 139→140 并记录任务 223；`CHANGELOG.md` 新增任务 223 条目；全量校验通过。

## 2027-01-02 任务 221：Hach EZ sc 系列在线锰分析仪存量补案例（0 案例，1 篇边界）

- 对象：active 线 `manganese-analyzer-hach-ez-sc`（12 条故障、16 条原因、0 条案例）。复核中文、英文、水协、期刊、水务与监管公开渠道，未发现 EZ1025sc / EZ2725sc 同品牌同型号四要素公开现场故障案例，也未发现可挂的跨品牌同机理弱旁证；不新增原因、不改条目、不硬挂，12 条条目 / 16 条原因维持零案例。
- 新增 1 篇 C3 边界记录：`references/case-boundaries/hach-ezsc-mineral-water-manganese-application-2025.md`（Hach 官方《Iron and Manganese Analysis in Mineral Water Industry》DOC0405210274，`official_pdf`）：仅介绍矿泉水行业铁锰监测与去除工艺，表格列 EZ1025sc（450 nm 甲醛肟比色法）并泛述自动校准/清洗/报警和试剂监测；无具名厂/站、无故障现象/检查原因/处置结果，未写 EZ2725sc，不能硬挂任何 cause。已登记 `references/case-boundaries/provenance.yaml`，不挂载、不计覆盖。
- 近失仅记录不建边界：Hach 官方 EZ2003 揭阳/合肥水厂正向应用（非本线型号、运行正常）、Hach EZ 系列选型问答/样本、仪器信息网 EZ 系列铁/锰应用与总锰比对文章、丹麦 VIA 大学 EZ1024/EZ1025 正向研究、上海阔思 EZ 系列产品页通用故障 FAQ（匿名无具体厂/机）、成都首创取水口在线监测运维采购公告（仅采购/运维要求）、WTF3000-Mn 等其他品牌产品页。
- 文档：`docs/roadmap.md` C3 边界计数 138→139 并记录任务 221；`CHANGELOG.md` 新增任务 221 条目；全量校验通过。

## 2027-01-02 任务 220：江苏蔚联 QLD 型电动螺杆启闭机存量补案例（0 案例，1 篇边界）

- 对象：active 线 `penstock-weilian-qld`（4 条故障、10 条原因、0 条案例）。在任务 71 既有 B1–B17 边界基础上复核中文、英文与《江苏水利》期刊官网等公开来源，未发现江苏蔚联 QLD 同品牌同型号四要素公开现场故障案例，也未发现可挂的跨品牌同机理弱旁证；不新增原因、不改条目、不硬挂，4 条条目 / 10 条原因维持零案例。
- 新增 1 篇 C3 边界记录：`references/case-boundaries/he-yunxuan-2024-screw-hoist-plc-protection.md`（何云轩、李扬、陈宇潮、沈炜皓、张歆《PLC 在螺杆式启闭机预防螺杆压弯保护中的应用》，《江苏水利》2024 年第 4 期第 66–69 页，文章编号 1007-7839（2024）04-0066-0004，`journal_oa`）：以匿名“淮河入江水道某进水闸”螺杆式启闭机改造为例，分析下行卡阻/下限位开关未及时动作可致螺杆压弯、电动机过载，提出拉绳编码器 + PLC 测速保护并做短接限位开关试验；未写厂家/型号（不能确认 QLD）、无具名站、无实际故障检查修复过程，开关未动作不等于凸轮松动/微动开关损坏，不能挂行程控制、电机烧毁等任一 cause。已登记 `references/case-boundaries/provenance.yaml`，不挂载、不计覆盖。
- 近失仅记录不建边界：东台安丰船闸卷扬式启闭机钢丝绳卷筒及主滚轮更换单一来源成交公告（供应商为江苏蔚联水利机械制造有限公司，非 QLD 螺杆启闭机、无故障四要素）、DB32/T 3834—2020《水利工程螺杆式启闭机检修技术规程》（通用规程，含本线没有的门体/螺杆条目）、乍浦镇/安庆泵站运维要求文件、QLD 说明书网页副本与 B2B 产品页。
- 文档：`docs/roadmap.md` C3 边界计数 136→138（含任务 219 的 1 篇边界与本任务 1 篇）并记录任务 219/220；`CHANGELOG.md` 新增任务 220 条目；全量校验通过。

## 2027-01-02 任务 218：Endress+Hauser CA80HA 总硬度分析仪存量补案例（0 案例，2 篇边界）

- 对象：active 线 `hardness-analyzer-eh-ca80ha`（24 条故障、56 条原因、0 条案例）。复核中文/英文/多语种/官网站点与招标验收渠道，未发现 CA80HA 同品牌同型号四要素公开现场故障案例，也未发现可挂的跨品牌同机理弱旁证；不新增原因、不改条目、不硬挂，24 条条目 / 56 条原因维持零案例。
- 新增 2 篇 C3 边界记录：`references/case-boundaries/endress-ca80ha-cav800-maintenance-kit-2025.md`（E+H 官方 CAV800 维护套件安装说明 71223025，2025-05，仅部件清单与维护说明，无故障事件，`official_pdf`）；`references/case-boundaries/endress-ca80ha-cy80ha-reagent-mixing-2018.md`（E+H 官方 CY80HA 试剂配制专用说明 SD02143C/07/EN/02.18，2018-12-03，仅配制/储存说明，无故障事件，`official_pdf`）。两篇均已登记 `references/case-boundaries/provenance.yaml`，不挂载、不计覆盖。
- 文档：`docs/roadmap.md` C3 边界计数 132→136（含任务 217 的 2 篇边界与本任务 2 篇）并记录任务 217/218；`CHANGELOG.md` 新增任务 218 条目；全量校验通过。

## 2027-01-02 任务 216：Endress+Hauser CA80FE 铁离子分析仪存量补案例（0 案例，2 篇边界）

- 对象：active 线 `iron-analyzer-eh-ca80fe`（25 条故障、58 条原因、0 条案例）。按 8 类渠道复核，未发现 CA80FE 同品牌同型号四要素公开现场故障案例，也未发现可挂的跨品牌同机理弱旁证；不新增原因、不改条目、不硬挂，25 条条目 / 58 条原因维持零案例。
- 新增 2 篇 C3 边界记录：`references/case-boundaries/ainstru-ca80fe-cav800-maintenance-kit-2027.md`（阿仪科技 CA80FE 年度维护套件 CAV800-MM11 产品页，仅产品配置/销售说明，无故障事件，`third_party_copy`）；`references/case-boundaries/endress-analyzers-brochure-ca80fe-mineral-water-2022.md`（E+H 分析仪总样本 CA80FE 矿泉水应用示例，仅应用示例无故障四要素，`manufacturer_article`）。两篇均已登记 `references/case-boundaries/provenance.yaml`，不挂载、不计覆盖。
- 文档：`docs/roadmap.md` 边界计数 128→132（含并发任务 215 的 2 篇边界与本任务 2 篇）并记录任务 215/216；`CHANGELOG.md` 新增任务 216 条目；`docs/STATUS.md` 由统计脚本复核；全量校验通过。

## 2027-01-02 任务 214：Endress+Hauser CA80COD 化学需氧量分析仪存量补案例（新增 1 篇无型号弱旁证，1 篇边界）

- 对象：active 线 `cod-analyzer-eh-ca80cod`（27 条故障、63 条原因、0 条同型号四要素案例；原有 4 条无品牌/无型号跨品牌弱旁证保持不动）。按 8 类渠道逐类复核，未发现 CA80COD 同型号四要素公开现场故障案例；不新增原因、不改条目、不硬挂。
- 新增 1 篇跨品牌/无型号弱旁证：`references/cases/kwzk-cod-metering-failure-light-barrier-fouling-2025.md`（KWZK 科威自控集团 2025-03-10 企业门户文章，正文只写“光度比色法化学需氧量分析仪”，未确认 CA80COD；报定量失败报警、计量管光源处白色附着物遮挡无法定量、清除后报警消失；仅旁证 372 定量失败/进样过程错误，挂 `cod-analyzer-eh-ca80cod-metering-failure` c1，不计型号级覆盖，`industry_media`，已登记 `references/provenance.yaml`）。
- 新增 1 篇 C3 边界记录：`references/case-boundaries/lingtai-wwtp-ca80cod-commissioning-report-2020.md`（灵台县城区生活污水处理厂 CA80COD 安装调试报告，同型号但为验收报告，各项考核合格、无故障事件，不挂载、不计覆盖，`third_party_copy`，已登记 `references/case-boundaries/provenance.yaml`）。
- 文档：`references/catalog.yaml` 本线 note 同步为 5 条弱旁证；`docs/roadmap.md` 更新案例/边界计数（416→417 篇案例、123→128 篇边界，含并发任务 213 的 4 篇边界）并记录任务 213/214；`CHANGELOG.md` 新增任务 214 条目；全量校验通过。

## 2027-01-02 任务 212：Hach 3400 系列接触式电导率传感器存量补案例（0 案例，3 篇边界）

- 对象：active 线 `conductivity-analyzer-hach-3400`（16 条故障、20 条原因、0 条案例）；按 8 类渠道逐类复核，未找到具名厂站 + Hach 3400 系列（3422/3433/3444/3455）接触式电导率传感器 + 本线 20 条故障/警告（ADC 失败、校准进行中/到期/未校准、电导率过高/过低、零点过高/过低、温度过高/过低、测量超范围、传感器缺失、更换提醒、输出保持、线性温度补偿/补偿表超范围等）+ 检查原因 + 处置结果的公开四要素案例，不新增原因、不改条目、不硬挂，维持 0 案例。
- 新增 3 篇 C3 边界记录并在 `references/case-boundaries/provenance.yaml` 登记：`hach-china-3400-product-page-2027.md`（Hach 中国官网 GLI 3400 产品页，正向说明 3422/3433/3444/3455 子系列与 DRY-CAL 校准，无现场故障，`manufacturer_article`）；`ainstru-hach-3400-product-page-2027.md`（阿仪科技第三方产品页，服务案例为匿名模板化“控制器和传感器”通用应用，未写 3400 系列/子型号与现场故障，`third_party_copy`）；`cnreagent-hach-3400-consumables-2022.md`（试剂仪器网 2022-05-12 耗材汇总，GLI 3400/3700 合并列出标液货号与通用维护提示，无现场故障四要素，`third_party_copy`）。
- 文档：`docs/roadmap.md` 更新边界记录 119→123 篇（含并发任务 211 的 1 篇与任务 212 的 3 篇）并记录任务 211/212；`CHANGELOG.md` 新增任务 212 条目；全量校验通过。

## 2027-01-02 任务 210：Endress+Hauser CA76NA 钠离子分析仪存量补案例（0 案例，3 篇边界）

- 对象：active 线 `sodium-analyzer-eh-ca76na`（15 条故障、19 条原因、0 条案例）；按 8 类渠道逐类复核，未找到具名厂站 + CA76NA + 钠离子分析仪本体故障/诊断（E1 初始浓度或 MBF 通道、E2 ∆U 过高、E3 标定重复性、E4/E5 钠电极斜率、E6/E7 pH 电极斜率、E10 无样品、E20 超限、E30/E31 无标液、E32 pH 过低、调试首次标定误差、更换标液后管路空气、H+ 干扰等）+ 检查原因 + 处置结果的公开四要素案例，不新增原因、不改条目、不硬挂，维持 0 案例。
- 新增 3 篇 C3 边界记录并在 `references/case-boundaries/provenance.yaml` 登记：`endress-ca76na-product-page-2027.md`（E+H 官网产品介绍页，正向说明与选型参数，无现场故障，`manufacturer_article`）；`ainstru-eh-ca76na-product-page-2027.md`（阿仪科技第三方产品页，服务案例为匿名模板化 EH-ONLINE 通用应用，未写 CA76NA 型号与现场故障，`third_party_copy`）；`huaneng-mall-ca76na-listing-2027.md`（华能商城 CA76NA-AAAD6E41/AAAE1E41 上架商品页，仅目录/供货信息，无故障四要素，`official_public`）。
- 文档：`docs/roadmap.md` 更新边界记录 115→119 篇（含并发任务 209 的 1 篇与任务 210 的 3 篇）并记录任务 209/210；`CHANGELOG.md` 新增任务 210 条目；全量校验通过。

## 2027-01-02 任务 208：Endress+Hauser CA80CR 六价铬分析仪存量补案例（0 案例，3 篇边界）

- 对象：active 线 `chromium-analyzer-eh-ca80cr`（21 条故障、61 条原因、0 条案例）；按 8 类渠道逐类复核，未找到具名厂站 + CA80CR + 六价铬分析仪设备类故障/常规诊断（标定失败、比色皿污染、光度计故障、无样品、液体不足、泵管/过滤垫寿命、泄漏检测、冷却/加热温度等）+ 检查原因 + 处置结果的公开四要素案例，不新增原因、不改条目、不硬挂，维持 0 案例。
- 新增 3 篇 C3 边界记录并在 `references/case-boundaries/provenance.yaml` 登记：`endress-ca80cr-product-page-2027.md`（E+H 官网产品介绍页，正向说明与选型参数，无现场故障，`manufacturer_article`）；`ainstru-eh-ca80cr-diagnostic-codes-2027.md`（阿仪科技第三方诊断代码库，自述摘自 BA01245CZH_0822-00.pdf，140 条 Liquiline 代码且混有传感器/扩展通道，无现场事件，`third_party_copy`）；`xmsiyb-cr6-analyzer-anonymous-cases-2027.md`（厦门欣仰邦 S-CGWQCR601 方案页，非 CA80CR，成功案例自述为示例且匿名，无四要素，`third_party_copy`）。
- 文档：`docs/roadmap.md` 更新边界记录 109→115 篇（含任务 205/207/208）并记录任务 205/207/208；`CHANGELOG.md` 新增任务 208 条目；全量校验通过。

## 2027-01-02 任务 206：Endress+Hauser CA80AL 铝分析仪存量补案例（0 案例，2 篇边界）

- 对象：active 线 `aluminum-analyzer-eh-ca80al`（21 条故障、61 条原因、0 条案例）；按 8 类渠道逐类复核，未找到具名厂站 + CA80AL + 设备类故障/常规诊断（标定失败、比色皿污染、光度计故障、无样品、液体不足、泵管/过滤垫寿命、泄漏检测、冷却/加热温度等）+ 检查原因 + 处置结果的公开四要素案例，不新增原因、不改条目、不硬挂，维持 0 案例。
- 新增 2 篇 C3 边界记录并在 `references/case-boundaries/provenance.yaml` 登记：`endress-ca80al-product-page-2026.md`（E+H 官网产品介绍页，正向说明与选型参数，成功案例栏无 CA80AL 现场故障，`manufacturer_article`）；`ainstru-eh-ca80al-diagnostic-codes-2026.md`（阿仪科技第三方诊断代码库，自述摘自 BA01245CZH_0822-00.pdf，210 条 Liquiline 代码且混有传感器/扩展通道，无现场事件，`third_party_copy`）。
- 文档：`docs/roadmap.md` 更新边界记录 97→109 篇（补齐前几轮未同步的边界数）并记录任务 206；`CHANGELOG.md` 新增任务 206 条目；全量校验通过。

## 2027-01-02 任务 203：Hach SONATAX sc 污泥界面仪存量补案例（0 案例，6 篇边界）

- 对象：active 线 `sludge-blanket-analyzer-hach-sonatax-sc`（7 条故障、12 条原因、0 条案例）；按 8 类渠道逐类复核，未找到具名厂站 + SONATAX sc + 表 5/表 6 错误/警告（SENSOR MEASURE、POS. UNKNOWN、AMPL DIAG、MOIST、SENSOR ANGLE、SYSTEM ERROR、REPLACE PROFILE）+ 检查原因 + 处置结果的公开四要素案例，不新增原因、不改条目、不硬挂，维持 0 案例。
- 新增 6 篇 C3 边界记录并在 `references/case-boundaries/provenance.yaml` 登记：`hach-china-sonatax-angle-alarm-faq-2018.md`、`hach-china-sonatax-measure-error-faq-2018.md`、`hach-china-sonatax-replace-profile-faq-2018.md`、`hach-china-sonatax-application-faq-2018.md`、`hach-china-chongqing-wwtp-sonatax-application-2018.md`（均 `manufacturer_article`，Hach 中国支持中心通用 FAQ/正向应用）；`donghua-steel-sonatax-repair-tender-2026.md`（采招网转载东华钢铁修复招标公告，仅采购需求且规格与 SONATAX sc 手册不一致，`third_party_copy`）。
- 文档：`docs/roadmap.md` 更新边界记录 91→97 篇并记录任务 203；`CHANGELOG.md` 新增任务 203 条目；`validate.py` 1287/1287 全通过。

## 2027-01-02 任务 202：Hach TSS sc 悬浮物/污泥浓度传感器存量补案例（0 案例，3 篇边界）

- 对象：active 线 `suspended-solids-analyzer-hach-tss-sc`（7 条故障、11 条原因、0 条案例）；按 8 类渠道逐类复核，未找到具名污水厂 + Hach TSS sc 系列 + 表 1/表 2 报警或告警 + 检查原因 + 处置结果的公开四要素案例，不新增原因、不改条目、不硬挂，维持 0 案例。
- 新增 3 篇 C3 边界记录并在 `references/case-boundaries/provenance.yaml` 登记：`wioa-2022-yarra-valley-tss-reliability.md`（WIOA Victoria Conference 2022 会议论文，Yarra Valley Water 9 座污水厂 TSS/MLSS 传感器，跨 4 厂商、2 原理，无 Hach TSS sc，问题是单点/多斜率校准曲线而非本线报警原因，`journal_article`）；`hach-tissue-mills-tss-sc-fiber-loss-2023.md`（Hach 官方纸巾厂 TSS sc 正向应用，匿名纸厂，无传感器故障四要素，`manufacturer_article`）；`hach-china-tss-ti7-brine-2019.md`（Hach 中国 TSS Ti7 SC 工业浓盐水正向试用，匿名化工厂、工业异场景，无故障四要素，`manufacturer_article`）。
- 文档：`docs/roadmap.md` 更新边界记录 88→91 篇并记录任务 202 边界清单；`validate.py` 1287/1287 全通过。

## 2027-01-02 补 1 篇公开维修案例（Grundfos CR 运行异响—清理叶轮异物）

- 新增案例 `references/cases/suqian-jintianhu-cr-noise-foreign-object.md`：宿迁供水公司官网“员工天地”《金田湖畔增压水泵拆修小结》（机电设备部 曹锴，原页未标注发布日期，`official_public`）。对象金田湖畔一台增压泵，原文仅称“格兰富CR泵”（同品牌同系列、非具体型号级）；前期运行有异响，拆修时清理叶轮中的异物，两次调整后达到预想运行效果。
- `references/faults/vertical-multistage-pump-grundfos-cr-noise.yaml`：新增 `c4`“叶轮内异物/堵塞（10.9 噪音表未列，案例补充）”，triage 增 `q4` 拆检叶轮分支（`q3` 的 b/c 转入 `q4`；`q4=a` → `c4`，其余 → `other`）。手册 `10.5-r2/10.6-r1` 仅作“泵内杂质堵塞→清洁”机理旁证，不把 10.5 原因改写成 10.9 噪音表原因；同系列 CR 非具体型号级，不套用拆装步骤/时间/未给数值，不挂 c1–c3。
- 种子：`tests/triage_paths.jsonl` 更新 `t3918`/`t3919` 补 `q4`，新增 `t5722`（`q1=b,q2=b,q3=b,q4=a` → `conclude:c4`）；`eval.py` 9768/9768。`stats.py --write` 更新：案例 415→416 篇，原因 4052→4053 条，有案例条目 428→429，零案例条目 859→858；零案例整线 34→33（非仪表 12→11，Grundfos CR 出列）。
- 同步复核 KSB Etanorm SYT 机封弹簧污泥案例：沿用 2026-12-31 边界结论（变型不同、匿名项目、原因不在现有 cause 表，不可强挂 c9），维持 `references/case-boundaries/ksb-etanorm-syt-seal-leak-spring-sludge.md` 不挂载；本轮未改该边界文件。
- 文档：更新 `docs/roadmap.md` 基线数字、`docs/one-pager.md` 与 `docs/demo-3min.md` 的 `eval` 项。

## 2027-01-02 入口兜底改接安全观察网关（71 棵树）

- 针对“77 棵树都有 `blocked_on`、入口说‘说不清’直接挂起”的体验问题，只做数据迁移、不新增 schema/登记表/知识条目：照长轴液下泵 `q_basic_observe` 样板，为 71 棵树新增安全观察网关节点，把入口 `unclear/other` 的“说不清/观察不足”分支由直连 `blocked_on` 改为先进入网关；复用原入口现象分类作为观察选项，只有“现场没人能实际观察”才落到原挂起终点（`no_idea`）。
- 覆盖：71 棵树迁移；1 棵（`long-shaft-pump`）已有网关；5 棵入口无此模糊兜底分支不动。终点集合与 kind 不变：77 棵树 / 1803 个终点，`concluded` 1125 / `safety_stop` 22 / `blocked_on` 656 / 违规 0。
- 种子：`tests/unknown_paths.jsonl` 60 条入口兜底种子改为 `[原选项, "no_idea"]` 仍落原挂起终点，新增 6 条经网关进入具体现象分支的种子（`up1262`–`up1267`）；路径总数 5445→9241，跳答事实种子 41074→69759；`eval.py` 9767/9767 全过，`stats.py --write` 已同步 `docs/STATUS.md`。
- 校验：`unknown_diagnose.py --check` 77/77、`--check-paths` 77 类型/9241 路径/1803 终点、`--check-facts` 69759 组全过；`registry_tests.py --check`、`validate.py` 1287/1287、`stats.py --check` 全过。迁移脚本 `scripts/migrate_unknown_observe_gateway.py`；说明见 `docs/audits/unknown-tree-observe-gateway-2027-01-02.md`。
- 边界：`blocked_on` 总数不变；现场确实无人观察、需要仪表测量或拆检的终点仍按原合同挂起，不为了“清零”编造结论；104 个仅靠 `visual-basic`/`fault-code-crosscheck` 的弱判别终点继续等现场真实数据校准。
- 产品化整理（不改知识/引擎）：新增 `docs/one-pager.md`（一页纸：定位/成果/差异/边界/所需支持）与 `docs/demo-3min.md`（3 分钟演示脚本，命令与关键输出均实跑核对），README 增加入口链接。

## 2027-01-02 终点合同去重、分析仪物理判别与试验注册表

- `blocked_on.resume_map` 不再手写：656 个挂起终点的结果映射统一由 `discriminators[].outcomes` 自动汇总；校验器检查跨试验同键冲突与残留 `resume_map` 一致性，渲染器直接输出汇总结果。
- 13 棵分析仪树补齐物理判别（`analyzer-calibration-check`、`analyzer-sample-flow-check`、`analyzer-electrode-check`、`analyzer-clean-check`、`analyzer-display-power-check`），其余短分析仪树也至少挂 2 条取样/标液校准试验，减少对 `fault-code-crosscheck` 的单一依赖。
- 判别试验库升级为正式注册表 `references/tests.yaml`：每条登记 `instrument`、`requires_power_off`、`who`、`safety_note`、`how`、`default_outcomes`、`used_by`；新增 `scripts/registry_tests.py --write/--check` 并接入 CI。共享试验共 89 条，全部被树引用。
- 15 个设备大类各抽 1 棵代表树做现场可行性人工复核（共 156 个 `blocked_on` 终点）：12 棵树修正错配的判别试验与结果分支（如 `screw-pump`、`drum-screen`、`surface-aerator`、`scraper`、`belt-filter`、`self-cleaning-filter`、`submersible-mixer`、`chlorinator`、`screw-conveyor`、`penstock`、`cooling-tower`、`vortex-grit-separator`），3 棵复核通过（`bio-odor-control`、`dissolved-air-flotation`、`turbidity-analyzer`）；新增 1 条 `chlorine-system-check` 试验（氯气系统分段核对/真空保持/防护下检漏，要求受训人员佩戴规定防护并监护，禁止未防护靠近、带压拆检、敲击或明火；通用 `leak-trace` 不适用于氯气），共享试验 90 条；复核报告见 `docs/audits/field-feasibility-review-2027-01-02.md`。
- 未知树子系统机械收口：`references/tests.yaml` 90 条试验全部新增 `applies_to_categories`（15 个大类 id），`registry_tests.py --check` 与 `unknown_diagnose.py --check` 校验“树上挂的试验必须适用于该树大类”，CI 同步生效；全库扫描出的 14 棵树 / 23 个错配终点（`sample-path-check` 误挂非分析仪、`manual-barring` 误挂拍门/闸门/分析仪擦拭器等）已改挂适用试验，复扫 0 违规。至此未知型号树子系统封版，后续仅接受现场真实数据校准。
- 交互层新增跳答引擎（不动树与知识条目）：`unknown_diagnose.py --facts '{"节点id":"选项key"}'` 与 `triage.py --facts` 一次收口、只停在第一个未决分叉；`triage.py --hypotheses` 输出按条目 prior+证据记录数排序的原因清单（注明非现场概率）；新增 `unknown_diagnose.py --check-facts`（77 棵树 5445 条路径、41074 组前缀/全量/非法/多余事实种子）并接入 CI；`SKILL.md` 对话策略改为 A 逐问 / B 一次收口 / C 假设清单三档自适应；接口定义见 `docs/jump-answer-engine.md`。

## 2027-01-01 — 未知树终点 schema v2（样板：长轴液下泵）
- 新增 `docs/unknown-tree-endpoints.md` 与共享判别试验库 `references/unknown-discriminators.yaml`。
- `long-shaft-pump.yaml` 升为 `schema_version: 2`：24 个终点改为 `concluded` 9 / `safety_stop` 1 / `blocked_on` 14，全部 `blocked_on` 带 `blocked_on` 合同与 `discriminators`；`o_need_observation` 拆为问题节点 `q_basic_observe` + 挂起终点 `o_observe_blocked`。
- `scripts/unknown_diagnose.py` 支持 v2 校验与渲染（并列嫌疑保留、必须带判别试验/谁做/结果映射）；v1 树兼容不变；更新 `tests/unknown_paths.jsonl` 11 条长轴路径期望。

## 2027-01-02 — 未知树终点收口统计、CI 基线与最差 10 棵树清单
- `scripts/stats.py` 增加未知树终点四类占比（concluded / safety_stop / blocked_on / 违规），`docs/STATUS.md` 自动生成“未知树终点收口”一节。
- 新增 `references/unknown-legacy-baseline.json`，`unknown_diagnose.py --check` 只拦 v1 树新增无判别 suspected/teardown，存量冻结不一次清完。
- 新增 `scripts/unknown_audit.py` 与 `docs/audits/unknown-tree-endpoints-2027-01-02.md`，按违规终点数量/占比排出最差 10 棵树迁移队列。
- 存量 76 张 v1 树全部迁移至 schema v2（`scripts/migrate_unknown_trees_v2.py`）：全库 77 张树 / 1803 个终点，`concluded` 1125、`safety_stop` 22、`blocked_on` 656、违规 0；`tests/unknown_paths.jsonl` 354 条 suspected 期望同步改为 teardown，共享试验库新增 5 条仪表类试验与默认分支。
- 按审计清单人工细化前 3 棵高风险树（`dry-powder-dosing`、`dry-scrubber`、`bar-screen`）的 `blocked_on` 判别试验与结果分支；共享判别试验库扩充至 32 条（新增加药参数/供水/输入信号/阀门/驱动/总线/机械卡阻/安装边界/系统静压/工况/介质/风机机械/电机/格栅机械控制工艺等试验）。
- 继续人工细化 `air-operated-diaphragm-pump`、`dissolved-air-flotation`、`sodium-hypochlorite-generator` 共 55 个 `blocked_on` 合同（气动隔膜泵液端/空气阀拆检、溶气泵/真空/刮渣/排泥/加药/出水工艺、次氯酸钠发生器安全联锁/氢气/空气流量/盐度电极），共享判别试验库扩充至 52 条。
- 完成审计队列最差 10 棵树的 `blocked_on` 合同人工细化：本轮处理 `bio-odor-control`、`roots-blower`、`centrifugal-blower`、`fiber-disc-filter` 共 58 个终点（生物床/活性炭床/分析仪、罗茨与离心风机拆检/承压安全阀/转向、纤维转盘滤布/反洗/液位仪表），共享判别试验库扩充至 67 条；最差 10 棵累计 178 个 `blocked_on` 全部改为针对性试验与结果分支。
- 继续细化 `submersible-sewage-pump`、`integrated-dosing-system`、`gate-valve`、`uv-disinfection` 共 55 个 `blocked_on` 合同（潜污泵吊泵/密封/过载测量、加药系统吸程/背压/阻尼器/控制与现场检查、闸阀阀板/密封面/密封试验/水锤汽蚀、UV灯管/石英套管/UVT/流量/冷却/信号/擦拭系统），共享判别试验库扩充至 84 条；累计完成 14 棵树 233 个 `blocked_on` 的人工细化。

> 这里只保留按版本/日期整理的变更摘要；逐任务主审整合记录与历史状态快照已归档到 [`docs/archive/CHANGELOG-history.md`](docs/archive/CHANGELOG-history.md)。当前仓库统计以自动生成的 [`docs/STATUS.md`](docs/STATUS.md) 为准。

## v2.1.0（2027-01-01）并发连锁层与长轴液下泵通用树

- **A4 多设备/连锁故障层 cascade**：新增 `references/cascade.yaml`（12 条 active 模式，24 条原文引用；只收 CJJ 60-2011 条文/条文说明或仓库已收录案例能逐字核对的链，挂不到源的原 seed-003 删除、不留 draft）、`scripts/cascade.py`（`--list` / `--match` / `--json`；返回候选链顺序、来源出处、`out_of_scope` 工艺拦截与 `need_user_choice` 多设备歧义提示）、`docs/cascade.md`（来源表与种子处置说明）；`scripts/validate.py` 增加连锁层校验（active 必须有源、quote 逐字核对、mechanism 不含数值/品牌、draft 不得发布）；`SKILL.md` 增加第 0.5 步与多设备硬规则；`stats.py` 增加 cascade 统计。
- **B1 长轴液下泵**：`references/catalog.yaml` 新增 planned 类型 `long-shaft-pump`（立式长轴液下泵，别名含长轴液下泵/液下泵/长轴泵，无品牌系列与条目）；新增 `references/unknown-trees/long-shaft-pump.yaml`（15 节点/24 终点，通用物理因果树）；`scripts/unknown_model.py` 增加 `pump_long_shaft` 卡片与关键词/描述分类；`scripts/unknown_diagnose.py` 增加映射；`scripts/resolve.py` 支持显式叫法与“电机在地上、很长一根轴伸到池底/泵房顶”的描述定位。
- **C4 CHANGELOG 瘦身**：逐任务主审记录与历史状态快照移至 `docs/archive/CHANGELOG-history.md`，主文件只留版本摘要；README 目录与链接同步。
- **C3 回归**：新增 `tests/cascade_cases.jsonl` 13 条、identify i668–i669、unknown_cases un336–un337、unknown_paths up1238–up1261（24 个新终点全覆盖）；全量 eval 9761/9761、unknown_diagnose --check 77/77、--check-paths 77 类型/5124 路径/1803 终点、validate 1287/1287 + 连锁层通过、stats --check 一致。
- **本轮未做**：B2 存量/仪表零案例回补、B3 来源质量分级复核、cascade 之外的新连锁模式扩充。

## v2.0.1（2027-01-01）现场测试整改

- A1 查库跨设备防错配：`catalog.match_token` 对短英文别名做词边界匹配；`resolve`/`lookup` 多系列命中按设备子类/大类收窄并按最长命中词判主系列；未给型号时命中条目须与定位到的具体设备类型/系列一致。
- A2 品牌别称：`sulzer-j`、`abs-xfp-pe1-pe3`、`abs-rw400-650-ng` 增加 `ABS` 别名，只报 ABS 返回歧义清单。
- A3/A5 SKILL.md：事实类选项现场核实要求；已结案复盘识别提示。
- C3：新增回归用例 c1725–c1728、i665–i667；归档 `docs/audits/skill-test-2027-01-01.md`。
- C1/C2：README 顶部补 30 秒快速开始与输入→输出示例；发布 v2.0.1。

> 逐任务主审整合记录与历史状态快照见 [docs/archive/CHANGELOG-history.md](docs/archive/CHANGELOG-history.md)。
