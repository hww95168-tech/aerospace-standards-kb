# 团队协作与标准入库规范（10~20 人小团队适用）

本仓库作为团队航天标准云端知识库的**单一事实来源（SSOT）**，采用 **Git 分支 + Pull Request 评审 + 自动化脚本校验** 的轻量治理模式。

## 1. 铁律与合规红线（严禁触碰）

1. **只收录公网公开信息**：严禁向本仓库上传任何涉密文件（涉密 GJB/QJ、内部型号研制规范、未脱敏设计输入）、受 ITAR/EAR 出口管制文档或盗版付费标准 PDF（ISO/IPC 等）。
2. **禁止直接提交 PDF 原文**：`.gitignore` 已默认屏蔽 `*.pdf`。L1 公开标准请在 `source_url` 中填写**官方公开页面或官方 PDF 直链**；如需为 NotebookLM / 本地 RAG 准备公开全文，请在本地独立目录按 `source_url` 拉取。
3. **零幻觉核验（QA-01）**：禁止直接将大模型生成的标准号未经核实写入 `data/standards_catalog.yaml`。每条新增或修订记录都必须由提交人亲赴官方检索源核对编号、现行版本、发布日期与中文/英文全称，并填写 `source_url` 与 `verified_by`。

## 2. 角色分工建议（10~20 人规模）

| 角色 | 建议人数 | 核心职责 |
| :--- | :---: | :--- |
| **知识库管理员（Maintainer）** | 1~2 人 | 维护 `schema/taxonomy.yaml`、合并 PR、运行季度查新与全量导出、同步更新 Notion/飞书多维表格 |
| **专业域责任人（Domain Owner）** | 4~6 人 | 按专业（总体/环境试验/EMC/通信协议/软件FPGA/工艺元器件）审核对应领域 PR，维护跨体系对标表 |
| **全体研发成员（Contributor）** | 10~20 人 | 查阅标准、提交缺失标准 PR、在项目中补充“工程裁剪备注”、反馈过期/废止标准 |

## 3. 新增或更新标准的标准操作流程（SOP）

1. 从 `main` 拉取特性分支：
   ```bash
   git checkout -b feat/add-<标准号或专题>
   ```
2. 参考 [standard_entry_template.yaml](docs/templates/standard_entry_template.yaml)，向 `data/standards_catalog.yaml` 追加或修改条目。
3. 遵循受控词表 [schema/taxonomy.yaml](schema/taxonomy.yaml) 填写枚举字段（禁止自造标签）。
4. 运行本地自动校验并重新生成导出文件（CSV / JSON / Markdown 总览）：
   ```bash
   python3 scripts/validate_and_export.py
   ```
5. 确认输出 `ALL CHECKS PASSED` 且无报错后，提交 PR 并 `@` 对应专业域责任人 Review：
   - Review 重点：① 官方 URL 可访问且编号/版本一致；② 合规分级正确（无 L3）；③ 与中国体系主视角对标关系合理。
6. PR 合并到 `main` 后，管理员可将 `data/exports/standards_catalog.csv` 增量同步至团队 Notion / 飞书多维表格。

## 4. 季度查新维护机制

每季度末执行一次轻量巡检：
1. 运行 `python3 scripts/check_links.py` 检查官方源链接可达性；
2. 人工抽检四大官方动态页面（国标全文公开最新公告、NASA NTSS Recent Updates、ECSS List of Published Standards、CCSDS Active Publications）；
3. 若发现标准升版（如 `GB/T 34515-2017` → `GB/T 34515-2026`），将旧版 `lifecycle_status` 更新为 `已废止 Superseded`，填写 `superseded_by`，并新增现行版条目。
