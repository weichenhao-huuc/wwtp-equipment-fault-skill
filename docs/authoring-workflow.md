# 知识条目编写工作流（SOP）

这份规范管的是 `references/` 下的手册摘录、案例摘录、故障条目以及 `tests/` 里的用例。
目标：每加一个型号/设备，都按同一套流程做，不再犯已经踩过的坑。

## 0. 知识分层（先记住，别搞反）

| 层 | 内容 | 在条目里的位置 |
|---|---|---|
| L1 厂家型号手册 | **主体**：现象→原因→处置、阈值、型号范围 | `causes[].sources` 的 `type: manual` + `triage` 的依据 |
| L2 期刊/案例库维修案例 | 补充现场实例、手册未列的原因 | `type: case` + `references/cases/` |
| L3 行业经验 | 可选，标明“经验” | `type: experience` |
| L4 CJJ 60 条文 | **只做安全门与阈值**（必须立即停机、严禁、温升/水位差限值） | `safety`，不进 `triage`，不当原因 |

> 教训：v1 拿 CJJ 60 条文当排故主体，被用户指出“本质是照条文照搬”。排故知识在手册故障表和现场案例里。

> 边界分流：查过但四要素不足、跨结构、采购/项目公告、仅故障描述无处置结果等不能挂载的材料，**不写进 `references/cases/`**，改写到 `references/case-boundaries/` 并在同目录 `provenance.yaml` 登记；边界记录不计案例数、不挂任何 cause、不计覆盖率。

## 1. 选型与抓手册

1. 一次只做一个型号系列（试点：Sulzer J / JS / J LS，7 个型号）。
2. 下载原厂中文说明书，**逐字**抄引用到的段落和表格到 `references/manuals/<doc>.md`：
   - 文件头写：文档名、原文链接、摘录日期、说明“仅摘录引用条文，非全文”；
   - 型号范围（3.1 节）、限值（C.W.L.、绝缘电阻、油量）、故障排除表（表 6）都要落进去；
   - 不改写、不总结——`validate.py` 会拿 `quote` 去这个文件里做去空白后的子串比对；
   - 在 `references/provenance.yaml` 的 `manuals.<doc>` 登记 `source_tier`（手册限 `official_pdf` / `official_web` / `third_party_copy`）、`verified_at`、`source_url`、`note`；链接原样照抄，不要截断括号/查询串；无链接写 `no_url_reason`。

## 2. 建条目（先登记目录，一个现象一个 yaml）

0. 先在 `references/catalog.yaml` 找到归属：大类 → 子类 → 系列（line）。新设备先建目录（aka / 常见位置 / traits / excludes 写全）；还没条目的标 `planned`，别挂空 entries。
1. 现象直接取手册故障表的“故障”列，一条现象一个 `references/faults/<id>.yaml`；
2. `id` 格式：`<设备缩写>-<品牌系列>-<现象>`，如 `pump-sulzer-j-low-flow`；文件名 = id；
3. `applies_to` 必须写全 `brand / series / models`，必须和 catalog 里对应 line 完全一致（validate 会查）；
4. `phenomenon` 列 6–12 个现场大白话关键词（越贴近工人说法越好）；
5. `title` 一句话，和 phenomenon 的口径一致；
6. 把条目 id 写进 catalog 该 line 的 `entries`，line 的 `status` 改 `active`。

## 3. 写 causes

- `cause`、`fix` 尽量用原文（原因/解决方法列），不改写专业词；
- `prior` 是编排判断（high/medium/low），顺序要有理由；
- `confirm` 写成现场能做的判据，尽量带数值（如“绝缘电阻参考值≥30MΩ”“C.W.L. 50/85/2 mm”）；
- 每条 cause 至少一条 `type: manual` 的 source：`doc` + `section` + 逐字 `quote`；
- 有对得上的案例，再加 `type: case`；
- 每个 cause 必须被至少一个 `conclude` 引用（`validate.py` 会查）。

## 4. 写 triage（重点，本次踩坑最多）

**硬规则：**

1. **只问现场能观察、能测的量**：有没有声音/电流/嗡嗡声、盘车能不能盘动、油样变色没有、水位多少、阀位、电压频率、转向。
2. **不问由型号或手册就能判定的事实来做分支**：
   - ❌ “这台泵有没有油室？” —— 表 4 给了 7 个型号的机油量，全系列都有；
   - ✅ “从油室放油口放一点油看看：油液有没有变色、发白或混水？”
   - 型号 / 品牌 / 系列在**第 0 步问一次**（用户没说才问），其余配置查 `applies_to` + 手册；这类问题随口确认一下也行，没问到也不要紧，但不要拿它当判定依据。
