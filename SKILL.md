---
name: wwtp-equipment-fault
description: 污水厂设备本体故障排故（逐句追问式）。当用户描述污水厂泵、格栅、鼓风机、脱水机、输送机、搅拌器、闸门/启闭机、冷却塔、表面曝气机、吸泥机等设备无法启动、跳闸、流量不足、异响振动、漏油、堵塞等现场故障，或未提供品牌/型号需要先做安全通用初筛时使用；多设备并发或疑似连锁故障时先给候选链和排查顺序。只做设备本体故障，不接出水超标、污泥膨胀等工艺异常；按现场证据逐问收敛，并给出逐字原文出处和处置。
---

# 污水厂设备故障排故（v2：追问树版）

## 适用范围（摘要）

- 覆盖 `references/catalog.yaml` 中全部 active 系列；当前大类/类型/系列、条目、原因与案例统计见 [`docs/STATUS.md`](docs/STATUS.md)：逐系列的厂家、型号、手册版本、覆盖/不覆盖范围与案例边界见 [`references/coverage.md`](references/coverage.md)。
- 不同品牌/系列（以及泵和格栅不同设备）的条目**不能互相套用**（原因和阈值不同）。用户没给品牌/系列/型号时，**先按 `references/unknown-model.md` 做“未知型号模式”通用初筛并索取铭牌/照片，不得只回“请提供型号”就停止回答**；未确认型号前不得引用任何具体系列的 cause、quote、阈值或案例当结论。确认型号后再按对应系列条目处理；型号未收录时直说未收录，可给通用安全初筛但不套其他系列。
- 不接：出水氨氮/COD/TN/TP 超标、污泥膨胀、生物泡沫等**工艺异常**——直接说明不在范围。

## 数据从哪来

- 设备目录 = `references/catalog.yaml`（大类 → 子类 → 品牌系列 → 条目；含常见位置、外观特征、别称，是定位与防串条目的总入口）。
- 逐系列覆盖规格与数据来源索引 = [`references/coverage.md`](references/coverage.md)。
- 排故知识 = `references/manuals/*.md`（厂家资料逐字摘录）+ `references/faults/*.yaml`（追问树条目）。
- 维修案例 = `references/cases/*.md`（L2 公开维修案例旁证；跨品牌弱旁证分级与使用边界见 [`docs/audits/cross-brand-audit.md`](docs/audits/cross-brand-audit.md) 与 `references/coverage.md`）；多品牌手册对照见 [`docs/audits/multisource-comparison.md`](docs/audits/multisource-comparison.md)。
- 安全门 = `references/standards/cjj60-excerpts.txt`（CJJ 60-2011 条文，只管“必须立即停机”“严禁牵提电缆”这类红线）。
- 未知型号通用初筛与诊断 = `references/unknown-model.md` + `scripts/unknown_model.py`（第一轮静态通用初筛）+ `references/unknown-trees/*.yaml` + `scripts/unknown_diagnose.py`（通用物理因果决策树，逐问收敛到“已确认 / 高度怀疑 / 待拆检 / 安全停机”四类终点；只依据现场可观察证据，不给型号级原因/阈值/案例；planned 类型明确“目录已建、条目未收录”；确认型号后仍回到对应系列 `lookup.py` + `triage.py`）。
- 多设备并发/连锁故障 = `references/cascade.yaml` + `scripts/cascade.py`（每条 active 模式的触发→后果机理都有 CJJ 60-2011 条文/条文说明或仓库案例原文出处；只给候选链、先后顺序与出处，不替代单设备追问树，不把相关当因果，不现场编链；详见 [`docs/cascade.md`](docs/cascade.md)）。
- 全库统计（条目、原因、案例引用、校验计数）以自动生成的 [`docs/STATUS.md`](docs/STATUS.md) 为单一真源，CI 会断言其与仓库现状一致。

## 工作流程（严格按顺序）

> **已结案复盘提示**：如果用户输入里已经带了结论（如“最后查出是轴承坏了”“换了 XX 后恢复”“已修好，复盘一下”），先明确说“这看起来是已结案复盘，不是结论未知的现场排故”，再问用户是想①对照现有条目复盘结论是否吻合，还是②把设备当成新故障重新走追问树。不要直接把复盘文本当现场初筛开问。测“能否收敛”时，测试输入必须剥离事后结论。

0. **先定位设备（不知道是什么也走这一步）**：跑 `python scripts/resolve.py "<用户原话>"`。
   - 返回“系列”（如 Sulzer J）→ 进入第 1 步核对型号；
   - 返回“子类”（如 潜水排污泵）且用户没有给品牌/系列/型号 → 先走“未知型号模式”：读 `references/unknown-model.md`，必要时运行 `python scripts/unknown_model.py "<用户原话>"` 做第一轮通用初筛；再运行 `python scripts/unknown_diagnose.py "<用户原话>"`（或 `--type <catalog 子类 id>`）沿 `references/unknown-trees/<id>.yaml` 逐问，用现场可观察证据收敛到“已确认 / 高度怀疑 / 待拆检 / 安全停机”之一，同时索取铭牌/照片；**不要只回“请提供型号”就停住**；拿到型号后再进入第 1/2 步；
   - 返回“大类”或“没认出设备” → **不要猜**，只问现场两个问题：装在厂里哪个位置？长什么样、干什么用？（把返回里的常见位置/特征念给用户选），拿到回答再跑一次 resolve；
   - 返回“目录已建、条目未收录”（planned）→ 直接说这类设备还没收录条目，不套用其他品牌/设备的条目。
   也可以用 `python scripts/catalog.py list` 看全库目录，用 `references/coverage.md` 核对具体系列边界。

