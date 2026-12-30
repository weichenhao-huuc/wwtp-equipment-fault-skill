# 案例：新西兰 Duvauchelle 水厂 WEDECO Spektron 25 紫外线灯管结垢与低 UVT 导致低强度报警（同品牌不同型号、低置信弱旁证）

- 论文标题：WATER TREATMENT FOR SMALL SUPPLIES – BALANCING RISKS AND COSTS
- 作者：Philip La Roche、Andrew Watson（CH2M Beca Ltd）；Craig Freeman（Filtration Technology Ltd）
- 出处：Water New Zealand Conference & Expo 2017（2017 年新西兰水务协会年会暨展览会）会议论文，共 15 页；案例见第 2.7 节 DUVAUCHELLE（PDF 第 9–11 页，印刷页以 PDF 页为准）
- 来源：Water New Zealand 官网文章页 https://www.waternz.org.nz/Resources/Article?Action=View&Article_id=1366 ；PDF 附件 https://www.waternz.org.nz/Attachment?Action=Download&Attachment_id=2808
- 摘录日期：2026-12-30
- 来源性质：行业协会会议论文（公开 PDF，作者单位为工程咨询公司 CH2M Beca 与过滤技术公司）；建议 provenance 按 `journal_article` 登记（会议论文）。
- 对象：新西兰基督城 Duvauchelle 供水处理厂（Duvauchelle WTP；2011 年 Christchurch City Council 建成，处理能力 500 m³/d；原水取自 Pipers Stream，经沉淀、Macrolite Kinetico 5 µm 标称压力过滤器 2 台并联、Z-core 1 µm 标称滤芯过滤器 3 台并联、UV 消毒、气体氯消毒）；UV 消毒设备为 **WEDECO Spektron 25，2 台并联**。
- 故障现象：至 2012 年该厂已出现明显运行问题，2013 年调查确认：介质过滤器和滤芯过滤器未能去除更细颗粒物，水厂无法满足 UV 进水浊度要求；UV 灯管因低强度（low intensity）经常报警，原因是灯管结垢/污染（fouling of the lamps）以及低 UVT，需要基督城市议会定期清洗灯管；浊度 >3–4 NTU 时介质过滤器快速堵塞，反冲洗增加、产水困难；浊度高于 6 NTU 时水厂无法保持达标而停运，长时间事件需罐车送水。
- 原因/检查：上游过滤不能有效去除细颗粒 → UV 进水浊度不能稳定达标；灯管/套管表面结垢污染 + 水体 UVT 低 → UV 强度下降并频繁触发低强度报警；原水高浊度/高色度使该类简单筒式过滤 + UV 工艺不适用。
- 处置：基督城市议会定期清洗灯管（原文 `requiring CCC to clean the lamps on a regular basis`）；2013 年 10 月试验将高浊度水自动切换阈值由 8 NTU 降至 5 NTU，但因原水量损失无法稳定满足需求；2014 年考虑三级滤芯过滤、增设介质过滤器+新 UV、混凝+直接过滤、混凝+斜板沉淀、膜处理等改造方案；后续重新评估时考虑更换为带自动擦拭机构的 UV 反应器（`replacing the UV reactor with an automatic wiping model`）。
- 结果：原文未给出最终改造完成或彻底解决的记录；截至论文成稿（2017 年）议会仍在重新评估经济有效的长期升级方案。可确认的处置结果是：通过定期清洗灯管应对低强度报警，但未根治上游过滤与高浊度/低 UVT 问题；更换自动擦拭 UV 反应器仅列为考虑方案，未写已实施及效果。
- **挂载建议**：只作同品牌不同型号、低置信弱旁证，建议挂：
  - `12.7-r11`（`Alarm: UV zu gering`，UV 强度/剂量过低）：原文明确 `The UV lamps regularly alarm due to low intensity, caused by fouling of the lamps as well as low UVT (requiring CCC to clean the lamps on a regular basis)`，直接支持“灯管/石英套管结垢污染 + 低 UVT → UV 强度低报警；清洗灯管后维持运行”的机理方向；对应手册原因 `Die Quarzrohre sind verschmutzt`、`Die UV-Transmission entspricht nicht den Anforderungen` 及处置 `Quarzrohre reinigen`。
  - `12.7-r12`（`Warnung: UV zu gering`，UV 强度低警告）：原文只写 regularly alarm due to low intensity，未区分是 Warnung 还是 Alarm；低强度报警可对应本手册 UV 强度低警告/报警的同一监测机理，作弱旁证，不能据此证明一定触发的是 Alarm 而非 Warnung。