3. **不把别家/选配的东西当标配来问**：如“油室探头报警”只在 ABS 泵案例里出现，不是 Sulzer J 的配置 → 放 case 的 `note`，不进问题。
4. **一次只问一个检查点**，问法要带判据/阈值（读数多少算异常）；同一检查里的几个判据可以合写，但选项必须互斥、一选就能定。
5. **排序：先便宜后拆机**——外观/阀位 → 仪表读数 → 不拆机检查（放油、盘车、看水位）→ 拆检/解体；
6. 每个选项必须且只能落到 `then / conclude / see / other` 之一；每个节点至少 2 个选项；分支要穷尽（“是/否/都不对”）；
7. 没收住就 `other`，写明“表 6 列的原因都排除了，联系厂家”——**不许自己补原因**；
8. 每个节点 `why` 写清“在分哪两类原因”；
9. 一个问题能把候选砍半，2–4 问收敛最好，超过 6 问说明没按“先便宜后拆机”排；
10. 同一个原因或子分支在相邻条目重复出现时，用 `see` 指过去，不复制粘贴；各条目自己的入口检查（比如都要先盘叶轮）可以各自保留。

## 5. 补案例（L2）

1. 来源要公开可查（期刊、案例库、会议），**逐字**摘录进 `references/cases/<case_id>.md`：
   - 文件头写：作者、标题、期刊/收录方、年份期页、链接、摘录日期；
   - 正文放原文段落（可用省略号表示删节，被引quote必须是连续子串）。
2. 条目里写成 `type: case`，必须带：`case_id / title / author / year / venue / quote`，建议加 `note`；
3. **跨品牌/跨机型的一定写 `note`**（如“案例为 ABS 泵/轴流泵，只作机理旁证”）；
4. 案例提出手册没列的原因 → 新增一条 cause，`cause` 文本写明“**表 6 未列，案例补充**”，并在 `triage` 里加一问分支；
5. 题录不全（查不到原刊名）就如实写“原刊未标注”，不编；能补的再补；
5.5 在 `references/provenance.yaml` 的 `cases.<case_id>` 登记 `source_tier`（`journal_article` / `official_public` / `manufacturer_article` / `industry_media` / `community_ugc` / `third_party_copy` 等）、`verified_at`、`source_url`、`note`；原刊未标注/待核的期刊网页面归 `third_party_copy`，不冒充 `journal_article`；无链接写 `no_url_reason`；
6. 找不到合格挂载案例（四要素不足、跨品牌/跨型号/跨结构仅机理沾边、采购/项目公告、无故障现象或无处置结果等）时，**不写进 `references/cases/`，也不硬凑**：
   - 有原文可摘、值得留审计链的，写到 `references/case-boundaries/<slug>.md`，并在 `references/case-boundaries/provenance.yaml` 登记来源；文件头写明“C3 边界，不挂载、不计覆盖”；
   - 只有零结果、没有可摘原文的，在施工单 C3 和 `docs/roadmap.md` 记一句即可；
   - 边界记录以后复审满足四要素时，再按正常流程移回 `references/cases/` 并补挂到具体 cause。
6.5 来源链接巡检用 `python scripts/link_check.py --write` 生成 `docs/audits/link-check-<date>.md`；巡检只反映执行时网络环境，受限/超时不直接判失效，404/410 需人工复核后再决定是否补链或降级。

## 6. 安全门（safety）

- 只引用 CJJ 60 摘录里的原文：`clause + quote + note`，`quote` 逐字；
- “必须立即停机”“严禁”等字样不得弱化、不得改写成建议口吻；
- CJJ 60 的阈值（温升、水位差）可以写进 `confirm`，但条文不能算成“原因”。

## 7. 测试（必写，不然 CI 没活干）

