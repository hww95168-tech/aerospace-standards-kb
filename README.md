# 航天产品规范、协议与技术标准云端知识库（Aerospace Standards KB）

> **定位**：面向 **10~20 人研发团队** 的轻量级 Git 工程底库（Single Source of Truth），**以中国航天体系（GJB / QJ / GB-T）为主视角**，横向对标 **NASA、ESA/ECSS 与 CCSDS/ISO**，严格遵循 **“只收录公网公开信息”** 红线与 **“先通用、再细分”** 架构。
> 支持一键导出为标准 **CSV / JSON / Markdown**，无缝对接 **Notion / 飞书多维表格 / NotebookLM / RAG 知识库**，支撑后续航天产品正向设计与需求分解。

---

## 快速导航

- 🧭 **交互式检索与跨体系对标看板（离线单文件可直接浏览器打开）**：[docs/explorer.html](docs/explorer.html)
- 📊 **自动生成总表与统计**：[data/exports/CATALOG_SUMMARY.md](data/exports/CATALOG_SUMMARY.md)
- 🇨🇳↔🌐 **中国主视角跨体系对标矩阵**：[docs/cross_system_mapping.md](docs/cross_system_mapping.md)
- 🔗 **四大体系官方公开检索源登记簿**：[docs/official_sources.md](docs/official_sources.md)
- 🧭 **先通用、再细分：专业域导读**：
  - [00｜通用基础标准包（所有航天产品必查）](docs/domains/00_general_baseline.md)
  - [01｜细分域：环境适应性与试验验证](docs/domains/01_spacecraft_env_test.md)
  - [02｜细分域：测控通信、星载总线与空间协议](docs/domains/02_comm_bus_protocol.md)
  - [03｜细分域：星载电子、嵌入式软件/FPGA与元器件工艺](docs/domains/03_avionics_sw_eee.md)
- 🛠️ **联动后续产品设计**：[基于本知识库的需求分解提示词模板](docs/templates/design_decomp_prompt.md)
- 👥 **10~20 人团队协作与审核 SOP**：[CONTRIBUTING.md](CONTRIBUTING.md)

---

## 仓库目录结构

```text
aerospace-standards-kb/
├── README.md                              # 总览与快速上手
├── CONTRIBUTING.md                        # 团队 PR 协作、QA-01 零幻觉核验与 L1/L2/L3 合规红线
├── schema/
│   └── taxonomy.yaml                      # 受控三维词表（机构体系 / 文件类型 / 专业域 / 合规分级）
├── data/
│   ├── standards_catalog.yaml             # 【单一事实来源 SSOT】经公网核验的核心标准主数据
│   └── exports/                           # 脚本自动生成，禁止手改
│       ├── standards_catalog.csv          # UTF-8 BOM CSV，直接导入 Notion / 飞书多维表格 / Excel
│       ├── standards_catalog.json         # 标准 JSON，直接接入 Web / Dify / RAG 管道
│       └── CATALOG_SUMMARY.md             # 统计概览 + 分体系/分轨道目录总表
├── docs/
│   ├── official_sources.md                # 四大体系官方权威公开检索入口
│   ├── cross_system_mapping.md            # 中国主视角跨体系对标表
│   ├── domains/                           # 通用基础包 + 细分专业导读
│   └── templates/                         # 新增标准 YAML 模板 + 产品需求分解 Prompt
└── scripts/
    ├── validate_and_export.py             # Schema/枚举/合规红线/引用完整性校验 + 一键导出
    └── check_links.py                     # 季度查新：官方 URL 可达性巡检脚本
```

---

## 常用操作（工程师 1 分钟上手）

### 1. 校验主库并导出 Notion / 飞书 / RAG 数据文件
```bash
python3 scripts/validate_and_export.py
```
运行后将自动检查：
- 必填字段完整性与 `kb_id` / `doc_number` 唯一性；
- 所有枚举值是否严格符合 `schema/taxonomy.yaml`；
- **合规硬红线**：禁止出现 `L3` 涉密/受控条目，禁止出现非 `https://` / `http://` 链接；
- `cross_ref_ids` 跨体系引用指针是否存在悬空 ID；
- 自动重新生成 `data/exports/standards_catalog.csv`、`standards_catalog.json` 与 `CATALOG_SUMMARY.md`。

### 2. 导入云端协作工具（Notion / 飞书 / NotebookLM）
- **Notion / 飞书多维表格**：直接导入 `data/exports/standards_catalog.csv`（UTF-8 with BOM，中文零乱码），即可按 `agency_system`、`scope_track`、`disciplines`、`compliance_level` 建立看板与筛选视图。
- **NotebookLM / 轻量 RAG**：筛选 `compliance_level == "L1-公开全文"` 的条目，按 `source_url` 从官方网站下载公开 PDF，并将 `CATALOG_SUMMARY.md` 一并作为目录索引导入 NotebookLM，即可实现带条款溯源的语义问答。

### 3. 季度官方链接巡检
```bash
python3 scripts/check_links.py --timeout 10
```

### 4. 一键拉取官方公开全文 PDF 并生成 Drive / NotebookLM 导入包（方案 A）
```bash
python3 scripts/fetch_public_pdfs.py --out ../aerospace-standards-pack
```
脚本将仅从 NASA 与 CCSDS 官方公开直链并发下载 29 份核心全文 PDF（自动校验 `%PDF-` 文件头与 SHA-256），并与总览目录、中国主视角对标表、Google Sheets 导入 CSV 及交互看板一起整理至独立打包目录（不会污染 Git 仓库）。