- **不建议挂载**：
  - `12.7-r10`（灯管故障 `Fehler Strahler`）：原文只写低强度报警和灯管结垢，没有写灯管熄灭/损坏或 EVG 故障，不挂。
  - `12.7-r13`/`12.7-r14`（UVT 报警/警告）：原文写 low UVT 是低强度报警的原因之一，但没有写 UVT 测量仪发出 UVT 低报警或报警阈值，不硬挂 UVT 报警行。
  - `12.7-r18`（擦拭系统故障）：原文只把“更换为自动擦拭型号”列为考虑方案，未写现场在用设备带擦拭系统、擦拭卡阻或故障，不挂。
  - `12.7-r7`/`12.7-r8`/`12.7-r9`（流量低/设计流量高/流量高）：原文未写流量报警，不挂。
  - `12.7-r4`（反应器过温）、`12.7-r2`/`12.7-r3`（柜温/EVG 过温）：原文未涉及，不挂。
- **边界**：型号为 WEDECO Spektron 25（非本手册示例所列 Spektron 2e/5e/10e/15e–50e/75e/90e–4000e/6000e 的 e 系列命名），同品牌但不同系列/代际可能性高；按同品牌不同型号、低置信弱旁证处理，不计型号级覆盖、不套数值。原文中的 500 m³/d、5 µm/1 µm 过滤精度、8 NTU/5 NTU/6 NTU 浊度、3–4 NTU 反冲洗阈值等均为该厂工艺参数，不得写成 Spektron 设备阈值或通用选型值。原文 `fouling of the lamps` 是英文原文措辞，本案例不把它改写为“仅灯管本体结垢”；在 UV 语境下通常包含灯管/套管表面结垢，B 施工引用时必须保留原文并注明原文未逐词写 quartz sleeve。

## 原文摘录（Water New Zealand 2017 会议论文 PDF）

> In 2011 Christchurch City Council (CCC) installed a new treatment facility on the Duvauchelle water supply. The plant had a capacity of 500 m3/day, with a treatment process that consisted of:

> UV disinfection (Wedeco Spektron 25, 2 No. in parallel)

> DWSNZ protozoal compliance (3-log) was intended to be achieved through UV disinfection, with the upstream filtration needed to meet the UV feedwater turbidity requirements.

> By 2012 is was clear that there were performance issues with the Duvauchelle Water Treatment Plant (WTP), with the key issues identified in an investigations report in 2013 being:

> Finer particulates not being removed by the media and cartridge filters, and consequently the plant could not meet the UV feedwater turbidity requirements

> The UV lamps regularly alarm due to low intensity, caused by fouling of the lamps as well as low UVT (requiring CCC to clean the lamps on a regular basis)

> Media filters clog rapidly when turbidity is high (>3-4 NTU), causing increased backwashing and difficulties producing sufficient treated water.

> Experience has been that the plant is unable to maintain compliance above 6 NTU, and hence the plant is shut down. For extended duration events water has to be tankered at significant cost.

> This led to a re-think; and consideration of the option of an infiltration gallery, replacing the media in the media filter with an alternative, and replacing the UV reactor with an automatic wiping model.

> This supply is an example where the simpler cartridge filtration and UV disinfection technology has not been suitable for the higher turbidity and colour water that occurs after flood events.

## 使用边界（非原文）

- 本案例是小型供水厂技术路线评估会议论文，不是单次故障维修记录；没有给出报警代码、灯管数量、UV 强度值、UVT 数值、清洗周期或修复前后对比。
- 只借“灯管/套管结垢 + 低 UVT 与上游细颗粒去除不良 → UV 低强度报警；定期清洗可暂时维持运行”的机理方向；不把定期清洗写成根治方案，不把论文中“考虑更换自动擦拭反应器”写成已实施的故障修复。
- 同品牌不同型号（Spektron 25 vs Spektron e 系列）；不计型号级覆盖，不套数值，不新增原因。