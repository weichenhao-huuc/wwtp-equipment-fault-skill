# 全库证据可套用性审计整改记录（2026-12-29）

> 对应审计输入：全库证据可套用性审计报告（审计基线 `b39b232`）及其 `findings.md`、`horizontal.md`、`summary.json`、`verdicts/v01–v15.json`（审计工作区 `.audit/`，未入仓）。本记录只记录整改落盘结果与复核口径；审计报告本身见随附原件。
>
> 本轮整改对象是 L2 案例旁证挂载与相关文档/校验，不改 manual 直接证据、不改原因文本、不重写 quote、不新增案例事实。

## 1. 整改前后统计

以 `docs/STATUS.md`（`python scripts/stats.py --write`）为单一真源：

| 指标 | P0 后（含任务 110/111） | 最终（P0+P1+P2+合并后） |
|---|---:|---:|
| 案例文件 | 396 | 389 |
| 已引用案例 | 341 | 335 |
| 未挂载案例 | 55 | 54 |
| 案例挂载/引用次数 | 1365 | 1039 |
| 有案例故障条目 | 393 | 351 |
| 整条零案例故障条目 | 118 | 160 |
| 有案例原因 | 987 | 815 |
| 零案例原因 | 1134 | 1306 |

最终全库：**9 大类 / 22 类型 / 71 个 active 系列 + 1 个 planned 系列；511 条故障条目、2121 条原因、389 篇案例、71 份手册摘录、22 张未知型号通用诊断树；`eval.py` 4165 项**。

## 2. P0：撤下 64 条不可套用挂载

按 `findings.md` 逐条精确匹配撤下 64 条 `不可套用` L2 案例挂载，涉及 50 个 `references/faults/*.yaml`。不修改手册来源、原因文本与 quote，不删除案例文件。主要模式：

- ZTURBO B 排故点清单硬挂 12 条（罗茨风机/离心机/污水泵案例只共享部件名）；
- Caledonia 接线盒 RCD 挂 no-start 8 条；
- Aqua-Jet 加热器跳闸条目硬挂轴承异响/缠绕案例 5 条；
- 启动失败硬挂快速循环 4 条；
- Martin 撒料按原因代码跨现象挂倒转/堵槽/传感器案例 4 条；
- 定子烧坏、绝缘损坏、阀芯脏污错配 8 条；
- HD741H 密封面限位螺栓错配 2 条；
- 其余单点结构/现象错配 21 条。

## 3. P1：高频案例收敛

按审计报告「Top 10 每案例保留 2–5 条最贴切挂载」及 `findings` 对 `wwdmag-flygt-ottawa-2020`、`taiyuan-fendong-check-valve-reverse-2025` 的收敛要求，共移除 **326 条** audit 基线内挂载，涉及 128 个故障条目文件。收敛后保留挂载：

| 案例 ID | 移除 | 保留 | 保留挂载（条目#原因） |
|---|---:|---:|---|
| `luoyang-drainage-qw-pump-faults` | 58 | 5（另保留任务 109 新增 2 条，共 7） | `pump-cnp-wq-low-flow#c1,c8`、`pump-cnp-wq-overcurrent#c5`、`pump-flygt-3102-low-flow#c2,c6`；任务 109 另加 `belt-filter-teio-zdy-drive-motor-mixer-drum-not-work#c1`、`belt-filter-teio-zdy-not-work#c1` |
| `huang-gang-2025` | 54 | 5 | `pump-cnp-wq-low-flow#c2`、`pump-cnp-wq-overcurrent#c3`、`pump-ebara-dlwc-low-flow#c11`、`pump-grundfos-se-sl-trip#c3`、`pump-liancheng-wq2-overcurrent#c1` |
| `xian-ning-2020` | 45 | 5 | `pump-abs-xfp-pe1-pe3-no-run#c4`、`pump-cnp-wq-no-start#c2`、`pump-ebara-dlwc-low-flow#c11`、`pump-flygt-3202-no-start#c4`、`pump-ksb-amarex-no-liquid#c2` |
| `shijiazhuang-fiber-2021` | 30 | 5 | `pump-cnp-wq-low-flow#c2`、`pump-ebara-dlwc-low-flow#c11`、`pump-grundfos-se-sl-low-flow#c3`、`pump-liancheng-wq2-overcurrent#c1`、`pump-wilo-rexa-pro-s04-trip#c6` |
| `yiyang-zilongjun-2025` | 27 | 5 | `pump-cnp-wq-low-flow#c2`、`pump-ebara-dlwc-low-flow#c11`、`pump-flygt-3231-trip#c4`、`pump-grundfos-se-sl-trip#c3`、`pump-ksb-amarex-krt-low-flow#c3` |
| `zhang-hui-2024` | 25 | 5 | `pump-cnp-wq-no-start#c4`、`pump-ebara-dlwc-no-start#c13`、`pump-liancheng-wq2-stator-burn#c1,c2`、`pump-wilo-rexa-pro-s04-trip#c3` |
| `yibin-check-valve-2015` | 22 | 4 | `pump-abs-xfp-pe1-pe3-no-run#c5`、`pump-flygt-3069-rapid-cycle#c1`、`pump-flygt-3202-wont-stop#c1`、`pump-grundfos-se-sl-low-flow#c5` |
| `guo-lin-song-2022` | 17 | 5 | `pump-abs-xfp-pe1-pe3-no-run#c4`、`pump-cnp-wq-no-start#c2`、`pump-flygt-3069-no-start#c4`、`pump-liancheng-wq2-no-start#c2`、`pump-wilo-rexa-mini3-s-no-start#c3` |
| `nanjing-flygt-2021` | 16 | 5 | `pump-flygt-3069-trip#c5`、`pump-ebara-dlwc-no-start#c13`、`pump-grundfos-sl-no-start#c7`、`pump-liancheng-wq2-stator-burn#c4`、`pump-wilo-rexa-pro-s03-seal-chamber#c4` |
| `jinbang-chemical-fbxy-filter-press-2023` | 14 | 5 | `plate-filter-jingjin-kzg-oil-pressure-low#c1,c3`、`plate-filter-jingjin-kzg-plate-leak#c2`、`plate-filter-jingjin-kzg-pressure-hold-loss#c1,c3` |
| `wwdmag-flygt-ottawa-2020` | 12 | 1 | `pump-flygt-3400-no-start#c1` |
| `taiyuan-fendong-check-valve-reverse-2025` | 6 | 1 | `pump-ebara-dlwc-vibration-noise#c1` |

