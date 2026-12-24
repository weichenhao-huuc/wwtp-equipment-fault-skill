# 查重记录（2026-12-24）

动手前查了三层：学术文献、开源仓库、形态先例。

## 结论

- 学术上「污水 + LLM/RAG」已是热区，不能当卖点：
  - AutoWWTP-ASM（中科院生态中心）：LLM agent 做 ASM 建模与诊断，开源 LangGraph 代码，并提供 Codex / Claude Code / Agent Skill 三种实现 —— https://pubmed.ncbi.nlm.nih.gov/42917025/
  - WaterRAG（ES&T）：多智能体 RAG，7637 篇文献，污水问答 80.51% —— https://pubs.acs.org/doi/10.1021/acs.est.5c15806
  - KG+多模态 RAG 污水工艺问答（含故障诊断场景）—— http://lib.cqvip.com/Qikan/Article/Detail?id=7204196317
  - 污水处理厂设备故障诊断与维修知识图谱（千余条维修记录）—— http://www.scslfd.com/webapp/accessory/ueditor/upload/file/20260320/1773990765679077329.pdf
- 开源上最接近的是 xianyouxupeng/wastewater-ops-agent（Streamlit + LLM，10 条故障树，主要覆盖工艺异常，设备只有曝气 1 条）。两者切的问题不同，不算正面撞车。
- 形态先例（证明「标准条文 + 只提示不结论」的 skill 可行）：
  - predictive-maintenance-mcp（旋转机械振动诊断，引用 ISO 20816，拒绝猜测）—— https://pypi.org/project/predictive-maintenance-mcp/
  - PerryLink/dsh-soilwater-check（依据技术导则核对记录，仅提示差异）
- 空白格：**设备本体故障 + CJJ 60 条文级溯源 + 零模型 Skill 包 + 可机检引文**。

## 局限

只搜了仓库名/描述/README 与网页检索，GitHub 代码级搜索需要登录，未做；中文期刊全文未逐篇查。