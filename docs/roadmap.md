# 路线图

> 已完成事项与版本摘要见 [`../CHANGELOG.md`](../CHANGELOG.md)（逐任务整合记录归档在 [`archive/CHANGELOG-history.md`](archive/CHANGELOG-history.md)）；当前条目、原因、案例和测试统计见 [`STATUS.md`](STATUS.md)。本路线图最后更新：2027-01-02。

## 当前基线

- 15 大类 / 77 类型 / 129 个 active 系列 + 1 个 planned 系列（`flygt-n` 为未单列型号占位，不是缺口；新增 planned 类型 `long-shaft-pump` 立式长轴液下泵，只有通用树、无品牌系列与条目）。
- 1287 条故障中 429 条有案例旁证、858 条整条零案例；4053 条原因中 949 条有案例旁证、3104 条零案例。
- 417 篇案例全部已引用（未挂载 0 篇）；另有 138 篇不满足挂载条件的 C3 边界记录单独存放在 `references/case-boundaries/`，不计案例数。
- 12 条 active 多设备连锁模式（24 条原文引用，无 draft），见 [`cascade.md`](cascade.md)。
- 33 个 active 系列整线零案例，其中 22 个是仪表；零案例故障数：instrumentation 500/506、pump 102/262、dosing-disinfection 68/82、blower-aeration 38/85、valve-gate 26/42、dosing-mixing 25/51、filtration-membrane 21/24、screening 18/34、dewatering 16/105。

## 近期优先级