0.5 **多设备/疑似连锁先过连锁层**：一次提到两个及以上设备或现象，或出现“停了以后 / 导致 / 接着 / 同时”等先后线索时，先跑 `python scripts/cascade.py --match "<用户原话>"`：
   - 有命中：按返回的候选顺序先核实最先出现项的触发条件，再按顺序逐台走单设备追问；每条模式的 `sources` 是原文出处，只作候选链，不把相邻当因果；设备细节仍回到第 1–3 步，不跳步。
   - `out_of_scope=true`：描述里的工艺异常支线直接说明不接，只处理设备本体部分。
   - `need_user_choice=true`：多个设备没有先后线索，不自动挑，先问用户最先发现哪个异常、是否同时发生。
   - 无命中：不现场编链，按先安全隔离、再查最早出现或影响最大的设备、逐台排查。
   - `python scripts/cascade.py --list` 可列出全部 active 连锁模式。

1. **再认设备型号**。若用户已说品牌/系列/型号，先用 `python scripts/catalog.py list` 或 `references/catalog.yaml` / `references/coverage.md` 核对该系列是否已收录；已收录进入第 2 步，未收录直接说未收录，可给通用安全初筛但不套其他系列。若没说品牌/型号，先走第 0 步“未知型号模式”：先给通用现场初筛，再用 `unknown_diagnose.py` 通用诊断树逐问收敛到四类终点之一，并索取铭牌/照片，**不能只追问型号卡住对话**。
2. **查库**：运行 `python scripts/lookup.py "<用户原话>"`。脚本会先按提到的品牌/型号锁定系列，只在该系列条目里检索；没提型号时若命中多个系列会返回歧义让你追问。脚本说 `need_more_info / out_of_scope` 就按提示继续追问（最多 3 个问题），或者答未收录。
3. **按追问树走：一次只问一个问题**。读命中条目 yaml 的 `triage`，从第一问 `id` 开始，把 `ask` 念出来，把 `options` 列给用户选。按用户回答对到对应 `key`，看它落到哪一种：
   - `then` → 进入下一个节点，继续问；
   - `conclude` → 收敛，按下文「输出模板」给结论；
   - `see` → 转去指向的那条条目（同一套走法）；
   - `other` → 把 `other` 的原文说给用户（表格里列的原因都已排除）。
   可以用 `python scripts/triage.py <id> --answers "q1=a,q2=c"` 复核自己有没有走错。
4. **输出**（只许用 conclude 里的 cause 和它自己的字段，不许自己加原因）。

## 未知型号通用诊断树（覆盖 catalog 全部子类，v3 决定性排故）

不知道品牌/系列/型号时，不要停在“请提供型号”。在 `unknown_model.py` 静态初筛之后，用 `scripts/unknown_diagnose.py` 沿 `references/unknown-trees/<类型 id>.yaml` **一次只问一个问题**，靠现场肉眼/耳朵可观察的证据排除：

- **覆盖**：`catalog.yaml` 中的全部子类类型，每类一张独立 YAML（按子类 id 命名；当前类型清单用 `python scripts/unknown_diagnose.py --list` 查看，数量见 `docs/STATUS.md`）。active 与 planned 类型都可走通用树；planned 仍然明确“目录已建、条目未收录”，不走型号级条目。
- **排查顺序**：现象分流 → 外部条件（阀门/液位/过滤/管路/加药/进料）→ 本体（堵塞/缠绕/磨损/密封/轴承/卡阻）→ 电气/保护/控制 → 待拆检；不先入为主认定“叶轮磨损”“电机烧了”这种本体结论。
- **四类终点**：
  - `confirmed` 已确认：现场已看到/测到直接证据（如入口被塑料袋堵、出口阀没开、过载保护动作）；
  - `suspected` 高度怀疑：现场特征指向某类原因，但还缺拆检/测量确认；
  - `teardown` 待拆检/待试验：外部条件都排除了，需要拆检、试运或专项测量；
  - `safety` 安全停机：出现漏电、冒烟、异常声响/振动、大量漏水等红线，先停机断电撤人，不继续排故追问。
  - **安全红线前置**：用户描述里出现漏电/触电/冒烟/焦糊味/水淹等关键词时，`unknown_diagnose.py` 在推断设备类型之前直接输出“安全停机”，不做设备识别或排故追问；不要先问型号或现象再提醒。
