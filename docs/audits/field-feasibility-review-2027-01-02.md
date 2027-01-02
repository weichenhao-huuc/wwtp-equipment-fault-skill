# 未知型号树现场可行性人工复核（2027-01-02）

> 范围：按 15 个设备大类各抽 1 棵代表树，逐个 `blocked_on` 终点核对“判别试验在现场做不做得到、仪表/停电/防护前提是否写清、结果分支是否对应下一步”。本轮不改 schema、不加注册表机制、不动 cascade 层；只修正树内试验选择与结果分支，并补 1 条氯气安全检漏专用试验。

## 总览

- 复核大类：15 个；代表树 15 棵；覆盖 `blocked_on` 终点 156 个、按树去重后的判别试验 138 条。
- 修正：12 棵树（更换错配试验、补必要的第二判别试验、为关键端点改写贴合故障的结果分支）。
- 复核通过、未再改动：3 棵树（`bio-odor-control`、`dissolved-air-flotation`、`turbidity-analyzer`，此前已人工细化/补齐分析仪物理试验）。
- 共享试验注册表：89 → 90 条，仅新增 `chlorine-system-check`；其余全部复用既有试验，`used_by` 已重算。

## 逐类复核结果

| 大类 | 代表树 | blocked_on | 结论 | 本轮改动要点 |
| --- | --- | ---: | --- | --- |
| pump | `screw-pump` | 10 | 修正 | 定子/转子磨损改拆检并给“磨损/未见异常”分支；磨损终态补拆检；电气控制/整定改 `drive-check`/`motor-check`；漏液终态改 `leak-trace`；轴承/齿轮疑似补拆检 |
| screening | `drum-screen` | 9 | 修正 | 堵塞/驱动/过载终点由路径/擦漏/盘车改为 `screen-mechanical-check`（栅缝/螺旋/减速机/轴承）；结果分支区分机械异常与电气保护复查；观察不足补 `motor-check` |
| blower-aeration | `surface-aerator` | 11 | 修正 | 叶轮损坏改停机拆检；减速机/轴承改 `blower-bearing-check`；过载/电气改为 `drive-check`；测量不足改 `motor-check` |
| sludge-scraper | `scraper` | 13 | 修正 | 刮板/链条/链轮/张紧统一用 `rake-mechanical-check` 并拆出“调紧/更换/试运”分支；驱动/过载改 `filter-drive-check`/`motor-check` |
| dewatering | `belt-filter` | 12 | 修正 | 张紧/挤压压力/挤压辊/刮泥板改拆检；驱动清洁用 `filter-drive-check`；电气/过载改 `drive-check`/`motor-check`；漏液终态改 `leak-trace` |
| filtration-membrane | `self-cleaning-filter` | 9 | 修正 | 原 8 个终点全部只挂 `fault-code-crosscheck`，改为按故障族分派：压差控制→传感器+参数，反洗→阀门+反洗试验，转子→拆检，进水→供水/压力表，控制器→接线+电气控制 |
| dosing-mixing | `submersible-mixer` | 11 | 修正 | 叶轮磨损/安装不良→吊出 `pump-internal-check`；轴承疑似先听诊定位再拆检；电气/整定→`drive-check`/`motor-check`；漏液→密封检查 `pump-seal-check` |
| dosing-disinfection | `chlorinator` | 7 | 修正（安全重点） | 原 `leak-trace`“擦干后观察”不适用于剧毒氯气，改用新增 `chlorine-system-check`（受训人员+规定防护+监护，禁止未防护靠近/带压拆检/敲击/明火/强扭）；通风/结霜改为可观察项；计量管/浮子进水改关气源后拆检干燥；真空保持/供气分段核对写入结果分支 |
| odor-control | `bio-odor-control` | 15 | 通过 | 此前已按生物床/活性炭床/分析仪细化，本轮复核试验均可在现场由相应工种执行 |
| conveying | `screw-conveyor` | 10 | 修正 | 不输送终态误挂绝缘电阻，改为点动核对转向 `blower-reverse-check` + 物料卡阻 `mechanical-jam-check`；电气/整定改 `drive-check`/`motor-check`；轴承/齿轮箱改 `blower-bearing-check` |
| valve-gate | `penstock` | 11 | 修正 | 电气故障改 `drive-check`+急停/限位 `safety-wiring-check`；液压故障由盘车改为压力表+拆检；卡阻由接线检查改拆检；控制异常由拆检改接线+驱动；机械/驱动疑似补拆检/驱动复核 |
| heat-exchange | `cooling-tower` | 10 | 修正 | 风机不转/反转补 `blower-reverse-check`；轴承改 `blower-bearing-check`；结构松动/共振改 `installation-boundary-check`；冷却不足改性能试验+仪表/供水；水量不足改供水+液位路径检查 |
| flotation | `dissolved-air-flotation` | 18 | 通过 | 此前已细化溶气泵/真空/刮渣/排泥/加药/出水工艺，本轮复核通过 |
| instrumentation | `turbidity-analyzer` | 5 | 通过 | 已含故障代码核对及显示/清洁/标液/取样物理试验，本轮复核通过 |
| grit-removal | `vortex-grit-separator` | 5 | 修正 | 齿轮箱缺油改 `blower-bearing-check`；提砂泵磨损补拆检；对中不良改写为对中/连接分支并保留拆检；保护整定与观察项可行 |