1. `tests/identify.jsonl`：新增设备子类/系列至少加 1 条现场定位用例（命中系列或子类，planned 就期望定位到它、由 lookup 判未收录）；
2. `tests/cases.jsonl`：新增条目至少加 1 条正例；另外定期加负例/歧义（超范围、未收录、太模糊）；
2. `tests/triage_paths.jsonl`：
   - 每个 cause 至少一条路径能 `conclude` 到它；
   - `see` / `other` / `need_answer` 各至少测一次；
   - 改过 triage 节点，必须同步改路径用例（上次改 q4→q5 就踩了这个）；
3. 本地跑：施工中只做增量自检 —— `python scripts/validate.py --series <line-id>`、`python scripts/eval.py --series <line-id>`；只改某大类时可用 `--category pump`。提交前再跑一次全量 `python scripts/validate.py`、`python scripts/eval.py`，全绿再提交（CI 负责全量兜底）。

## 8. 提交

- commit message 写清改了什么（如 “fix trip q5: oil chamber is standard… ask drain-oil check instead”）；
- push 后等 GitHub Actions 出结果，绿了才算完；红了先修；
- 改前先 `git status` 看清楚工作区，别把临时文件带进去。

## 9. 提交前自检表

- [ ] 我有没有问“有没有 XXX”这种看型号/手册就知道的事？
- [ ] 我有没有把别家/选配的东西当标配问？
- [ ] 每个问题是不是现场能直接观察/测量？
- [ ] 每个 `cause` 至少一条 manual 逐字 quote，且被 `conclude` 引用？
- [ ] 跨品牌/跨机型案例写 `note` 了吗？题录不全有如实标注吗？
- [ ] 案例真的记录了本条目的现象与原因吗（不是只共享零件名/原因代码）？跨品牌/跨结构写清“借什么、不借什么”，并按 `docs/audits/cross-brand-audit.md` 标 A/B/C 分级？
- [ ] `safety` 照原文没弱化？
- [ ] 新增/修改的手册或案例已在 `references/provenance.yaml` 登记，`source_tier`、`verified_at`、`source_url`/`no_url_reason`、`note` 齐全；没有把第三方文库副本标成原厂 PDF、没有把原刊未标注的期刊网页面标成 `journal_article`？
- [ ] 条目已登记进 `catalog.yaml`，applies_to 与 line 的 brand/series/models 一致？
- [ ] 新增节点/分支，`triage_paths.jsonl` 同步了吗？
- [ ] 新增设备，`identify.jsonl` 加定位用例了吗？
- [ ] README 里的数字（原因数、案例数、eval 项数、追问路径数）同步了吗？
- [ ] 施工中按 `--series` / `--category` 做了增量自检，没有每步全库重跑？
- [ ] 提交前跑过一次全量 `validate.py` + `eval.py`，全绿、CI 绿？

## 10. 已知坑位清单（会持续加）

