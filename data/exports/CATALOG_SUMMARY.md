# 航天产品规范、协议与技术标准总览（自动生成）

> 本文件由 `scripts/validate_and_export.py` 自动从 `data/standards_catalog.yaml` 生成，**请勿手动修改**。
> 当前收录已核验公网公开标准总数：**84 项**（中国航天主视角排序）。

## 1. 统计概览

### 按机构与标准体系分布
| 机构/标准体系 | 收录数量 |
| :--- | :---: |
| `CN-GJB` | 9 |
| `CN-QJ` | 3 |
| `CN-GB` | 16 |
| `NASA-NODIS` | 3 |
| `NASA-Center` | 1 |
| `NASA-NTSS` | 17 |
| `ESA-ECSS` | 24 |
| `CCSDS` | 8 |
| `ISO-TC20` | 3 |

### 按“先通用、再细分”轨道分布
| 轨道分类 | 数量 |
| :--- | :---: |
| `通用基础` | 40 |
| `领域细分` | 44 |

### 按合规分级分布
| 合规分级 | 数量 |
| :--- | :---: |
| `L2-付费或受限仅存索引` | 16 |
| `L1-公开全文` | 68 |

### 按航天专业域覆盖频次（支持多标签）
| 专业域 | 覆盖标准数 |
| :--- | :---: |
| 测控通信与总线协议 | 21 |
| 环境适应性与试验验证 | 18 |
| 质量与六性（RAMS） | 17 |
| 总体SE与项目管理 | 13 |
| 软件与FPGA | 11 |
| 元器件与材料工艺 | 11 |
| 结构与机构 | 11 |
| 电磁兼容（EMC/ESD） | 7 |
| 供配电与电装 | 7 |
| 热控 | 4 |
| 空间安全与碎片减缓 | 4 |
| 地面支持与运控 | 2 |

---

## 2. 完整标准目录（按中国主视角分组）

### CN-GJB（9 项）

