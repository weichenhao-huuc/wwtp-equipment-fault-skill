# 仓库状态（自动生成）

> 本文件由 `python scripts/stats.py --write` 根据当前仓库内容生成，**不要手改**；CI 通过 `python scripts/stats.py --check` 校验其与仓库现状一致。

## 目录与知识量

- 设备目录：**9 大类 / 22 类型 / 71 个 active 系列 + 1 个 planned 系列**
- 故障条目：**511 条**（402 条至少挂 1 条案例旁证，109 条整条零案例）
- 原因记录：**2121 条**（1011 条至少挂 1 条案例旁证，1110 条零案例）
- 维修案例：**387 篇**（已引用 342 篇，未挂载 45 篇；共 1401 次引用）
- 手册摘录：**71 份**
- 未知型号通用诊断树：**22 张**

## 种子测试集（`scripts/eval.py`）

- 合计：**4165 项**
  - `tests/cases.jsonl`：791
  - `tests/identify.jsonl`：384
  - `tests/triage_paths.jsonl`：2879
  - `tests/unknown_cases.jsonl`：30
  - `tests/unknown_paths.jsonl`：81

## 校验入口

- `python scripts/stats.py --check`：本文件与仓库现状一致
- `python scripts/validate.py`：条目结构、追问树、引文逐字溯源、catalog 一致性
- `python scripts/unknown_diagnose.py --check`：通用树全覆盖、可达性、无环、无品牌名
- `python scripts/unknown_diagnose.py --check-paths`：全部根→终点路径逐条实跑
- `python scripts/eval.py`：全量种子测试集
