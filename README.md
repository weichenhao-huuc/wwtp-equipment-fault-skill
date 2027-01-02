# 污水厂设备故障排故 Skill

一个给 AI Agent 用的**设备故障排故知识包**：把设备厂家说明书里的「故障现象—原因—排除方法」表，改写成**能一步步追问的决策树**，每条原因都带原文出处；安全红线用《城镇污水处理厂运行、维护及安全技术规程》（CJJ 60-2011）条文做兜底，公开维修案例作为旁证单独存放、单独分级。

- 对象是**设备本体故障**（泵、格栅、鼓风机、脱水机、输送机、搅拌器、闸门/启闭机、冷却塔、表面曝气机、吸泥机等），不是工艺异常诊断（出水超标、污泥膨胀那类明确不接）。
- **多设备并发/连锁**：先过 `scripts/cascade.py` 给候选链与排查顺序（每条模式都有 CJJ 60-2011 或仓库案例原文出处），再逐台走单设备追问树；不把相关当因果、不现场编链。
- **零大模型调用、零密钥**：仓库里只有知识条目 + 纯 Python 脚本，模型由宿主 Agent 自带。

## 快速开始（30 秒）

```bash
pip install pyyaml
python scripts/resolve.py "进水泵房的泵坑边 4 号 ABS 进水潜污泵又跳了"   # 先定位：ABS 泵→Sulzer J / ABS XFP 二选一，不误判成分析仪
python scripts/lookup.py "Sulzer J7 的泵一启动就跳，热保护动作"           # 按系列查条目
python scripts/triage.py pump-sulzer-j-trip --answers "q1=b"              # 沿追问树走一步
python scripts/cascade.py --match "1号进水泵停了以后，2号泵启停特别频繁"   # 多设备/连锁：给候选链和排查顺序
```

**输入 → 输出长什么样**

> 输入：“Sulzer J7 的泵一启动就跳，热保护动作”
> 输出：命中 `pump-sulzer-j-trip` → 按 triage 第一问“断电挂牌后，手动盘叶轮能不能盘动？有没有卡阻、缠绕？”逐问收敛 → `conclude` 给原因、怎么确认、处置、厂家原文 quote 与 CJJ 60-2011 安全条文；零案例时如实说无案例，不编造。

> 当前仓库统计（大类/类型/系列、故障条目、原因、案例、测试项、校验计数）统一由脚本生成在 [`docs/STATUS.md`](docs/STATUS.md)，CI 会校验该文件与仓库现状一致；本 README 不再手写容易漂移的汇总数字。

## 和最近的邻居差在哪