| 坑 | 怎么避 |
|---|---|
| 拿规范条文当排故主体 | CJJ 60 只放 `safety`，原因全走手册/案例 |
| 问“有没有油室” | 型号属性看 `applies_to` / 手册表 4，改成问放油检查结果 |
| 把 ABS 泵的“油室探头报警”当 Sulzer 标配 | 案例的选配写进 `note`，不写进问题 |
| 手册表 6 原文排版乱（半角括号、逗号） | 摘录原样照抄，别顺手改标点，validate 会比对 |
| 改 triage 忘了改测试路径 | 改完节点先 grep `triage_paths.jsonl` 里该条目的旧路径 |
| 案例题录查不全 | 如实写“原刊未标注”，不编刊名年份 |
| 案例缺就直接编 | 空着写进 roadmap（如：降噪/振动还缺公开维修案例） |
| 改了条数/测试数忘了同步 README | 提交前过一遍自检表里的数字项（本次就发现 README 还写着 38 项/25 条） |
| ask 文字写一半（残留“——”） | 写完后通读一遍每个节点的 ask，确认真的是能念给用户听的一句完整话 |
| 跨设备通用词抢命中（如格栅和泵都写“异响”） | `phenomenon` 尽量带设备词（“格栅异响”“格栅振动大”），加完新设备后跑全量 `eval.py`，看旧歧义用例是否被抢走 |
| 把网页技术文章写成“说明书” | 摘录文件头如实写“厂商技术文章（网页），非正式 PDF 说明书”，条目标题/输出也用“厂商资料” |
| PDF 表格跨页，网页抽取会把 10.1/10.2 或不同表拼在一起 | 下载原 PDF 按页核对，表格逐页抄；不要拿搜索片段当表格原文，本次格兰富 10.1/10.2 就靠按页重取才分清 |
| 把选配传感器（WIO / IO 113）当成“有没有”的配置问题来问 | 只问现场可观察的面板报警状态（有没有某种报警 / 不带传感器则跳过），不拿配置本身做分支 |
| 同一手册不同章节口径不一致（如允差 ±10% 与 -10% 至 +6%） | 不擅自合并；条目 quote 按故障表原文，另一处写进多源对照并注明出处，现场按对应章节口径核对 |
| 故障表的勾选和症状直觉冲突（如 KSB 表 27 的 A 列“泵运行但不输送液体”同时勾了无电压、线圈损坏、绕组温度/泄漏保护动作） | 先渲染原页核对确实是原表勾选，再照原表收录；在摘录备注写明“按原表照录，未自行改动”，不凭直觉删行或改列 |
| 不同品牌的转向判据不同（格兰富看电机外壳箭头顺时针；KSB 看泵开口叶轮逆时针） | 每个系列的转向问题只引本手册原文和观察点，不跨品牌套用“正确转向” |
| 只有英文/其他语种官方手册，没有官方中文版 | 摘录保留原文表（validate 逐字比对用），另附项目中文翻译；文件头写明“中文不是官方中文版，仅用于检索/追问/条目字段，安全与电气以原文为准”；条目 `quote` 引原文，中文进 `fix/confirm` |
| 同一品牌既有 active 具体系列又有 planned 泛系列（如 Flygt 3102 active + Flygt N 其他型号 planned） | planned 系列别名不要放裸品牌名（Flygt/飞力/Xylem），只放“N 系列”和其他具体型号（如 3301/3312…）；否则现场说“Flygt 3102”会被 resolve 判成命中两个系列，添加后跑 `identify.jsonl` 和 `resolve.py` 实测 |
| 同一品牌多个具体型号（Flygt 3102 / 3127 / 3085）故障表文字几乎一致 | 每个型号独立建条目、独立 `applies_to` 与 catalog line，不共用条目；可复用追问树结构，但摘要文件头、文档号、章节号（3127 为 7.2–7.6，3085 为 7.1–7.5）必须逐本核对 |
| 原故障表处置写“见*注释”，但手册全文找不到注释 | 照录“见*注释”，在摘录备注和条目 fix 里写明“原手册未给出注释内容”，不自行编造注释；可写按表内其他条目做超压排查的提示，但不冒充原注释 |
| 原故障表同一原因重复列两行（如 HDSR 电机不转“电机坏”重复） | 摘录保留原表两行，条目合并为一条原因并在摘录备注写明，不悄悄删行 |
| 只凭“都有轴承/都跳闸/原因代码相同”就把案例硬挂到具体原因上（2026-12-29 审计 P0 共撤 64 条） | 先读案例原文是否真的记录本条目现象、原因与处置；跨品牌/跨结构必须写清“借什么、不借什么”并标 A/B/C 分级；`validate.py` 已对 Aqua-Jet 加热器跳闸、ZTURBO B 排故点清单、Martin 撒料三类条目加案例原文语义词闸门，每个 case 来源也必须写 `note` 边界 |
| 一篇案例被复制到几十个系列充数（审计 Top 10 案例占 365 次挂载） | 每篇案例只保留 2–5 条最贴切挂载（个别专用案例 1 条），其余系列不用该案例凑覆盖；新增挂载前先查该案例在当前条目是否只是“顺带相关” |
| 同一事件被不同作者/渠道写成多篇案例文件（2026-12-29 合并 6 组） | 同一事件只保留 canonical 文件，其他文件原文并入“同源合并记录”并把 fault 的 `case_id` 全部指向 canonical；共享来源 URL 不等于同源，独立事故/不同页面不合并 |
| 从正文/文件头用正则抓 URL 时被括号或中文说明截断（2026-12-29 修正 12 条） | URL 原样照抄到 provenance；抓取后检查含非 ASCII、未闭合括号或中文说明尾巴的 URL；链接巡检报告出现 `HEAD ordinal not in range(128)` 或莫名 404 时优先核对原始 URL |
| 只写文件头来源性质、不登记 provenance | 每个手册/案例文件都必须有对应的 `manuals.<doc>` / `cases.<case_id>` 条目；`validate.py` 会检查覆盖和 fault 引用可查，`stats.py` 按此统计分层 |