# 案例（型号级故障旁证，不挂载 cause_key）：西班牙 Vitoria-Gasteiz Crispijana 污水厂 4 台 ABS RW 6533 A100/12 在高浓度污泥下轴承频繁损坏、电机烧毁，后改用 RW 4814 A110/4（Sulzer 官方客户案例）

- 作者：Sulzer Ltd（官方客户案例，未署个人作者；文末署名 Iván Quintela, Area Coordinator, Municipal Water, Sulzer Pumps Wastewater Spain, S.A.）
- 标题：Sulzer mixers designed to tackle digested sludge（网页标题：Sulzer mixers designed to tackle digested sludge；网页副标题：RW 4814 mixers saved more than 30% in power consumption）
- 来源：Sulzer 官网 Case Studies / 官方 PDF 案例 A10289 en 12.2019（CASE STUDY 12/2019，Copyright © Sulzer Ltd 2019）
- 年份：2019-12（PDF 标注 12.2019；原文写工厂最近一次改造在 2016 年，旧机此前 “several years” 已安装）
- 原文：https://www.sulzer.com/en/shared/case-studies/sulzer-mixers-designed-to-tackle-digested-sludge
- 案例 PDF：https://www.sulzer.com/en/-/media/files/products/submersible-mixers/case-studies/sulzer_mixers_designed_to_tackle_digested_sludge_a10289.pdf
- 摘录日期：2026-12-26
- 样式与对象：对象为西班牙 Álava（Vitoria-Gasteiz）Crispijana 污水处理厂，由市政水务公司 Amvisa（Aguas Municipales de Vitoria-Gasteiz, S.A.）运营；处理规模 120,000 m³/day、500,000 population equivalent，1984 年投运。原文明确写 “Four submersible mixers of type ABS RW 6533 A100/12 were installed in the Crispijana WWTP several years back.” **RW 6533 A100/12 属于本 line 50 Hz 表内型号（650 mm、A 100/12、P2 10.0 kW、470 rpm、IP68）**。
- 故障与处置：4 台 RW 6533 A100/12 投用后不久，原文写 “all mixers started experiencing frequent bearing failures and motor burnouts. This was due to the high concentration of sludge, which makes mixing a tough task.” 即高浓度污泥工况下所有（该 4 台）搅拌器出现**轴承频繁损坏和电机烧毁**。Sulzer 建议并安装 2 台新的 ABS RW 4814 A110/4 替换未达到所需搅拌效果的旧机；产品数据段又写现场共装 3 台 RW 4814 A110/4（2 用 1 备）。原文说新机专为高浓度/浓缩污泥设计，带减速箱低速旋转；运行 3 年后表现良好，搅拌效果很好，消化池混合能耗（额定电流）降低 30% 以上（两台由 63.9 A 降至 43.6 A）。
- 边界说明：**不挂载任何 cause_key**。本案例虽为本 line 同型号 RW 6533 的真实公开故障案例，但手册 §7.2.1 的 7 条可能原因（浸没不足、曝气、转向相反、叶轮损坏、RW 导流圈受阻、RCP 流入锥受阻、安装件损坏/松动）**没有“轴承损坏”“电机烧毁”“污泥浓度过高/选型与工况不匹配”**。按“案例只做旁证、不新增原因”的规则，不能把本案例硬挂到 7.2.1-r1–r7 中任何一条；也不能把原案例 “高浓度污泥” 当作 RW 6533 的密度/浓度数值阈值（6% 是原文对 RW 4814 的适用描述，不是 RW 6533 限值；63.9 A→43.6 A、30% 节能也只是该厂改造数据）。**本文件是型号级故障旁证/工况边界记录，不计作任何 cause_key 的合格覆盖。**
- 与手册的关系：手册 §7.1/§7.2.1 只提 “heavy vibrations / uneven flow patterns”、叶轮/SD ring 检查、DI 与温度监测；手册 §4.1 说轴承为终身润滑、免维护，但本案例显示在极高污泥浓度工况下仍发生轴承频繁损坏和电机烧毁。该差异只能作为“选型/工况边界”备注，不得反写成手册原因。

## 中文摘要

西班牙 Vitoria-Gasteiz 的 Crispijana 污水厂（120,000 m³/d，50 万人口当量）在 2016 年改造前，现场装有 4 台 Sulzer ABS RW 6533 A100/12 潜水搅拌器（650 mm 桨径、A100/12、10 kW）。投用后不久，4 台搅拌器在高浓度污泥下频繁出现轴承损坏和电机烧毁。Sulzer 与业主讨论后，改用专门针对高浓度/浓缩污泥的 ABS RW 4814 A110/4（带减速箱低速运行；现场共 3 台，2 用 1 备）。运行 3 年后新机表现良好，搅拌效果改善，消化池混合的额定电流由 63.9 A 降至 43.6 A，节电 30% 以上。该案例是 RW 6533 型号级故障旁证，但故障原因不在手册 §7.2.1 的 7 条原因内，故不挂任何 cause_key。

## 原文摘录

The wastewater treatment plant of Crispijana, operated by the municipal water and sewage company Amvisa (Aguas Municipales de Vitoria-Gasteiz, S.A.), treats the wastewater from the city of Vitoria-Gasteiz, Álava, Spain. The plant has a capacity of 120’000 m³/day, 500’000 population equivalent. It has undergone a number of changes and extensions since it was opened in 1984. During the latest upgrade in 2016, the mixing problem caused by the high sludge content was solved.

The challenge

Four submersible mixers of type ABS RW 6533 A100/12 were installed in the Crispijana WWTP several years back. Before this, the treatment plant used another manufacturer’s brand. After a short period of time, however, all mixers started experiencing frequent bearing failures and motor burnouts. This was due to the high concentration of sludge, which makes mixing a tough task.

The solution

After thorough discussions with the customer, Sulzer suggested and installed two new submersible mixers of type ABS RW 4814 A110/4 to replace the ones that did not achieve the required mixing result. The new mixers are specifically designed for highly concentrated and thickened sludge. A gear box allowing low speed rotation makes the mixing of sludge possible. After three years in operation, the mixers perform well and deliver very good mixing results.

Customer benefit

The RW 4814 mixers are well suited for digested sludge with a concentration of more than 6%. The homogenization in the digester has improved significantly. The plant can now benefit from

- reduced repair costs
- efficient and trouble-free operation
- more than 30% savings in power consumption (rated current) of digester mixing
- previously, two mixers consumed 63.9 A – today two mixers consume 43.6 A

Product data

Three submersible mixers RW 4814 A110/4 – two in operation and one as stand-by – were installed in a round secondary digester with the following dimensions

- Diameter 20 m
- Circular sidewalls depth 4 m
- Center depth of conical tank floor 2 m
- Water level 4-6 m

CASE STUDY 12/2019

A10289 en 12.2019, Copyright © Sulzer Ltd 2019