## 新增试验说明

`references/tests.yaml` 新增 1 条 `chlorine-system-check`（氯气系统分段核对/真空保持/防护下检漏），原因：通用 `leak-trace` 的默认程序是“擦干后观察渗漏点”，对氯气泄漏既不符合安全防护要求，也不能覆盖真空保持与供气分段核对。新条目录入 `instrument: none`、`who: 受训人员（佩戴规定防护并监护）/授权服务`、剧毒/禁带压拆检/禁敲击/禁明火安全注记与 6 条默认分支；具体时长、阈值仍要求按随机手册，不写死数值。

## 机械收口：`applies_to_categories` 适用大类门禁

在复核报告之后，给 `tests.yaml` 全部 90 条试验补 `applies_to_categories`（取自 `catalog.yaml` 15 个大类），并在 `registry_tests.py --check` 与 `unknown_diagnose.py --check` 增加规则：树上 `blocked_on` 挂的每条试验，其 `applies_to_categories` 必须包含该树大类，否则报错。

- 首次全库扫描命中：14 棵树 / 23 个终点；已按规则机械改挂适用试验，复扫 0 违规。
- 主要错配：`sample-path-check`（采样管路/流通池）被误挂到非分析仪树（连续砂滤、离心机、MBR、微孔曝气器、板框压滤、转鼓浓缩机、多级泵、转子泵、潜污切割泵等）；`manual-barring`（盘车）被误挂到拍门、闸门和硝酸盐分析仪擦拭器。
- 替换规则保持原意：管路/泄漏→`leak-trace`/`pump-inlet-check`/`pump-outlet-check`；拆检/卡阻→`disassembly-inspect`/`valve-internal-check`；风量/分配→`blower-pressure-check`+`performance-test`；擦拭器→`analyzer-clean-check`；工艺参数→`parameter-setting-check`；不在树覆盖范围的现象→`visual-basic` 分流提示。

## 校验

- `python scripts/unknown_diagnose.py --check`：77/77 通过
- `python scripts/unknown_diagnose.py --check-paths`：5445 路径 / 1803 终点通过
- `python scripts/registry_tests.py --check`：90 条试验字段齐全、used_by 与树引用一致
- `python scripts/validate.py`：1287/1287 条目 + 目录/来源分层/连锁层通过
- `python scripts/stats.py --check`：`docs/STATUS.md` 一致
- `python scripts/eval.py`：9761/9761 通过

## 遗留与边界

1. 本轮只判断“现场试验选择是否可执行、分支是否对应”，未补任何手册缺失阈值/备件号；需按手册数值的步骤仍保留“按随机手册/厂家资料”。
2. 氯气相关操作必须服从现场 EHS 与供应商规程；`chlorine-system-check` 是流程性安全判别，不替代受训资质、检测仪或应急演练。
3. 其余 62 棵树已通过新增的 `applies_to_categories` 适用大类规则做全库机械扫描（命中 14 棵树 / 23 个终点并已改挂，复扫 0 违规）；该规则只拦“大类级错配”，不替代未来按现场记录做端点级语义复核。
4. 现场数据反哺仍待寒假厂内记录回来后校准 `tests.yaml`（特别是仪表可得性分级与结果分支措辞）。
