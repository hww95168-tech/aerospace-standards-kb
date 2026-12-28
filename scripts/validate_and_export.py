#!/usr/bin/env python3
"""航天产品规范与技术标准云端知识库 — 自动化校验与多格式导出脚本

功能：
1. 校验 data/standards_catalog.yaml 是否严格符合 schema/taxonomy.yaml 枚举字典；
2. 强制拦截 L3 涉密/出口管制条目与非法 URL（合规硬红线）；
3. 校验 kb_id / doc_number 唯一性、日期格式、必填字段与 cross_ref_ids 引用完整性；
4. 自动生成可直接导入 Notion / 飞书多维表格 / NotebookLM / RAG 的三份导出物：
   - data/exports/standards_catalog.csv  (UTF-8 BOM)
   - data/exports/standards_catalog.json
   - data/exports/CATALOG_SUMMARY.md
"""

from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

from yaml_loader import load_yaml_file

ROOT_DIR = Path(__file__).resolve().parent.parent
TAXONOMY_PATH = ROOT_DIR / "schema" / "taxonomy.yaml"
CATALOG_PATH = ROOT_DIR / "data" / "standards_catalog.yaml"
EXPORT_DIR = ROOT_DIR / "data" / "exports"

REQUIRED_FIELDS = [
    "kb_id",
    "doc_number",
    "title_zh",
    "title_en",
    "agency_system",
    "doc_type",
    "scope_track",
    "disciplines",
    "product_levels",
    "revision",
    "release_date",
    "lifecycle_status",
    "supersedes_ref",
    "compliance_level",
    "storage_mode",
    "source_url",
    "scope_summary",
    "cross_ref_ids",
    "priority_tier",
    "verified_status",
    "verified_by",
    "last_checked_at",
]

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
URL_RE = re.compile(r"^https?://\S+$")

# 中国航天主视角展示排序权重
AGENCY_ORDER = [
    "CN-GJB",
    "CN-QJ",
    "CN-GB",
    "CN-TSTD",
    "NASA-NODIS",
    "NASA-Center",
    "NASA-NTSS",
    "US-MIL-IPC",
    "ESA-ECSS",
    "ESA-ESCC",
    "CCSDS",
    "ISO-TC20",
]


def load_yaml(path: Path) -> dict[str, Any]:
    return load_yaml_file(path)