| 编号 | 标准号 | 中文名称 | 轨道 | 专业域 | 版本/状态 | 合规分级 | 官方入口 |
| :--- | :--- | :--- | :---: | :--- | :--- | :--- | :---: |
| `STD-CN-GJB-0001` | **GJB 9001C-2017** | 质量管理体系要求 | 通用基础 | 质量与六性（RAMS） / 总体SE与项目管理 | 2017版 (现行) | L2索引 | [官方源](https://std.samr.gov.cn/) |
| `STD-CN-GJB-0002` | **GJB 450B-2021** | 装备可靠性工作通用要求 | 通用基础 | 质量与六性（RAMS） | 2021版 (现行) | L2索引 | [官方源](https://std.samr.gov.cn/) |
| `STD-CN-GJB-0003` | **GJB 900A-2012** | 系统安全性通用大纲 | 通用基础 | 质量与六性（RAMS） | 2012版 (现行) | L2索引 | [官方源](https://std.samr.gov.cn/) |
| `STD-CN-GJB-0004` | **GJB 2547A-2012** | 装备测试性大纲 | 通用基础 | 质量与六性（RAMS） | 2012版 (现行) | L2索引 | [官方源](https://std.samr.gov.cn/) |
| `STD-CN-GJB-0005` | **GJB 4239-2001** | 装备环境工程通用要求 | 通用基础 | 环境适应性与试验验证 / 质量与六性（RAMS） | 2001版 (现行) | L2索引 | [官方源](https://std.samr.gov.cn/) |
| `STD-CN-GJB-0006` | **GJB 1027A-2020** | 运载器、上面级和航天器试验要求 | 通用基础 | 环境适应性与试验验证 / 总体SE与项目管理 | 2020版 (现行) | L2索引 | [官方源](https://std.samr.gov.cn/) |
| `STD-CN-GJB-0007` | **GJB 151B-2013** | 军用设备和分系统电磁发射和敏感度要求与测量 | 通用基础 | 电磁兼容（EMC/ESD） / 环境适应性与试验验证 | 2013版 (现行) | L2索引 | [官方源](https://std.samr.gov.cn/) |
| `STD-CN-GJB-0008` | **GJB 5000B-2021** | 军用软件能力成熟度模型 | 领域细分 | 软件与FPGA / 质量与六性（RAMS） | 2021版 (现行) | L2索引 | [官方源](https://std.samr.gov.cn/) |
| `STD-CN-GJB-0009` | **GJB 438C-2021** | 军用软件开发文档通用要求 | 领域细分 | 软件与FPGA | 2021版 (现行) | L2索引 | [官方源](https://std.samr.gov.cn/) |

### CN-QJ（3 项）

| 编号 | 标准号 | 中文名称 | 轨道 | 专业域 | 版本/状态 | 合规分级 | 官方入口 |
| :--- | :--- | :--- | :---: | :--- | :--- | :--- | :---: |
| `STD-CN-QJ-0001` | **QJ 2850A-2011** | 航天产品多余物预防和控制 | 通用基础 | 质量与六性（RAMS） / 元器件与材料工艺 | 2011版 (现行) | L2索引 | [官方源](https://std.samr.gov.cn/) |
| `STD-CN-QJ-0002` | **QJ 1693-1989** | 电子元器件防静电要求 | 通用基础 | 电磁兼容（EMC/ESD） / 元器件与材料工艺 | 1989版 (现行) | L2索引 | [官方源](https://std.samr.gov.cn/) |
| `STD-CN-QJ-0003` | **QJ 2630.5-1998** | 卫星组件空间环境试验方法 真空冷焊试验 | 领域细分 | 环境适应性与试验验证 / 结构与机构 | 1998版 (现行) | L2索引 | [官方源](https://std.samr.gov.cn/) |

### CN-GB（16 项）

| 编号 | 标准号 | 中文名称 | 轨道 | 专业域 | 版本/状态 | 合规分级 | 官方入口 |
| :--- | :--- | :--- | :---: | :--- | :--- | :--- | :---: |
| `STD-CN-GB-0001` | **GB/T 42863-2023** | 航天器通用试验方法 | 通用基础 | 环境适应性与试验验证 | 2023版 (现行) | L2索引 | [官方源](https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=203AC5678702A3696CD53F843EA9C3B1) |
| `STD-CN-GB-0002` | **GB/T 34515-2026** | 航天器热平衡试验方法 | 领域细分 | 环境适应性与试验验证 / 热控 | 2026版 (现行) | L1公开 | [官方源](https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=B4DD2016022168C9F77C2D27507CDEAD) |
| `STD-CN-GB-0003` | **GB/T 34522-2017** | 航天器热真空试验方法 | 领域细分 | 环境适应性与试验验证 / 热控 | 2017版 (现行) | L1公开 | [官方源](https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=676D22B079B710E5211DA5837754582B) |
| `STD-CN-GB-0004` | **GB/T 47271-2026** | 航天器声试验方法 | 领域细分 | 环境适应性与试验验证 / 结构与机构 | 2026版 (现行) | L1公开 | [官方源](https://openstd.samr.gov.cn/bzgk/std/nd?no=2721) |
| `STD-CN-GB-0005` | **GB/T 46189-2025** | 空间环境 航天器组件空间环境效应地面模拟试验通用要求 | 领域细分 | 环境适应性与试验验证 / 元器件与材料工艺 | 2025版 (现行) | L1公开 | [官方源](https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=2D58E4E5F395FC80879D520F009B76D5) |
| `STD-CN-GB-0006` | **GB/T 41543-2022** | 空间环境 航天材料空间环境效应模拟试验通用规范 | 领域细分 | 元器件与材料工艺 / 环境适应性与试验验证 | 2022版 (现行) | L1公开 | [官方源](https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=2E47384D501BEB36C01B03DDBE5F3053) |
| `STD-CN-GB-0007` | **GB/T 40539-2021** | 航天器多余物预防和控制要求 | 通用基础 | 质量与六性（RAMS） / 元器件与材料工艺 | 2021版 (现行) | L1公开 | [官方源](https://openstd.samr.gov.cn/) |
| `STD-CN-GB-0008` | **GB/T 6494-2017** | 航天用太阳电池电性能测试方法 | 领域细分 | 供配电与电装 | 2017版 (现行) | L1公开 | [官方源](https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=2B4971032BCF499BC0A91573726A38A1) |
| `STD-CN-GB-0009` | **GB/T 42037-2022** | 空间数据与信息传输系统 参考体系架构 | 通用基础 | 测控通信与总线协议 / 总体SE与项目管理 | 2022版 (现行) | L1公开 | [官方源](https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=465F227536D3E4DD4142FB9BDE1A9DDA) |
| `STD-CN-GB-0010` | **GB/T 46525-2025** | 空间数据与信息传输系统 航天器信息系统业务和协议体系结构 | 领域细分 | 测控通信与总线协议 / 软件与FPGA | 2025版 (现行) | L1公开 | [官方源](https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=87D810A9877C7FF25A874AD7DA5DBB3E) |
| `STD-CN-GB-0011` | **GB/T 43374-2023** | 空间数据与信息传输系统 航天器信息系统软件体系结构 | 领域细分 | 软件与FPGA / 测控通信与总线协议 | 2023版 (现行) | L1公开 | [官方源](https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=6A9CF5FAA252A647C186A9355394D947) |
| `STD-CN-GB-0012` | **GB/T 43669-2024** | 空间数据与信息传输系统 航天器1553B总线通信协议 | 领域细分 | 测控通信与总线协议 / 供配电与电装 | 2024版 (现行) | L1公开 | [官方源](https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=4E956798E7798BCD8C88455686117E43) |
| `STD-CN-GB-0013` | **GB/T 43671-2024** | 空间数据与信息传输系统 航天器CAN总线通信协议 | 领域细分 | 测控通信与总线协议 / 供配电与电装 | 2024版 (现行) | L1公开 | [官方源](https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=941B1766F534DFC864D744634A485E38) |
| `STD-CN-GB-0014` | **GB/T 46724-2025** | 空间数据与信息传输系统 DVB-S2标准承载空间数据链路协议 | 领域细分 | 测控通信与总线协议 | 2025版 (现行) | L1公开 | [官方源](https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=27218ADFDD8249107FAD7B67F915C90F) |
| `STD-CN-GB-0015` | **GB/T 43372-2023** | 空间数据与信息传输系统 深空光通信物理层 | 领域细分 | 测控通信与总线协议 | 2023版 (现行) | L1公开 | [官方源](https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=9704A45FD39E16077355295FE360F050) |
| `STD-CN-GB-0016` | **GB/T 43424-2023** | 空间数据与信息传输系统 运载火箭/航天器图像通信要求 | 领域细分 | 测控通信与总线协议 | 2023版 (现行) | L1公开 | [官方源](https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=CB1C674AE34F91493F3C78D27C02A50A) |

### NASA-NODIS（3 项）

| 编号 | 标准号 | 中文名称 | 轨道 | 专业域 | 版本/状态 | 合规分级 | 官方入口 |
| :--- | :--- | :--- | :---: | :--- | :--- | :--- | :---: |
| `STD-NASA-0001` | **NPR 7120.5F** | NASA 航天计划与项目管理要求 | 通用基础 | 总体SE与项目管理 | Rev.F w/Change 4 (现行) | L1公开 | [官方源](https://nodis3.gsfc.nasa.gov/displayDir.cfm?t=NPR&c=7120&s=5E) |
| `STD-NASA-0002` | **NPR 7123.1C** | NASA 系统工程过程与要求 | 通用基础 | 总体SE与项目管理 | Rev.C (现行) | L1公开 | [官方源](https://nodis3.gsfc.nasa.gov/displayAll.cfm?Internal_ID=N_PR_7123_0001_&page_name=ALL) |
| `STD-NASA-0003` | **NPR 7150.2C** | NASA 软件工程要求 | 领域细分 | 软件与FPGA | Rev.C (现行) | L1公开 | [官方源](https://nodis3.gsfc.nasa.gov/) |

### NASA-Center（1 项）

| 编号 | 标准号 | 中文名称 | 轨道 | 专业域 | 版本/状态 | 合规分级 | 官方入口 |
| :--- | :--- | :--- | :---: | :--- | :--- | :--- | :---: |
| `STD-NASA-0004` | **GSFC-STD-7000B** | 通用环境验证标准（GEVS） | 通用基础 | 环境适应性与试验验证 / 结构与机构 / 热控 / 电磁兼容（EMC/ESD） | Rev.B (现行) | L1公开 | [官方源](https://standards.nasa.gov/standard/GSFC/GSFC-STD-7000) |

### NASA-NTSS（17 项）

| 编号 | 标准号 | 中文名称 | 轨道 | 专业域 | 版本/状态 | 合规分级 | 官方入口 |
| :--- | :--- | :--- | :---: | :--- | :--- | :--- | :---: |
| `STD-NASA-0005` | **NASA-STD-7002B** | 有效载荷试验要求 | 通用基础 | 环境适应性与试验验证 | Rev.B w/Change 1 (现行) | L1公开 | [官方源](https://standards.nasa.gov/all-standards) |
| `STD-NASA-0006` | **NASA-STD-7001C** | 有效载荷振动与声学试验准则 | 领域细分 | 环境适应性与试验验证 / 结构与机构 | Rev.C (现行) | L1公开 | [官方源](https://standards.nasa.gov/standard/NASA/NASA-STD-7001) |
| `STD-NASA-0007` | **NASA-STD-7009B** | 模型与仿真标准 | 领域细分 | 总体SE与项目管理 / 环境适应性与试验验证 | Rev.B (现行) | L1公开 | [官方源](https://standards.nasa.gov/all-standards) |
| `STD-NASA-0008` | **NASA-STD-5001B** | 航天硬件结构设计与试验安全系数 | 通用基础 | 结构与机构 | Rev.B w/Change 3 (现行) | L1公开 | [官方源](https://standards.nasa.gov/standard/NASA/NASA-STD-5001) |
| `STD-NASA-0009` | **NASA-STD-5002B** | 航天器与有效载荷载荷分析标准 | 领域细分 | 结构与机构 | Rev.B (现行) | L1公开 | [官方源](https://standards.nasa.gov/standard/NASA/NASA-STD-5002) |
| `STD-NASA-0010` | **NASA-STD-5017B** | 航天机构设计与研制要求 | 领域细分 | 结构与机构 | Rev.B (现行) | L1公开 | [官方源](https://standards.nasa.gov/all-standards) |
| `STD-NASA-0011` | **NASA-STD-5019A** | 航天硬件断裂控制要求 | 领域细分 | 结构与机构 / 质量与六性（RAMS） | Rev.A w/Change 4 (现行) | L1公开 | [官方源](https://standards.nasa.gov/standard/NASA/NASA-STD-5019) |
| `STD-NASA-0012` | **NASA-STD-5005D** | 地面支持设备（GSE）设计与制造标准 | 领域细分 | 地面支持与运控 / 结构与机构 | Rev.D w/Change 2 (现行) | L1公开 | [官方源](https://standards.nasa.gov/standard/NASA/NASA-STD-5005) |
| `STD-NASA-0013` | **NASA-STD-6016C** | 航天器标准材料与工艺要求 | 通用基础 | 元器件与材料工艺 | Rev.C w/Change 2 (现行) | L1公开 | [官方源](https://standards.nasa.gov/standard/NASA/NASA-STD-6016) |
| `STD-NASA-0014` | **NASA-STD-4003A** | 航天器与飞行设备电搭接标准 | 通用基础 | 电磁兼容（EMC/ESD） / 供配电与电装 | Rev.A w/Change 1 (Revalidated 2026) (现行) | L1公开 | [官方源](https://standards.nasa.gov/standard/NASA/NASA-STD-4003) |
| `STD-NASA-0015` | **NASA-HDBK-4002B** | 空间充放电效应缓解指南 | 领域细分 | 电磁兼容（EMC/ESD） / 环境适应性与试验验证 | Rev.B (现行) | L1公开 | [官方源](https://standards.nasa.gov/all-standards) |
| `STD-NASA-0016` | **NASA-STD-8729.1A** | 航天与支持系统可靠性与维修性（R&M）标准 | 通用基础 | 质量与六性（RAMS） | Rev.A (现行) | L1公开 | [官方源](https://standards.nasa.gov/standard/NASA/NASA-STD-87291) |
| `STD-NASA-0017` | **NASA-STD-8739.1B** | 电子装联高分子聚合物应用工艺标准 | 领域细分 | 元器件与材料工艺 / 供配电与电装 | Rev.B w/Change 2 (现行) | L1公开 | [官方源](https://standards.nasa.gov/standard/NASA/NASA-STD-87391) |
| `STD-NASA-0018` | **NASA-STD-8739.6B** | NASA 制造工艺与静电防护（ESD）实施要求 | 通用基础 | 元器件与材料工艺 / 电磁兼容（EMC/ESD） / 质量与六性（RAMS） | Rev.B (现行) | L1公开 | [官方源](https://standards.nasa.gov/all-standards) |
| `STD-NASA-0019` | **NASA-STD-8739.8B** | 软件保证与软件安全标准 | 领域细分 | 软件与FPGA / 质量与六性（RAMS） | Rev.B (现行) | L1公开 | [官方源](https://standards.nasa.gov/all-standards) |
| `STD-NASA-0020` | **NASA-STD-8719.14C** | 限制轨道碎片过程标准 | 通用基础 | 空间安全与碎片减缓 | Rev.C (现行) | L1公开 | [官方源](https://standards.nasa.gov/standard/NASA/NASA-STD-871914) |
| `STD-NASA-0021` | **NASA-STD-1006A** | 空间系统保护标准 | 领域细分 | 空间安全与碎片减缓 / 测控通信与总线协议 | Rev.A (现行) | L1公开 | [官方源](https://standards.nasa.gov/all-standards) |

### ESA-ECSS（24 项）

| 编号 | 标准号 | 中文名称 | 轨道 | 专业域 | 版本/状态 | 合规分级 | 官方入口 |
| :--- | :--- | :--- | :---: | :--- | :--- | :--- | :---: |
| `STD-ECSS-0001` | **ECSS-S-ST-00-01C Rev.1** | ECSS 空间系统术语表 | 通用基础 | 总体SE与项目管理 | Rev.1 (现行) | L1公开 | [官方源](https://ecss.nl/standards/active-standards/) |
| `STD-ECSS-0002` | **ECSS-M-ST-10C Rev.1** | 空间项目管理—项目规划与实施 | 通用基础 | 总体SE与项目管理 | Rev.1 (现行) | L1公开 | [官方源](https://ecss.nl/standards/active-standards/) |
| `STD-ECSS-0003` | **ECSS-M-ST-40C Rev.1** | 空间项目管理—技术状态与信息管理 | 通用基础 | 总体SE与项目管理 | Rev.1 (现行) | L1公开 | [官方源](https://ecss.nl/standard/ecss-m-st-40c-rev-1-configuration-and-information-management/) |
| `STD-ECSS-0004` | **ECSS-E-ST-10C Rev.1** | 空间工程—系统工程通用要求 | 通用基础 | 总体SE与项目管理 | Rev.1 (现行) | L1公开 | [官方源](https://ecss.nl/standard/ecss-e-st-10c-rev-1-system-engineering-general-requirements-15-february-2017/) |
| `STD-ECSS-0005` | **ECSS-E-ST-10-02C Rev.1** | 空间工程—验证 | 通用基础 | 环境适应性与试验验证 / 总体SE与项目管理 | Rev.1 (现行) | L1公开 | [官方源](https://ecss.nl/standards/active-standards/engineering/) |
| `STD-ECSS-0006` | **ECSS-E-ST-10-03C Rev.1** | 空间工程—试验 | 通用基础 | 环境适应性与试验验证 | Rev.1 (现行) | L1公开 | [官方源](https://ecss.nl/standards/active-standards/engineering/) |
| `STD-ECSS-0007` | **ECSS-E-ST-10-04C Rev.1** | 空间工程—空间环境 | 通用基础 | 环境适应性与试验验证 | Rev.1 (现行) | L1公开 | [官方源](https://ecss.nl/standards/active-standards/engineering/) |
| `STD-ECSS-0008` | **ECSS-E-ST-20C Rev.2** | 空间工程—电气与电子 | 通用基础 | 供配电与电装 / 电磁兼容（EMC/ESD） | Rev.2 (现行) | L1公开 | [官方源](https://ecss.nl/standard/ecss-e-st-20c-rev-2-electrical-and-electronic-8-april-2022/) |
| `STD-ECSS-0009` | **ECSS-E-ST-20-40C** | 空间工程—ASIC、FPGA 与 IP 核工程 | 领域细分 | 软件与FPGA / 元器件与材料工艺 | Issue C (现行) | L1公开 | [官方源](https://ecss.nl/list-of-published-ecss-standards-long/) |
| `STD-ECSS-0010` | **ECSS-E-ST-31C** | 空间工程—热控 | 领域细分 | 热控 | Issue C (现行) | L1公开 | [官方源](https://ecss.nl/standard/ecss-e-st-31c-thermal-control/) |
| `STD-ECSS-0011` | **ECSS-E-ST-32C Rev.1** | 空间工程—结构 | 领域细分 | 结构与机构 | Rev.1 (现行) | L1公开 | [官方源](https://ecss.nl/standards/active-standards/engineering/) |
| `STD-ECSS-0012` | **ECSS-E-ST-33-01C Rev.2** | 空间工程—机构 | 领域细分 | 结构与机构 | Rev.2 (现行) | L1公开 | [官方源](https://ecss.nl/list-of-published-ecss-standards-long/) |
| `STD-ECSS-0013` | **ECSS-E-ST-40C** | 空间工程—软件 | 领域细分 | 软件与FPGA | Issue C (含最新修订) (现行) | L1公开 | [官方源](https://ecss.nl/list-of-published-ecss-standards-long/) |
| `STD-ECSS-0014` | **ECSS-E-ST-50-12C Rev.1** | 空间工程—SpaceWire 链路、节点、路由器与网络 | 领域细分 | 测控通信与总线协议 | Rev.1 (现行) | L1公开 | [官方源](https://ecss.nl/standards/active-standards/) |
| `STD-ECSS-0015` | **ECSS-E-ST-50-11C** | 空间工程—SpaceFibre 超高速串行链路 | 领域细分 | 测控通信与总线协议 | Issue C (现行) | L1公开 | [官方源](https://ecss.nl/standards/active-standards/) |
| `STD-ECSS-0016` | **ECSS-E-ST-70-41C** | 空间工程—遥测与遥控包利用标准（PUS） | 领域细分 | 测控通信与总线协议 / 地面支持与运控 / 软件与FPGA | Issue C (现行) | L1公开 | [官方源](https://ecss.nl/standards/active-standards/) |
| `STD-ECSS-0017` | **ECSS-E-ST-80C** | 空间工程—空间系统全生命周期安全 | 领域细分 | 空间安全与碎片减缓 / 测控通信与总线协议 | Issue C (现行) | L1公开 | [官方源](https://ecss.nl/list-of-published-ecss-standards-long/) |
| `STD-ECSS-0018` | **ECSS-Q-ST-10C Rev.1** | 空间产品保证—产品保证管理 | 通用基础 | 质量与六性（RAMS） | Rev.1 (现行) | L1公开 | [官方源](https://ecss.nl/standards/active-standards/) |
| `STD-ECSS-0019` | **ECSS-Q-ST-20C Rev.2** | 空间产品保证—质量保证 | 通用基础 | 质量与六性（RAMS） | Rev.2 (现行) | L1公开 | [官方源](https://ecss.nl/standard/ecss-q-st-20c-rev-2-quality-assurance-1-february-2018/) |
| `STD-ECSS-0020` | **ECSS-Q-ST-30C Rev.1** | 空间产品保证—可信性（可靠性/可用性/维修性） | 通用基础 | 质量与六性（RAMS） | Rev.1 (现行) | L1公开 | [官方源](https://ecss.nl/list-of-published-ecss-standards-long/) |
| `STD-ECSS-0021` | **ECSS-Q-ST-40C Rev.1** | 空间产品保证—安全性 | 通用基础 | 质量与六性（RAMS） | Rev.1 (现行) | L1公开 | [官方源](https://ecss.nl/list-of-published-ecss-standards-long/) |
| `STD-ECSS-0022` | **ECSS-Q-ST-60-13C** | 空间产品保证—商用（COTS）EEE 元器件宇航应用要求 | 领域细分 | 元器件与材料工艺 | Rev.2 (2025) (现行) | L1公开 | [官方源](https://ecss.nl/list-of-published-ecss-standards-long/) |
| `STD-ECSS-0023` | **ECSS-Q-ST-70-12C Rev.1** | 空间产品保证—印制电路板（PCB）设计规则 | 领域细分 | 元器件与材料工艺 / 供配电与电装 | Rev.1 (现行) | L1公开 | [官方源](https://ecss.nl/standard/ecss-q-st-70-12c-rev-1-design-rules-for-printed-circuit-boards-30-april-2025/) |
| `STD-ECSS-0024` | **ECSS-Q-ST-80C** | 空间产品保证—软件产品保证 | 领域细分 | 软件与FPGA / 质量与六性（RAMS） | Issue C (含最新修订) (现行) | L1公开 | [官方源](https://ecss.nl/list-of-published-ecss-standards-long/) |

### CCSDS（8 项）

| 编号 | 标准号 | 中文名称 | 轨道 | 专业域 | 版本/状态 | 合规分级 | 官方入口 |
| :--- | :--- | :--- | :---: | :--- | :--- | :--- | :---: |
| `STD-CCSDS-0001` | **CCSDS 131.0-B-5** | 遥测（TM）同步与信道编码 | 领域细分 | 测控通信与总线协议 | Blue Book Issue 5 (现行) | L1公开 | [官方源](https://ccsds.org/publications/bluebooks/) |
| `STD-CCSDS-0002` | **CCSDS 131.3-B-2** | 基于 ETSI DVB-S2 标准的空间链路协议 | 领域细分 | 测控通信与总线协议 | Blue Book Issue 2 (现行) | L1公开 | [官方源](https://ccsds.org/publications/bluebooks/) |
| `STD-CCSDS-0003` | **CCSDS 132.0-B-3** | 遥测（TM）空间数据链路协议 | 通用基础 | 测控通信与总线协议 | Blue Book Issue 3 (现行) | L1公开 | [官方源](https://ccsds.org/publications/bluebooks/) |
| `STD-CCSDS-0004` | **CCSDS 133.0-B-2** | 空间包协议（SPP） | 通用基础 | 测控通信与总线协议 / 软件与FPGA | Blue Book Issue 2 (现行) | L1公开 | [官方源](https://ccsds.org/publications/bluebooks/) |
| `STD-CCSDS-0005` | **CCSDS 231.0-B-4** | 遥控（TC）同步与信道编码 | 领域细分 | 测控通信与总线协议 | Blue Book Issue 4 Cor.1 (2026-07) (现行) | L1公开 | [官方源](https://ccsds.org/publications/allpubs/) |
| `STD-CCSDS-0006` | **CCSDS 232.0-B-4** | 遥控（TC）空间数据链路协议 | 通用基础 | 测控通信与总线协议 | Blue Book Issue 4 (现行) | L1公开 | [官方源](https://ccsds.org/publications/allpubs/) |
| `STD-CCSDS-0007` | **CCSDS 732.0-B-4** | 高级在轨系统（AOS）空间数据链路协议 | 领域细分 | 测控通信与总线协议 | Blue Book Issue 4 (现行) | L1公开 | [官方源](https://ccsds.org/publications/bluebooks/) |
| `STD-CCSDS-0008` | **CCSDS 734.2-B-1** | CCSDS 束协议（Bundle Protocol / DTN）规范 | 领域细分 | 测控通信与总线协议 | Blue Book Issue 1 (现行) | L1公开 | [官方源](https://ccsds.org/publications/bluebooks/) |

### ISO-TC20（3 项）

| 编号 | 标准号 | 中文名称 | 轨道 | 专业域 | 版本/状态 | 合规分级 | 官方入口 |
| :--- | :--- | :--- | :---: | :--- | :--- | :--- | :---: |
| `STD-ISO-0001` | **ISO 24113:2023** | 空间系统—空间碎片减缓要求 | 通用基础 | 空间安全与碎片减缓 | 4th Edition (2023) (现行) | L2索引 | [官方源](https://committee.iso.org/committee/46614.html?view=catalogue&angularParam=p/0/u/1/w/0/d/0) |
| `STD-ISO-0002` | **ISO 14300-1:2023** | 空间系统—项目管理 | 通用基础 | 总体SE与项目管理 | 2023版 (现行) | L2索引 | [官方源](https://committee.iso.org/committee/46614.html?view=catalogue&angularParam=p/0/u/1/w/0/d/0) |
| `STD-ISO-0003` | **ISO 16290** | 空间系统—技术成熟度等级（TRL）定义与评估准则 | 通用基础 | 总体SE与项目管理 | 2013版 (现行) | L2索引 | [官方源](https://ecss.nl/standards/active-standards/engineering/) |
