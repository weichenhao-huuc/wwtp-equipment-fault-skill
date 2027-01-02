# 跳答引擎（`--facts`）接口定义

> 目的：把“逐问串行”改成“并行收集事实 + 只问判别键”。不改 77 棵未知树、不改知识条目、不改终点 schema；只加交互层入口与种子校验。

## 1. 命令

```powershell
# 未知型号树：明确类型 + 一次给多项事实
python scripts/unknown_diagnose.py --type screw-pump --facts '{"q_symptom":"low_flow","q_feed":"feed_ok"}'

# 事实较多时从文件读取
python scripts/unknown_diagnose.py --type screw-pump --facts @facts.json

# 已确认型号的条目追问树
python scripts/triage.py pump-sulzer-j-no-start --facts '{"q1":"a","q2":"c"}'

# 老手模式：原因清单（不逐问）
python scripts/triage.py pump-sulzer-j-no-start --hypotheses
```

## 2. facts 结构

`--facts` 是 JSON 对象，键为**节点 id**，值为**选项 key 或从 1 开始的序号**（与 `--answers` 支持的选项写法一致）：

```json
{
  "q_symptom": "low_flow",
  "q_feed": "feed_ok"
}
```

规则：

1. 引擎从 `start` 沿树走；节点在 facts 中有答案就校验并跳过，没有就停在该节点（`need_answer`）。
2. 不要求 facts 的键按路径顺序排列；但缺失前置节点时不会凭空跳过，一定停在第一个未答节点。
3. 选项不合法（key/序号不在该节点 options 中）直接报错，不静默选默认分支。
4. 多余/拼错的节点键不生效，并在 `unused_facts`/提示中原样列出。
5. 用户“不知道/看不到”不等于已答：不要把这类回答塞成事实；让引擎停在该节点，或由用户明确选择对应节点里的 `unknown` 选项。

## 3. 返回状态（纯函数 `walk_with_facts`）

| status | 含义 | 输出 |
| --- | --- | --- |
| `need_answer` | 停在第一个未答分叉 | `node_id`、`node`（ask/options）、`path`、`unused_facts` |
| `concluded` | 已到终点 | `outcome`、`level`、`path`、`unused_facts` |
| `bad_answer` | 该节点选项非法 | `node_id`、`given`、`allowed`、`path` |

CLI 对应行为：`concluded` 输出完整终点结论（与普通模式同一套 `render_outcome`）；`need_answer` 只打印那个问题和选项；`bad_answer` 退出码 2。

## 4. 事实抽取（宿主 LLM 负责）

- 只抽取用户原话直接支持的现场事实：现象、阀门开度、液位、电流、声音、气味、是否盘得动、有无供电等。
- “大概/好像/应该是”不写成事实；需要核实就按当前问题去问。
- 节点 id 与选项 key 以 `references/unknown-trees/<id>.yaml` / `references/faults/<id>.yaml` 为准，不自行造键名。
- 安全红线仍优先：漏电/触电/冒烟/焦糊味/水淹等直接走安全停机，不做设备识别或跳答。

## 5. 三档对话模式

| 模式 | 入口 | 适用 |
| --- | --- | --- |
| A · 逐问 | 原 `unknown_diagnose.py` / `triage.py` 单问 | 没经验、描述少 |
| B · 一次收口 | `--facts` | 值班员/有经验运维，开场能说多项观察 |
| C · 假设清单 | `triage.py --hypotheses` | 老手只要原因排名 + 一击确认法 |

C 模式说明：排序只依据条目已有的 `prior`（high/medium/low）与已录入证据记录数（手册/案例来源条数），**不是现场发生概率**；输出会明确标注，且仍要求按每条确认方法核实。来源计数少可能只是收录覆盖不足，不能当现场频率。

## 6. 种子校验

```powershell
python scripts/unknown_diagnose.py --check-facts
```

对全部 77 棵树、9241 条根→终点路径，逐条验证：

- **全量事实**：一次走到底，终点与路径枚举一致、顺序一致；
- **前缀事实**：任意 k 步已答必须跳过 k 步并停在下一步节点；
- **非法回答**：必须报 `bad_answer`；
- **多余事实**：仍走到正确终点，且多余键列入 `unused_facts`。

当前共 69759 组事实种子全部通过；已接入 CI（`.github/workflows/ci.yml`）。

## 7. 边界

- 本轮不动 `references/unknown-trees/*.yaml`、`references/faults/*.yaml`、`references/tests.yaml`（未知树子系统继续封版）。
- `--facts` 是确定性跳答，不做自由文本匹配/猜测；自由文本到节点事实的映射由宿主 LLM 依据 SKILL.md 完成。
- 2027-01-02 入口兜底修正：71 棵树把入口“说不清/其他现象”由直连 `blocked_on` 改接 `q_basic_observe` 安全观察网关（纯数据迁移，不新增 schema/登记表/知识条目，终点总数不变）；`up03` 等 60 条兜底种子改为走网关 `no_idea`，新增 6 条经网关进入具体见现象分支的种子。