def validate_catalog(
    taxonomy: dict[str, Any], standards: list[dict[str, Any]]
) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    seen_kb_ids: set[str] = set()
    seen_doc_numbers: set[str] = set()
    all_kb_ids = {s.get("kb_id") for s in standards if isinstance(s, dict) and s.get("kb_id")}

    single_enum_checks = {
        "agency_system": set(taxonomy["agency_systems"]),
        "doc_type": set(taxonomy["doc_types"]),
        "scope_track": set(taxonomy["scope_tracks"]),
        "lifecycle_status": set(taxonomy["lifecycle_statuses"]),
        "compliance_level": set(taxonomy["compliance_levels"]),
        "storage_mode": set(taxonomy["storage_modes"]),
        "priority_tier": set(taxonomy["priority_tiers"]),
        "verified_status": set(taxonomy["verified_statuses"]),
    }
    multi_enum_checks = {
        "disciplines": set(taxonomy["disciplines"]),
        "product_levels": set(taxonomy["product_levels"]),
    }

    for idx, item in enumerate(standards, start=1):
        prefix = f"条目 #{idx} ({item.get('kb_id', 'UNKNOWN')})"

        # 1. 必填键校验
        for field in REQUIRED_FIELDS:
            if field not in item:
                errors.append(f"{prefix}: 缺少必填字段 `{field}`")

        kb_id = str(item.get("kb_id", "")).strip()
        doc_num = str(item.get("doc_number", "")).strip()

        if not kb_id:
            errors.append(f"{prefix}: `kb_id` 不能为空")
        elif kb_id in seen_kb_ids:
            errors.append(f"{prefix}: `kb_id` 重复 (`{kb_id}`)")
        seen_kb_ids.add(kb_id)

        if not doc_num:
            errors.append(f"{prefix}: `doc_number` 不能为空")
        elif doc_num in seen_doc_numbers:
            errors.append(f"{prefix}: `doc_number` 重复 (`{doc_num}`)")
        seen_doc_numbers.add(doc_num)

        # 2. 合规硬红线校验（严禁 L3 / 涉密字样误入）
        comp = str(item.get("compliance_level", ""))
        if "L3" in comp or "涉密" in comp or "ITAR" in comp.upper():
            errors.append(f"{prefix}: 触发合规红线！严禁向公网知识库录入 L3/涉密/ITAR 文档。")

        # 3. 单选枚举校验
        for field, allowed in single_enum_checks.items():
            val = item.get(field)
            if val not in allowed:
                errors.append(f"{prefix}: 字段 `{field}` 值 `{val}` 不在受控词表内")

        # 4. 多选枚举校验
        for field, allowed in multi_enum_checks.items():
            vals = item.get(field)
            if not isinstance(vals, list) or len(vals) == 0:
                errors.append(f"{prefix}: 字段 `{field}` 必须为非空列表")
            else:
                for v in vals:
                    if v not in allowed:
                        errors.append(f"{prefix}: 字段 `{field}` 包含非法枚举 `{v}`")

        # 5. 日期与 URL 格式校验
        for dfield in ("release_date", "last_checked_at"):
            dval = str(item.get(dfield, ""))
            if not DATE_RE.match(dval):
                errors.append(f"{prefix}: 字段 `{dfield}` 日期格式须为 YYYY-MM-DD，当前为 `{dval}`")

        url = str(item.get("source_url", "")).strip()
        if not URL_RE.match(url):
            errors.append(f"{prefix}: `source_url` 非法 (`{url}`)")

        # 6. QA-01 核验状态校验
        if item.get("verified_status") == "已核验" and not str(item.get("verified_by", "")).strip():
            errors.append(f"{prefix}: 状态为`已核验`时必须填写 `verified_by`")

        # 7. 跨体系引用完整性校验
        refs = item.get("cross_ref_ids", [])
        if not isinstance(refs, list):
            errors.append(f"{prefix}: `cross_ref_ids` 必须为列表")
        else:
            for ref in refs:
                if ref == kb_id:
                    warnings.append(f"{prefix}: `cross_ref_ids` 包含自引用 `{ref}`")
                elif ref not in all_kb_ids:
                    errors.append(f"{prefix}: `cross_ref_ids` 引用了不存在的 `kb_id`: `{ref}`")

        # 8. L2 合规形态一致性检查
        if comp == "L2-付费或受限仅存索引" and item.get("storage_mode") != "仅公开元数据与摘要":
            warnings.append(f"{prefix}: L2 标准建议将 `storage_mode` 设为 `仅公开元数据与摘要`")

    return errors, warnings


def export_csv(standards: list[dict[str, Any]], out_path: Path) -> None:
    fieldnames = [
        "kb_id",
        "doc_number",
        "title_zh",
        "title_en",
        "agency_system",
        "doc_type",
        "scope_track",
        "disciplines",
        "product_levels",
        "revision",
        "release_date",
        "lifecycle_status",
        "supersedes_ref",
        "compliance_level",
        "storage_mode",
        "source_url",
        "scope_summary",
        "cross_ref_ids",
        "priority_tier",
        "verified_status",
        "verified_by",
        "last_checked_at",
        "remarks",
    ]
    with out_path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for s in standards:
            row = {}
            for k in fieldnames:
                v = s.get(k, "")
                if isinstance(v, list):
                    row[k] = "; ".join(str(x) for x in v)
                else:
                    row[k] = "" if v is None else str(v)
            writer.writerow(row)


