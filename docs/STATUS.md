# 仓库状态（自动生成）

> 本文件由 `python scripts/stats.py --write` 根据当前仓库内容生成，**不要手改**；CI 通过 `python scripts/stats.py --check` 校验其与仓库现状一致。

## 目录与知识量

- 设备目录：**9 大类 / 22 类型 / 71 个 active 系列 + 1 个 planned 系列**
- 故障条目：**511 条**（356 条至少挂 1 条案例旁证，155 条整条零案例）
- 原因记录：**2121 条**（822 条至少挂 1 条案例旁证，1299 条零案例）
- 维修案例：**392 篇**（已引用 338 篇，未挂载 54 篇；共 1046 次引用）
- 手册摘录：**71 份**
- 未知型号通用诊断树：**22 张**

## 来源分层（`references/provenance.yaml`，盘点日 2026-12-29）

- 手册摘录 **71 份**：原厂/官方公开 PDF 31、厂商/官方公开网页 5、第三方文库/文档站副本或来源不明转载 35；直接引文 **2421 条**（原厂/官方公开 PDF 1007、厂商/官方公开网页 158、第三方文库/文档站副本或来源不明转载 1256）
- 维修案例 **392 篇**：期刊/会议论文 127、政府/水务/国企/协会等官方公开材料 102、厂商/服务商技术文章或案例 83、行业媒体/门户/自媒体 56、论坛/社区 UGC 1、第三方文库/文档站副本或来源不明转载 23；案例引文 **1046 次**（期刊/会议论文 369、政府/水务/国企/协会等官方公开材料 204、厂商/服务商技术文章或案例 232、行业媒体/门户/自媒体 172、第三方文库/文档站副本或来源不明转载 69）
- 分层只说明出处类型，不代表内容真伪已逐条复核；链接巡检用 `python scripts/link_check.py --write`，报告见 `docs/audits/link-check-2026-12-29.md`（反映执行时网络可达性，不作为来源失效的单独依据）。

## 种子测试集（`scripts/eval.py`）

- 合计：**4165 项**
  - `tests/cases.jsonl`：791
  - `tests/identify.jsonl`：384
  - `tests/triage_paths.jsonl`：2879
  - `tests/unknown_cases.jsonl`：30
  - `tests/unknown_paths.jsonl`：81

## 校验入口

- `python scripts/stats.py --check`：本文件与仓库现状一致
- `python scripts/validate.py`：条目结构、追问树、引文逐字溯源、catalog 一致性、provenance 来源分层覆盖
- `python scripts/link_check.py`：按 provenance 清单巡检来源链接可达性（独立脚本，不属 CI）
- `python scripts/unknown_diagnose.py --check`：通用树全覆盖、可达性、无环、无品牌名
- `python scripts/unknown_diagnose.py --check-paths`：全部根→终点路径逐条实跑
- `python scripts/eval.py`：全量种子测试集