0. **v2.1.0（已完成，2027-01-01）**：A4 多设备/连锁故障层 cascade（12 条 active 有源模式、`scripts/cascade.py`、validate/eval/SKILL 集成，来源表见 [`cascade.md`](cascade.md)）；B1 立式长轴液下泵 planned 类型 + 通用未知型号树；C4 CHANGELOG 瘦身（历史归档）。未动 B2 零案例回补、B3 来源质量复核。
1. **v2.0.1（已完成，2027-01-01）**：A1 跨设备查库错配、A2 ABS 品牌别称歧义、A3 事实类选项核实、A5 结案复盘识别、C1/C2 发布入口、C3 回归用例；整改记录见 [`audits/skill-test-2027-01-01.md`](audits/skill-test-2027-01-01.md)。
2. **存量补案例优先，暂停继续扩张在线分析仪新类型**：instrumentation 已有 22 个整线零案例系列、500/506 条零案例故障，继续新增分析仪类型只会扩大零案例债务。先用 C 岗按现有 line 回补：pH/ORP 传感器（Hach pHD，25 条，已完成 0 案例）、TOC（24，已完成 0 案例）、总磷（22，已完成 1 条原因旁证）、总氮（20，已完成 0 案例）、硝酸盐（17）、余氯（17）、溶解氧（6）、悬浮物/污泥界面（各 7）。同品牌同系列/型号四要素优先；跨品牌/跨型号/跨设备仅作分级弱旁证，不套数值、不计型号级覆盖。任务 197（CA80TP）1 篇同型号厂商白皮书案例仅挂 `no-sample` c1（取样管堵塞；未写 930 报警原文，不挂 726/727），另 4 篇边界；任务 198（CA80TN）0 案例，4 篇边界（含平凉市生态环境局公开的庄浪厂 CA80TN 新机验收、江南/郫都设备清单、匿名 ZA80TN 服务短文）；任务 202（Hach TSS sc 悬浮物/污泥浓度传感器）0 案例，3 篇边界（WIOA 2022 跨品牌 TSS/MLSS 传感器可靠性会议论文、Hach 官方的匿名纸巾厂 TSS sc 正向应用案例、Hach 中国 TSS Ti7 SC 工业浓盐水正向试用）；任务 203（Hach SONATAX sc 污泥界面仪）0 案例，6 篇边界（Hach 中国支持中心角度报警/测量错误/更换配置文件/饮用水厂应用 4 篇 FAQ、重庆某污水厂二沉池正向应用、东华钢铁修复招标公告）；任务 206（E+H CA80AL 铝分析仪）0 案例，2 篇边界（E+H 官方产品页、阿仪科技第三方诊断代码库）；任务 205（Thermo Orion 2109XP 氟化物分析仪）0 案例，2 篇边界（IC Controls 匿名正向启动应用、华润守正采购平台试剂采购结果）；任务 208（E+H CA80CR 六价铬分析仪）0 案例，3 篇边界（E+H 官方产品页、阿仪科技第三方诊断代码库、厦门欣仰邦 S-CGWQCR601 匿名示例方案页）；任务 207（E+H CA80NO 亚硝酸盐分析仪）0 案例，1 篇边界（苏黎世 Werdhölzli 污水厂 CA80NO 正向监测应用）；任务 209（Hach APA 6000 碱度分析仪）0 案例，1 篇边界（济钢燃气电厂 APA6000 碱度应用）；任务 210（E+H CA76NA 钠离子分析仪）0 案例，3 篇边界（E+H 官方产品页、阿仪科技第三方产品页/通用 EH-ONLINE 服务案例、华能商城 CA76NA 上架商品页）；任务 211（Hach EZ3005sc 氯化物分析仪）0 案例，1 篇边界（Hach 中国官网 EZ3004 氯离子在石化企业空分空压装置透平凝液中的应用，非 EZ3005sc）；任务 212（Hach 3400 系列接触式电导率传感器）0 案例，3 篇边界（Hach 中国官网 GLI 3400 产品页、阿仪科技第三方产品页/通用“控制器和传感器”服务案例、试剂仪器网 GLI 3400/3700 耗材汇总）；任务 213（Hach TU5300 sc/TU5400 sc 在线激光浊度仪）0 案例，4 篇边界（Hach 中国云南水厂正向应用、捷克原水评估、嘉华众信通用进水/泵电流解析、得州 TCEQ 比对澄清函）；任务 214（E+H CA80COD 化学需氧量分析仪）新增 1 篇无型号弱旁证（KWZK 科威自控集团 COD 在线分析仪计量管光源附着物遮挡→定量失败报警→清除后恢复，挂 metering-failure 372，不计型号级覆盖），1 篇边界（灵台县城区生活污水处理厂 CA80COD 安装调试报告，同型号验收无故障）；任务 215（E+H CA80PH 正磷酸盐分析仪）0 案例，2 篇边界（比利时 Pasfrost 冷冻蔬菜厂工业废水 CA80PH 正向应用、TU Darmstadt 试验污水厂正磷酸盐长期比对）；任务 216（E+H CA80FE 铁离子分析仪）0 案例，2 篇边界（阿仪科技 CAV800-MM11 年度维护套件产品页、E+H 分析仪样本 CA80FE 矿泉水应用示例）；任务 217（E+H CA80SI 硅酸盐分析仪）0 案例，2 篇边界（E+H 官方案例 MPW Industrial Services 移动式 UF/RO 系统 CA80SI 正向替代、GETEC PARK.SWISS 能源中心 SWAS 面板 CA80SI 正向应用）；任务 218（E+H CA80HA 总硬度分析仪）0 案例，2 篇边界（E+H 官方 CAV800-R2 维护套件安装说明、CY80HA 试剂配制专用说明）；任务 219（AVK S36/S570 弹性座封闸阀）0 案例，1 篇边界（好期刊网转载给水管道工程范文正向提及 DN100 mm AVK 软密封闸阀，未写系列、无故障四要素）；任务 220（江苏蔚联 QLD 电动螺杆启闭机）0 案例，1 篇边界（何云轩等《PLC 在螺杆式启闭机预防螺杆压弯保护中的应用》，《江苏水利》2024 年第 4 期，匿名进水闸 PLC 测速保护改造，非 QLD 故障案例）。
3. **非仪表整线零案例按可检索性 + 运维价值分批补**：第一梯队 Graco Husky 1050、连成 WQX、Prominent CDLB 二氧化氯发生器（Grundfos CR 已补 1 篇 CR 噪音叶轮异物案例；KSB Etanorm 已有 1 篇振动案例，继续按高频原因补局部零案例）；第二梯队 Parkson RDT400、Huber Stepscreen、Amiad M100、AVK 闸阀、威联启闭机；冷却塔/微滤机/网格筛等 2–3 条小线暂缓。鼓风机曝气、加药混合、输送、除臭没有整线零案例，后续按高频原因补局部零案例。
4. **C3 边界分流**：未挂载材料统一进 `references/case-boundaries/` 并在同目录 `provenance.yaml` 登记，不再放进 `references/cases/`；边界记录不计覆盖、不硬挂，流程见 `docs/authoring-workflow.md` 第 5 节。今后新增/修改案例与手册同步登记 `references/provenance.yaml`。
5. **来源质量复核（排在存量补案例之后）**：优先把高价值条目中的第三方副本/来源不明转载替换为原厂或官方公开链接；换不到的保留 `source_tier: third_party_copy` 如实标注，不冒充原厂来源。链接巡检用独立脚本 `python scripts/link_check.py --write` 生成 `docs/audits/link-check-<date>.md`（不属 CI）。
6. **数据维护**：每次整合后运行 `python scripts/stats.py --write` 更新 `docs/STATUS.md`，再跑全量校验（`validate.py`、`unknown_diagnose.py --check` / `--check-paths`、`eval.py`）。
7. **内容边界**：未找到可溯源的完整公开手册/故障表的系列停在 planned 或明确「未收录」；不用论坛登录附件、通用 FAQ、跨品牌弱案例凑数。
