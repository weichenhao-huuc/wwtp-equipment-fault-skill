# 案例：法国 Courtry 住宅雨水提升泵站浮球被井壁卡住，泵不能正常触发，排空解卡复位后恢复（跨行业弱旁证）

- 作者：Jonathan NEMCSEK（Prosocius Assainissement）
- 标题：Courtry : dépannage et réparation de pompe de relevage du réseau d’eaux pluviales d’une maison
- 来源性质：排水维修企业官方项目案例（Prosocius Assainissement）
- 发布时间：2026-05-28
- 原文：https://www.prosocius-assainissement.com/blog/realisations/courtry-depannage-reparation-pompe-relevage-reseau-eaux-pluviales-maison/
- 摘录日期：2026-12-27
- 备注：对象为法国 Seine-et-Marne 省 Courtry 一户住宅的雨水提升泵站（井深约 2 m、至重力流 10 m）；未写泵品牌、型号、功率。泵从支架脱落、歪倒进井内，浮球被卡在井壁，系统不能正常触发；庭院/车库被淹。维修包括排空井、取出泵、解除浮球卡阻、重新调整浮球、把泵固定回支架并加固排出管连接，反复试水后功能正常。只作“浮球被井壁/障碍物卡住→泵不能正常启动→排水失败”的跨行业 L2 弱旁证。

## 原文摘录

“Ce pavillon se situe à Courtry, entre Villeparisis et Chelles, en Seine-et-Marne, à l’est de Paris.”

“Il avait remarqué des difficultés d’évacuation, sans pour autant s’alarmer. Depuis, la situation a empiré et son garage a été inondé. Il a remarqué que sa pompe de relevage ne se déclenche que peu souvent et pour une durée courte.”

“Cette phase de diagnostic met en évidence une anomalie à l’origine de la panne de la pompe de relevage. Cette dernière s’est décrochée de son support et est tombée en biais dans la cuve. Ce faisant, le flotteur s’est retrouvé coincé contre la paroi, empêchant le bon déclenchement du système. L’eau n’étant plus évacuée convenablement, elle s’est accumulée jusqu’à inonder le garage en passant sous la porte.”

“Seul le flotteur semble non fonctionnel car bloqué. Le dépannage se décompose en plusieurs étapes : déblocage du flotteur ; réglage du flotteur pour permettre le déclenchement normal de la pompe ; remise en place de la pompe sur son support avec des fixations solides pour retrouver une position de fonctionnement stable ; reprise et sécurisation de la jonction de refoulement qui est incomplète.”

“Ces tests démontrent que l’installation est à nouveau pleinement fonctionnelle.”

## 使用边界（非原文）

- **对应 `pump-ebara-dlwc-no-start` `12-r1`（c1，浮球运动受阻）**：原文明确“浮球被卡在井壁（coincé contre la paroi），阻止系统正常触发”，排空后解除卡阻、调整浮球并试水恢复；只适用于带浮球开关的型号。虽然原文说泵偶尔短时触发，但核心故障是浮球被卡住导致不能正常触发，不是浮球本体损坏。
- **不挂 `12-r10`（c10，浮球开关故障或损坏）**：原文明确“Seul le flotteur semble non fonctionnel car bloqué”，是卡阻而非损坏；不要把它写成浮球失效。
- **多重故障提示**：泵同时从支架脱落、排出管连接不完整；维修同时恢复泵支架和排出管连接，不能把全部排水失败只归因于浮球卡阻。只作弱旁证，不作单因结论。
- **不扩展**：未写流量、扬程、电压、电流、缺相、反转、接触器、熔断器、机械密封等，不挂其他 `12-rN`。
- **不套用数值、不计型号级覆盖**：2 m 井深、10 m 距离、泵与浮球安装方式等均为该住宅项目当次记录，不是 EBARA DL W/C 的参数。