说明：`luoyang-drainage-qw-pump-faults` 收敛后仍为 7 条，是因为任务 109 新增的两条 `belt-filter-teio-zdy-*` 挂载不在审计基线 summary 中，未按 P1 的 audit 基线集合撤离；保留待后续现场判断。合并后的 `anqing-sludge-pump-2022`（22 条）、`jin-gong-jgr125-2021`（16 条）、`fsr-panzhihua-qt3l64wc-2012`（11 条）审计未要求再收敛，未额外削减。

## 4. P2：边界 note 与跨品牌分级同步

- 为 338 个 `references/faults/*.yaml` 中案例来源的 `note` 补写审计结论：1039 条挂载中 **984 条**命中审计行（923 条有条件套用、61 条可直接套用），其中 **983 条**追加 `【审计边界：{verdict}】{boundary}`（另 1 条原 note 已含边界），**746 条**追加 `【跨品牌分级：{grade}】`；293 条无表内分级（含 55 条审计基线后新增挂载）。
- 按审计报告要求，`pump-prominent-sigma2-s2ba-backplate-leak#c2 <- anqing-no3-waterworks-pump-pac-2025` 的 note 在 boundary 前补充原话「4号泵未见隔膜破损、未描述背板漏液，仅隔膜破损→流量异常的跨泵弱旁证；」。
- 补写 `mixer-chemineer-gta-gtl-gtnt-noisy-operation#c4 <- nov-blue-plains-chemineer-23gtp15-structure-vibration-2022` 缺失的 note：「同品牌同系列 Chemineer 搅拌机型号级实证；不套 61in/固有频率数值。」。
- 所有被改写的 note 使用单行双引号 YAML 字符串；原多行 plain scalar note 折叠为单行，未改条目其余结构。
- `docs/authoring-workflow.md` 提交前自检表增补「案例是否真的记录本条目现象与原因、跨品牌/跨结构写清借什么不借什么并按 A/B/C 分级」；已知坑位清单增补「凭零件名/原因代码硬挂」「高频案例复制充数」「同源事件重复建文件」三条。

## 5. 同源重复案例合并

以下 6 组 7 个重复案例文件合并入 canonical，旧文件删除；canonical 文件末尾追加 `## 同源合并记录（2026-12-29）` 并保留被合并原文，fault YAML 中旧 `case_id` 全部改为 canonical（共 repoint 25 条挂载）：

| Canonical 案例 | 合并移除的重复文件（原挂载数） | Repoint 挂载数 |
|---|---|---:|
| `anqing-sludge-pump-2022` | `anqing-shouchuang-sludge-pump-air-entrainment-2022`（8）、`flygt-3127-anqing-low-level-air-2022`（1） | 9 |
| `jin-gong-jgr125-2021` | `hua-dong-wwtp-2019`（7） | 7 |
| `fsr-panzhihua-qt3l64wc-2012` | `yu-ming-2012`（5） | 5 |
| `bkw-shandong-wwtp-noise-2000` | `zhou-zhaoju-pipe-noise-2000`（2） | 2 |
| `zhikai-urumqi-ptadiff-temperature-2021` | `urumqi-petrochemical-decanter-bearing-2021`（2） | 2 |
| `luohe-shanan-aeration-motor-overheat-2025` | `luohe-shabei-coarse-screen-jam-2025`（0，仅并原文） | 0 |

