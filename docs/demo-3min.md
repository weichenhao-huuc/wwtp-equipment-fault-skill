# 3 分钟演示脚本

> 目标：让导师/评审在 3 分钟内听懂“这是能跑的 Agent Skill，不是资料堆，也不是让大模型瞎猜”。
> 演示前先把仓库拉到本地，装好 `pyyaml`；全程离线，不需要 API key。

## 0:00–0:25 开场：它是什么

> “这是给 AI Agent 用的污水厂设备故障排故 Skill。前面只有一个 `SKILL.md` 入口，后面是 1287 条带原文出处的故障条目、77 张未知型号决策树，以及纯 Python 的确定性诊断脚本。核心就一句：**不靠大模型编原因，只按现场证据收敛**。”

## 0:25–0:55 先定位设备：不猜

```bash
python scripts/resolve.py "进水泵房的泵坑边 4 号 ABS 进水潜污泵又跳了"
```

输出会提示命中 Sulzer J 与 ABS XFP 两个候选系列，要求确认；再说：

> “它不会看到 ABS 就硬猜系列；型号不确认，就不引用具体系列的原因和阈值。”

```bash
python scripts/lookup.py "Sulzer J7 的泵一启动就跳，热保护动作"
```

命中 `pump-sulzer-j-trip`，并给出第一问“断电挂牌后，手动盘叶轮能不能盘动”。

## 0:55–1:35 已知型号：一次收口，只问判别键

```bash
python scripts/triage.py pump-sulzer-j-trip --facts '{"q1":"b"}'
```

关键讲法：

> “用户已经说过‘能盘动、没有杂物’，引擎直接跳过第一问，只停在下一个真正影响分叉的问题：电压和频率。不是把十个问题从头问一遍。”

```bash
python scripts/triage.py pump-sulzer-j-trip --facts '{"q1":"b","q2":"c","q3":"c","q4":"a"}'
```

输出结论“电机异常”，同时带三样东西：手册原文出处、公开案例旁证、CJJ 60-2011 安全条款（起吊严禁牵提电缆等）。

## 1:35–2:15 未知型号：先安全观察，不假确诊

```bash
python scripts/unknown_diagnose.py --type bar-screen --facts '{"q_symptom":"unclear","q_basic_observe":"chain","q_chain_tension":"tension"}'
```

输入是“说不清具体现象，但现场看到链条过松”；走新加的观察网关后收口到“链条张紧不当或左右张紧不一致”，并给处置。

再补一句：

> “如果现场确实没人能观察，选 `no_idea`，它会落到带合同的 `blocked_on`：写清谁去做、做什么检查、不同结果分别怎么走——不是一句‘信息不足’就结束。”

```bash
python scripts/unknown_diagnose.py --type bar-screen --facts '{"q_symptom":"unclear","q_basic_observe":"no_idea"}'
```

（输出为挂起待判别 + 现场五项安全观察 + 结果对应分支；全局 656 个 `blocked_on` 全部这样带判别合同。）

## 2:15–2:45 凭什么信：校验与边界

```bash
python scripts/unknown_diagnose.py --check
python scripts/stats.py --check
```

口头补充（不必现场跑，`eval.py` 约 1 分钟）：

- `validate.py` 1287/1287；引文逐字子串比对，对不上 CI 就红；
- `eval.py` 9768/9768；未知树 9241 条路径、69759 组事实种子全过；
- 77 棵树 / 1803 终点：1125 `concluded`、22 `safety_stop`、656 `blocked_on`、0 违规；
- 859 条零公开案例的故障条目如实标注，不拿弱案例凑数。

## 2:45–3:00 收尾：边界和下一步

> “现在 schema、试验注册表、安全门禁和测试都已经封版，下一步不是继续加代码，而是拿现场真实维修记录校准那 104 个目前只靠基础观察/报警代码的弱判别终点。我要的不是更多功能，是让它更像师傅真的会怎么做。”

## 演示前检查

```bash
python scripts/unknown_diagnose.py --check
python scripts/stats.py --check
```

- 两条都在 1 秒内通过再开始；`eval.py` 可提前跑完并在口播中报结果。
- 终端字号调大，命令提前复制到记事本，防止现场敲错引号。
- 如果时间被压缩：砍掉 `resolve.py` 候选演示，保留“已知型号一次收口 + 未知型号观察网关 + 校验”三段即可。

## 备用问答

- **问：这跟把手册喂给大模型有什么不同？**  
  答：模型负责理解现场描述和提取事实；结论、出处、安全停机和挂起合同由知识库和确定性脚本给，不靠模型自由发挥。
- **问：为什么还有 656 个 `blocked_on`？**  
  答：现场确实需要测绝缘、拆检、核对报警代码或等人观察才能确认；提前写死结论就是假确诊。每个挂起都有谁做、做什么、结果怎么走。
- **问：为什么不做工艺异常（出水超标、污泥膨胀）？**  
  答：本项目只做设备本体故障；工艺异常明确不接，避免范围膨胀后每条都不深。