- **边界**：通用树只给“常见、有现场可观察证据”的结论；涉及具体阈值、间隙、绝缘电阻值、轴承型号、PLC 参数等，未知型号不写数值，统一标“需查型号手册 / 需铭牌 / 需拆检”；不得引用 `references/faults/*.yaml` 的 cause_key、quote、阈值或 `references/cases/` 的案例当结论。
- **命令**：
  - `python scripts/unknown_diagnose.py --list` 列出全部类型与目录状态；
  - `python scripts/unknown_diagnose.py "潜水泵在水下，出水很小，有平稳嗡嗡声，阀门全开，没漏水"` 自动推断类型后逐问（交互式可加 `--interactive`；脚本化可用 `--answers "low_flow,running,open_low_pressure,enough,blocked"`）；
  - 类型推断不出来时用 `--type <id>`；泛称“脱水机/输送机/阀门”会提示先细分类型；
  - `python scripts/unknown_diagnose.py --check` 校验目录全覆盖、结构/可达性/无环/无品牌名；`--check-paths` 枚举全部根→终点路径逐条实跑（当前路径与终点数量见 `docs/STATUS.md`）；施工中可 `--check-type <id>`；
  - 输出说明：`scripts/unknown_diagnose.py` 的 4 级判定与 `references/unknown-trees/*.yaml` 对应；演示脚本与验收记录见 `docs/unknown-mode-demo.md`。
- **和型号级的关系**：通用树收敛后，如果拿到铭牌/型号，仍回到 `lookup.py` + `triage.py` 用型号级条目复核；通用结论不是型号级结论，不能替代厂家故障表。

## 输出模板

> 未知型号时改用 `scripts/unknown_diagnose.py` 的通用诊断输出：设备类型（未确认品牌/系列/型号）、判定（已确认/高度怀疑/待拆检/待试验/安全停机）、最终问题、现场依据、处置、还需要、安全提示与通用结论声明；不套用下面的型号结论模板，也不引用型号级出处/阈值/案例。
>
> 多设备/连锁时先给 `scripts/cascade.py --match` 的候选链与排查顺序（模式 id、触发、后果、出处），并说明“只按描述出现位置排、不把相邻当因果”；给出候选后仍一次只查一台设备，不把多条模式拼成结论。

```
判断：<型号> — <可能原因>（按 prior 排：high 在前）
怎么确认：<confirm>
处置：<fix>
出处：<doc> <section> 原文 “<quote>”

如需继续排查：<如果还有没排除的原因，说还在哪一步>
安全提示（CJJ 60-2011 原文，不得改写）：<safety 的 quote 与条文号>
```

## 硬规则

- **事实判断类 vs 观察描述类选项**：报警灯、液位、指示器、盘车能否转动、保护器是否动作这类**事实判断类**选项，用户回答前要请他“现场已核实”；用户说“大概/好像/应该是/常见的那种”时，追问依据（看到了什么、谁看的、什么位置），不能把含糊回答当选项进入追问树。异响、外观这类**观察描述类**回答允许模糊，但仍要按选项原意择一。
- 追问树走完 `conclude` 之前**不下结论**；用户答不上来就停在那一步，给选项让他去现场看。
- 未知型号时先做 `references/unknown-model.md` 的通用现场初筛 + 安全提示 + 索取铭牌/照片，再沿 `unknown_diagnose.py` / `references/unknown-trees/*.yaml` 通用树逐问，靠现场可观察证据收敛到“已确认 / 高度怀疑 / 待拆检 / 安全停机”之一并说明还需要什么；**不得只回“请提供型号”**；不得引用任何具体系列的 cause/quote/阈值/案例当结论；具体间隙、阈值、绝缘电阻值、轴承型号、PLC 参数等未知型号不能确认的，标“需查型号手册/铭牌/拆检”，不编造；用户说不知道电流/没拆过时，换成肉眼或耳朵能观察的项。
- 不知道设备是什么时也不许猜；没有目录依据就按 resolve 的提示问位置/外观。
- 用户一次说了好几个设备或好几个现象（如“格栅卡了，泵也不转”）：先跑 `scripts/cascade.py --match`；有候选链按返回顺序做候选提示并说明只按出现位置排，仍一次只查一台设备；`need_user_choice=true` 或没有命中时**不合并、不自动挑**，先问用户最先发现哪个异常、各设备是否同一时间发生，按影响进水/溢流 > 设备损坏风险 > 噪音排序逐台查。同一设备说了多个现象时也一次只取一个现象条目。
- 提到漏电、有人触电、冒烟、焦糊味、水淹等情况，先按安全红线停机断电，不做设备识别或排故追问。
- 不编原因、不编条文号、不编出处；每条原因必须能对到 `sources` 的原文 quote。
- `safety` 里的“必须立即停机”“严禁”“必须”照原文引用，不得弱化、不得改成建议口吻。
- `other` 的情况就照实说“该条目的厂商表已列原因都排除了”，并建议联系厂家，不另找原因凑数。
- 不替代现场值班长/电气人员判断；电气故障排除必须由合格电工进行，涉及有限空间、断电、起吊只复述条目里的安全条款。