合并前已检查同一 cause 内重名来源 collision=0；合并后挂载总数不变。

共享来源 URL 但**人工核对后确认不合并**的 3 组：

- `jiulishan-coal-prep-plate-break-2006` / `tianhong-coking-plate-leak-2008`：同一《选煤设备事故案例分析》合集内的两起独立事故，共享来源链接；
- `rde-3531-835-overhaul-2024` / `rde-veshnyaki-vladychino-nz3531-project`：同一 RDE 站点两篇不同页面（大修新闻 vs 项目部署页无故障），非同一文档；
- `shangjingtao-scraper-bolt-derail-2013` / `zhengzhou-xinqu-wwtp-tob52-commissioning-2024`：不同作者/期刊的两篇独立论文，后者引用前者导致共用 cqvip 链接。

`docs/audits/cross-brand-audit.md` 顶部已更新整改说明并附旧→新 case_id 映射；该表历史行保留原样，不作逐行重写。

## 6. 防回归规则（`scripts/validate.py`）

新增 `case` 来源校验：

1. **所有 case 来源必须有 `note`**，且 note 需含限制/借用边界用词（不套、不支撑、仅作、边界、低置信、弱旁证等）；缺 note 或无边界词直接判错。
2. 对三类历史高发错配角度的条目按**案例原文语义词**加闸门，不再仅凭零件名/原因代码放行：
   - `centrifugal-blower-zturbo-b-*` 的 10 条排故点清单条目：案例原文须含「离心 / 气悬浮 / 磁悬浮 / 高速电机 / 永磁电机 / ZTURBO」之一；
   - `surface-aerator-aqua-jet-heater-trips` 按 cause 分别要求案例原文含对应语义词（c1 接线/短路/绝缘/松动；c2 热继电器/热保护/整定/加热器/启动器；c3 螺旋桨/叶轮/杂物/缠绕/卡阻/堵塞；c4 控制柜/过热/温升/散热/通风；c5 轴承）；
   - `belt-conveyor-martin-lumps-spillage`：案例原文须提到「撒料 / 落料 / 漏料 / 溢料」之一。
3. `docs/authoring-workflow.md` 自检表和坑位表已同步以上口径。

## 7. 文档与统计同步

- `docs/STATUS.md`：由 `python scripts/stats.py --write` 按最终工作区重新生成；
- `CHANGELOG.md`：追加 P0、P1、P2、同源合并、校验/文档同步条目；
- `docs/audits/cross-brand-audit.md`：顶部说明更新为最终统计与合并映射；
- `docs/authoring-workflow.md`：自检表 + 坑位表更新；
- 新增本整改记录 `docs/audits/evidence-usability-audit-2026-12-29.md`。

## 8. 最终验证

在最终工作区执行以下校验：

- `python scripts/validate.py`：故障条目 511/511 通过，目录校验通过（含新增 case note 与三类语义词闸门）；
- `python scripts/eval.py`：4165/4165 通过；
- `python scripts/unknown_diagnose.py --check`：22/22 通过；
- `python scripts/unknown_diagnose.py --check-paths`：2291/2291 路径通过（425 终点）；
- `python scripts/stats.py --check`：通过（`docs/STATUS.md` 与仓库一致）；
- `git diff --check`：无空白错误。

## 9. 已知边界与未改项

- 审计报告中的局限保持不变：1163 条直接证据依据第三方托管/网页副本、972 条外文原文，未逐份取得原厂 PDF 与逐句译文复核；332 篇案例的外部题录真伪按审计口径未作核验。若后续补齐原厂页图或案例补充记录，相应判定可按审计报告第六节条件改判。
- 本轮未改任何 `references/manuals/*.md`、`references/cases/*.md` 的事实内容（仅 6 篇 canonical 末尾追加同源合并记录）、未改 `references/catalog.yaml`、`tests/`、`SKILL.md`、`README.md` 的结构与定位文案。
- `luoyang-drainage-qw-pump-faults` 保留 7 条而非 5 条的原因见第 3 节；`anqing-sludge-pump-2022` 等合并 canonical 的挂载数未额外设上限。
- 审计基线后新增的任务 109/110/111 案例与挂载已随本轮整理一并进入工作区；本轮清理的是审计基线 `b39b232` 判定的挂载，不改变任务 110/111 新案例的引用事实。