| | [wastewater-ops-agent](https://github.com/xianyouxupeng/wastewater-ops-agent) | 本项目 |
|---|---|---|
| 覆盖面 | 10 条故障树，其中 8 条是**工艺异常**（氨氮/COD/TN/TP 超标、污泥膨胀、生物泡沫、二沉池漂泥、污泥老化），设备类只有曝气系统 1 条 | 只做**设备本体故障**，并下钻到**型号/系列**（`applies_to` 精确到系列或机型，系列间不互套） |
| 形态 | 静态故障树 + Streamlit 应用，必须接 Ollama 或在线 API | **追问树**：一次只问一个问题，走 `then / conclude / see / other` 四种落点；Skill 包离线可跑，宿主自带模型即可 |
| 溯源 | 大量引用「厂内SOP-A03/B01/E01」这类不可核编号 | 每条原因 `quote` 逐字出自厂家说明书摘录，`validate.py` 去空白后子串比对，对不上 CI 就红；公开维修案例的 `quote` 同样逐字校验 |
| 质量保证 | `validate.py` 66 条全过 | `validate.py` 全库条目与目录校验 + `unknown_diagnose.py --check` 通用树结构校验 + `--check-paths` 全路径实跑 + `eval.py` 全量种子测试集 + `stats.py --check` 统计防漂移 |
| 许可 | 未声明 | MITNC-1.0（MIT + NO CLAUDE），限制 Anthropic/Claude 系宿主使用，见文末 |

## 仓库结构

```
.
├── SKILL.md                     # 给宿主 Agent 的入口：流程、未知型号模式、输出模板、硬规则
├── README.md                    # 本文件：定位、结构、用法、边界、许可
├── CHANGELOG.md                 # 版本变更摘要（逐任务主审记录归档在 docs/archive/CHANGELOG-history.md）
├── LICENSE                      # MITNC-1.0（MIT + NO CLAUDE）
├── docs/
│   ├── STATUS.md                # 自动生成的当前统计（单一真源）
│   ├── one-pager.md             # 产品一页纸：定位、成果、差异、边界与所需支持
│   ├── demo-3min.md             # 3 分钟演示脚本（真实命令与输出讲法）
│   ├── roadmap.md               # 后续路线图
│   ├── framework.md             # 框架与目录设计说明
│   ├── cascade.md               # 多设备并发/连锁故障层说明、来源表与未启用种子说明
│   ├── authoring-workflow.md    # 写条目的工作流 SOP、triage 规则、案例规范
│   ├── prior-art.md             # 动手前的查重记录
│   ├── unknown-mode-demo.md     # 未知型号模式演示与验收记录
│   ├── audits/                  # 大型审计/对照文档
│   │   ├── cross-brand-audit.md
│   │   └── multisource-comparison.md
│   ├── archive/                 # 历史归档（v1 旧条目、CHANGELOG 逐任务记录）
│   └── archive/v1/              # 早期 CJJ 60 条文版 3 条，只作对照，不参与校验
├── references/
│   ├── catalog.yaml             # 设备目录：大类→子类→品牌系列→条目索引（含位置/特征/别称）
│   ├── cascade.yaml             # 多设备连锁模式（触发→后果机理 + 逐条原文出处）
│   ├── coverage.md              # 逐系列规格、手册版本、覆盖边界、数据来源索引（按需查阅）
│   ├── schema.md                # 条目字段定义与校验规则
│   ├── manuals/                 # 厂家资料逐字摘录（每个 active 系列一份）
│   ├── faults/                  # 追问树条目 YAML（现象→原因→confirm/fix/sources/safety）
│   ├── cases/                   # 公开维修案例摘录（L2 旁证，独立文件）
│   ├── case-boundaries/         # C3 边界记录（未挂载；不作为案例引用，不计覆盖）
│   ├── unknown-model.md         # 未知型号模式：第一轮现场通用初筛说明
│   ├── unknown-trees/           # 通用物理因果决策树 YAML（按 catalog 子类逐类一张）
│   └── standards/               # CJJ 60-2011 安全门条文摘录
├── scripts/
│   ├── resolve.py               # 未知设备定位（大类/子类/系列/拆句多候选）
│   ├── lookup.py                # 按品牌/系列过滤的条目检索
│   ├── triage.py                # 沿 triage 树走路径
│   ├── cascade.py               # 多设备/连锁故障候选匹配与排序
│   ├── unknown_model.py         # 未知型号静态通用初筛
│   ├── unknown_diagnose.py      # 未知型号通用诊断树交互/脚本/自检
│   ├── validate.py              # 条目结构、追问树、引文溯源、目录一致性、连锁层校验
│   ├── eval.py                  # 全量种子测试集
│   ├── catalog.py               # 目录列表/辅助
│   └── stats.py                 # 生成/校验 docs/STATUS.md
├── tests/
│   ├── cases.jsonl              # 检索分类用例
│   ├── identify.jsonl           # 设备定位用例
│   ├── triage_paths.jsonl       # 追问路径用例
│   ├── unknown_cases.jsonl      # 未知型号类型推断用例
│   ├── unknown_paths.jsonl      # 未知型号通用树路径用例
│   └── cascade_cases.jsonl      # 多设备/连锁候选链用例
└── .github/workflows/ci.yml
```

## 用法

```bash
pip install pyyaml

# 1. 校验全部条目与目录（结构、追问树、引文逐字比对、catalog 一致性）
python scripts/validate.py
# 施工中只查刚改的系列/大类（快，不打印全库）：
python scripts/validate.py --series flygt-3356
python scripts/validate.py --category pump

# 2. 不知道设备是什么：先定位
python scripts/resolve.py "进水渠上的齿耙卡住了"
python scripts/catalog.py list

# 2.1 不知道型号：先做第一轮通用现场初筛（不给型号级结论）
python scripts/unknown_model.py "潜水泵在水下，出水很小，有平稳嗡嗡声，阀门全开，没漏水"

# 2.2 不知道型号但要做决定性排故：沿通用诊断树逐问，收敛到四类终点之一
python scripts/unknown_diagnose.py --list                  # 查看全部类型与目录状态
python scripts/unknown_diagnose.py --check                 # 校验目录全覆盖、可达性、无环、无品牌名
python scripts/unknown_diagnose.py --check-paths           # 全部根→终点路径逐条实跑（数量见 docs/STATUS.md）
python scripts/unknown_diagnose.py "潜水泵在水下，出水很小，有平稳嗡嗡声，阀门全开，没漏水" --interactive
# 或脚本化回答（选项 key 见 YAML）：
python scripts/unknown_diagnose.py --type submersible-sewage-pump --answers "low_flow,running,open_low_pressure,enough,blocked"

# 3. 检索一条现场描述（自动按提到的品牌/型号过滤）
python scripts/lookup.py "Sulzer J7 的泵嗡嗡响但是不转"

# 4. 按追问树走（q1 回答 b，q4 回答 a）
python scripts/triage.py pump-sulzer-j-no-start --answers "q1=b,q4=a"

# 5. 跑全量种子评测（检索分类 / 设备定位 / 追问路径 / 未知型号推断 / 未知型号路径；总数见 docs/STATUS.md）
python scripts/eval.py
# 施工中只跑刚改的系列/大类相关用例：
python scripts/eval.py --series flygt-3356
python scripts/eval.py --category pump

# 6. 维护统计单一真源（改动条目/案例后）
python scripts/stats.py --write      # 重写 docs/STATUS.md
python scripts/stats.py --check      # CI 同款校验
```

未知型号模式的完整演示脚本与验收记录见 `docs/unknown-mode-demo.md`。

把 `SKILL.md` 交给能读本地文件的 Agent 宿主即可使用；`SKILL.md` 只保留流程、硬规则、输出模板和指针，逐系列规格在需要核对时再读 `references/coverage.md`。脚本只是保证「不编」和「可复测」的护栏。

## 快速演示（5–10 分钟）

按下面 5 步演示「未知型号初筛/通用诊断 → 未知设备定位 → 型号检索 → 有案例旁证的追问 → 零案例边界」：

```bash
# 0. 不知道型号：先做通用现场初筛，并沿通用诊断树收敛到结论（不引用任何型号级结论）
python scripts/unknown_model.py "潜水泵在水下，出水很小，有平稳嗡嗡声，阀门全开，没漏水"
python scripts/unknown_diagnose.py --type submersible-sewage-pump --answers "low_flow,running,open_low_pressure,enough,blocked"

# 1. 未知设备先定位（格栅机，不猜型号）
python scripts/resolve.py "进水渠上的齿耙卡住了"

# 2. 按型号查条目（命中 KSB Amarex KRT 流量过低）
python scripts/lookup.py "KSB Amarex KRT 流量不足"

# 3. 沿追问树走到 c4「内部零件磨损」，输出里会带 KSB 本钢会议论文案例旁证
python scripts/triage.py pump-ksb-amarex-krt-low-flow --answers "q1=c,q2=c,q3=b,q4=b,q5=b,q6=b,q7=a"

# 4. 零案例边界：只输出手册出处和方法，不编造案例
python scripts/triage.py pump-grundfos-se-sl-no-start --answers "q1=a"
```

讲解要点：第 0 步展示「不知道型号也能先给安全通用初筛，再沿通用树用现场证据收敛到『已确认/高度怀疑/待拆检/安全停机』，不把问型号当门槛」；第 3 步展示「手册原因 + 同品牌同系列公开案例旁证」；第 4 步展示「没有公开案例时，只给手册出处和检查方法，不编案例」。

## 已知边界与案例口径

- **未知型号模式**：用户没有品牌/系列/型号时，先按 `references/unknown-model.md` 和 `scripts/unknown_model.py` 给出 2–3 项现场可观察检查 + 安全提示，并索取铭牌/照片；再沿 `unknown_diagnose.py` 通用树逐问。确认型号前不引用任何具体系列的 cause、quote、阈值或案例当结论。
- **零案例与待补**：哪些系列/原因仍无公开案例、哪些只有弱旁证，以 [`docs/STATUS.md`](docs/STATUS.md) 和 `references/coverage.md` 的逐系列记录为准；零结果如实保留，不硬挂、不编造。
- **案例只作旁证**：每条故障原因的主依据是厂家资料原文；公开维修案例只作 L2 旁证，不新增原因、不套数值。
- **跨品牌借用分级**：同功能、同结构、同机理的跨品牌案例可作低—中置信旁证；同大类结构有差异仅参考；跨设备/跨结构/跨泵型只作通用机理低置信线索。逐条分级与使用边界见 [`docs/audits/cross-brand-audit.md`](docs/audits/cross-brand-audit.md)，不得把跨品牌旁证折算为同型号覆盖。
- **多品牌手册对照**：型号表、阈值口径与版本差异见 [`docs/audits/multisource-comparison.md`](docs/audits/multisource-comparison.md)。
- **来源性质**：部分手册来自第三方文档站/平台托管的厂商原件，已在对应的 `references/manuals/*.md` 与 `coverage.md` 中逐条如实标注；`validate.py` 的引文校验只能证明 quote 与本地摘录一致，不替代对原件与语义的人工复核。

## 怎么新增一条

1. 在 `references/catalog.yaml` 里确认/新建子类与系列（planned 只建目录，active 才挂条目）；
2. 把用到的厂家说明书段落逐字抄进 `references/manuals/<doc>.md`（写清文档名、原文链接、摘录日期与来源性质）；
3. 新建 `references/faults/<id>.yaml`，按 `schema.md` 填 `applies_to`、`triage`、`causes`、`safety`，并把 id 登记到 catalog 对应系列的 `entries`；
4. `tests/identify.jsonl` 加定位用例，`tests/cases.jsonl` 加检索用例，`tests/triage_paths.jsonl` 加路径用例；
5. 施工中先跑增量自检：`python scripts/validate.py --series <line-id>`、`python scripts/eval.py --series <line-id>`；大范围改动再跑全量校验与 `python scripts/stats.py --write`；
6. 详细规则见 `docs/authoring-workflow.md`，逐系列覆盖边界同步更新到 `references/coverage.md`。

## 变更记录与路线图

- 版本变更摘要：[`CHANGELOG.md`](CHANGELOG.md)；逐任务主审整合记录与历史状态快照归档在 [`docs/archive/CHANGELOG-history.md`](docs/archive/CHANGELOG-history.md)
- 后续优先级与待做事项：[`docs/roadmap.md`](docs/roadmap.md)
- 产品一页纸：[`docs/one-pager.md`](docs/one-pager.md)
- 3 分钟演示脚本：[`docs/demo-3min.md`](docs/demo-3min.md)
- 当前仓库统计：[`docs/STATUS.md`](docs/STATUS.md)

## 免责声明

本项目为学习用途，非官方文件。摘录已尽量逐字核对，但不保证与原厂说明书、正式出版标准完全一致；现场作业请以现行有效的设备说明书、正式标准和本单位规程为准，电气作业必须由合格电工进行。任何操作须经值班长或工艺工程师确认。

## 许可

本仓库代码、知识条目与文档按 **MIT + NO CLAUDE License（MITNC-1.0）** 发布：除 Anthropic, PBC 及其关联方外，任何人可自由使用、修改、分发、商用；对 Anthropic 及其关联方（含 Claude 模型、Claude Code、Anthropic API 及其他 Anthropic 产品或服务）不授予任何许可，且下游分发须附带同等限制、不得规避。**使用前请确认宿主平台不属于上述受限范围，也不要把本仓库内容加载到 Claude/Anthropic 系产品或服务中。**

引用的厂家说明书与 CJJ 60-2011 条文，著作权属原权利人，本仓库仅作摘录引用与引用溯源。
