#!/usr/bin/env python3
"""将 data/exports/standards_catalog.json 注入交互式检索看板模板，生成独立单文件 HTML。

用法：
  python3 scripts/build_explorer.py
  python3 scripts/build_explorer.py --extra-artifact /path/to/artifact.html
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
TEMPLATE_PATH = ROOT_DIR / "scripts" / "explorer_template.html"
JSON_PATH = ROOT_DIR / "data" / "exports" / "standards_catalog.json"
REPO_OUT_PATH = ROOT_DIR / "docs" / "explorer.html"

MARKER = "/*__STANDARDS_DATA__*/[]/*__END_STANDARDS_DATA__*/"

# 仅注入到离线独立版 docs/explorer.html（工程师本地浏览器直接双击打开时的明暗主题变量）
STANDALONE_THEME_CSS = """  <style id="standalone-theme">
    :root {
      --background: #f8fafc;
      --content: #ffffff;
      --card: #ffffff;
      --sidebar: #f1f5f9;
      --border: #e2e8f0;
      --card-border: #e2e8f0;
      --foreground: #0f172a;
      --muted-foreground: #475569;
      --placeholder: #94a3b8;
      --code-foreground: #1e293b;
      --primary: #0f4c81;
      --primary-foreground: #ffffff;
      --secondary: #e2e8f0;
      --secondary-foreground: #0f172a;
      --link: #0369a1;
      --success: #15803d;
      --warning: #b45309;
      --error: #b91c1c;
      --chart-1: #0f4c81;
      --chart-2: #0284c7;
      --chart-3: #0d9488;
      --chart-4: #475569;
      --chart-5: #d97706;
      --chart-6: #2563eb;
    }
    @media (prefers-color-scheme: dark) {
      :root {
        --background: #0b1120;
        --content: #0f172a;
        --card: #111827;
        --sidebar: #0f172a;
        --border: #1e293b;
        --card-border: #1f2937;
        --foreground: #f1f5f9;
        --muted-foreground: #94a3b8;
        --placeholder: #64748b;
        --code-foreground: #e2e8f0;
        --primary: #38bdf8;
        --primary-foreground: #082f49;
        --secondary: #1e293b;
        --secondary-foreground: #e2e8f0;
        --link: #38bdf8;
        --success: #4ade80;
        --warning: #fbbf24;
        --error: #f87171;
        --chart-1: #38bdf8;
        --chart-2: #60a5fa;
        --chart-3: #2dd4bf;
        --chart-4: #94a3b8;
        --chart-5: #fbbf24;
        --chart-6: #818cf8;
      }
    }
  </style>
"""


def build_html(template_html: str, standards: list[dict], standalone_theme: bool) -> str:
    if MARKER not in template_html:
        raise ValueError(f"模板缺少数据占位符 {MARKER}")
    payload = json.dumps(standards, ensure_ascii=False, separators=(",", ":")).replace(
        "</", "<\\/"
    )
    rendered = template_html.replace(MARKER, payload, 1)
    if standalone_theme:
        rendered = rendered.replace("  <style>", STANDALONE_THEME_CSS + "  <style>", 1)
    return rendered


def main() -> int:
    parser = argparse.ArgumentParser(description="生成航天标准知识库交互式检索看板")
    parser.add_argument(
        "--extra-artifact",
        type=Path,
        default=None,
        help="可选：同步注入数据到指定 Artifact HTML（不注入本地 :root 覆盖）",
    )
    args = parser.parse_args()

    template_html = TEMPLATE_PATH.read_text(encoding="utf-8")
    data = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    standards = data.get("standards", [])
    if not standards:
        raise ValueError("standards_catalog.json 中未找到 standards 数据。")

    # 1. 生成仓库内独立离线版 docs/explorer.html
    REPO_OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPO_OUT_PATH.write_text(
        build_html(template_html, standards, standalone_theme=True), encoding="utf-8"
    )
    print(f"已生成仓库交互看板：{REPO_OUT_PATH}（共注入 {len(standards)} 项标准）")

    # 2. 若指定 Artifact 路径，注入纯语义主题版
    if args.extra_artifact:
        args.extra_artifact.write_text(
            build_html(template_html, standards, standalone_theme=False), encoding="utf-8"
        )
        print(f"已同步更新 Artifact：{args.extra_artifact}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