def export_json(standards: list[dict[str, Any]], out_path: Path) -> None:
    payload = {
        "schema_version": "1.0.0",
        "primary_perspective": "China-First",
        "total_count": len(standards),
        "standards": standards,
    }
    with out_path.open("w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)


def export_markdown_summary(standards: list[dict[str, Any]], out_path: Path) -> None:
    agency_counts = Counter(s["agency_system"] for s in standards)
    track_counts = Counter(s["scope_track"] for s in standards)
    comp_counts = Counter(s["compliance_level"] for s in standards)
    disc_counts = Counter(d for s in standards for d in s["disciplines"])

    lines: list[str] = [
        "# 航天产品规范、协议与技术标准总览（自动生成）",
        "",
        "> 本文件由 `scripts/validate_and_export.py` 自动从 `data/standards_catalog.yaml` 生成，**请勿手动修改**。",
        f"> 当前收录已核验公网公开标准总数：**{len(standards)} 项**（中国航天主视角排序）。",
        "",
        "## 1. 统计概览",
        "",
        "### 按机构与标准体系分布",
        "| 机构/标准体系 | 收录数量 |",
        "| :--- | :---: |",
    ]
    for agency in AGENCY_ORDER:
        if agency_counts.get(agency, 0) > 0:
            lines.append(f"| `{agency}` | {agency_counts[agency]} |")

    lines.extend(
        [
            "",
            "### 按“先通用、再细分”轨道分布",
            "| 轨道分类 | 数量 |",
            "| :--- | :---: |",
        ]
    )
    for k, v in track_counts.items():
        lines.append(f"| `{k}` | {v} |")

    lines.extend(
        [
            "",
            "### 按合规分级分布",
            "| 合规分级 | 数量 |",
            "| :--- | :---: |",
        ]
    )
    for k, v in comp_counts.items():
        lines.append(f"| `{k}` | {v} |")

    lines.extend(
        [
            "",
            "### 按航天专业域覆盖频次（支持多标签）",
            "| 专业域 | 覆盖标准数 |",
            "| :--- | :---: |",
        ]
    )
    for k, v in disc_counts.most_common():
        lines.append(f"| {k} | {v} |")

    lines.extend(["", "---", "", "## 2. 完整标准目录（按中国主视角分组）", ""])

    for agency in AGENCY_ORDER:
        group = [s for s in standards if s["agency_system"] == agency]
        if not group:
            continue
        lines.append(f"### {agency}（{len(group)} 项）")
        lines.append("")
        lines.append(
            "| 编号 | 标准号 | 中文名称 | 轨道 | 专业域 | 版本/状态 | 合规分级 | 官方入口 |"
        )
        lines.append("| :--- | :--- | :--- | :---: | :--- | :--- | :--- | :---: |")
        for s in group:
            discs = " / ".join(s["disciplines"])
            status = f"{s['revision']} ({s['lifecycle_status'].split()[0]})"
            comp_short = "L1公开" if s["compliance_level"].startswith("L1") else "L2索引"
            lines.append(
                f"| `{s['kb_id']}` | **{s['doc_number']}** | {s['title_zh']} | {s['scope_track']} | {discs} | {status} | {comp_short} | [官方源]({s['source_url']}) |"
            )
        lines.append("")

    with out_path.open("w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def main() -> int:
    taxonomy = load_yaml(TAXONOMY_PATH)
    catalog = load_yaml(CATALOG_PATH)
    standards = catalog.get("standards", [])
    if not isinstance(standards, list) or not standards:
        print("ERROR: `data/standards_catalog.yaml` 中未找到有效的 `standards` 列表。", file=sys.stderr)
        return 1

    errors, warnings = validate_catalog(taxonomy, standards)
    for w in warnings:
        print(f"[WARN] {w}")
    if errors:
        for e in errors:
            print(f"[ERROR] {e}", file=sys.stderr)
        print(f"\n校验失败：发现 {len(errors)} 个错误。", file=sys.stderr)
        return 1

    EXPORT_DIR.mkdir(parents=True, exist_ok=True)
    export_csv(standards, EXPORT_DIR / "standards_catalog.csv")
    export_json(standards, EXPORT_DIR / "standards_catalog.json")
    export_markdown_summary(standards, EXPORT_DIR / "CATALOG_SUMMARY.md")

    # 若交互式看板模板存在，则自动重建离线单文件看板 docs/explorer.html
    template_path = ROOT_DIR / "scripts" / "explorer_template.html"
    if template_path.exists():
        from build_explorer import REPO_OUT_PATH, build_html

        REPO_OUT_PATH.write_text(
            build_html(template_path.read_text(encoding="utf-8"), standards, standalone_theme=True),
            encoding="utf-8",
        )
        print(f"已同步更新交互看板：\n  - {REPO_OUT_PATH}")

    print(f"ALL CHECKS PASSED! 共校验并通过 {len(standards)} 项标准。")
    print(f"已导出：\n  - {EXPORT_DIR / 'standards_catalog.csv'}\n  - {EXPORT_DIR / 'standards_catalog.json'}\n  - {EXPORT_DIR / 'CATALOG_SUMMARY.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
