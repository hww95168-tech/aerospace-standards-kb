"""轻量 YAML 加载器：优先使用 PyYAML；若运行环境未安装第三方库，则回退至内置零依赖解析器。"""

from __future__ import annotations

import ast
from pathlib import Path
from typing import Any


def _strip_comment(line: str) -> str:
    in_single = False
    in_double = False
    escaped = False
    for idx, ch in enumerate(line):
        if escaped:
            escaped = False
            continue
        if ch == "\\" and in_double:
            escaped = True
            continue
        if ch == "'" and not in_double:
            in_single = not in_single
        elif ch == '"' and not in_single:
            in_double = not in_double
        elif ch == "#" and not in_single and not in_double:
            if idx == 0 or line[idx - 1].isspace():
                return line[:idx].rstrip()
    return line.rstrip()


def _parse_scalar(raw: str) -> Any:
    val = raw.strip()
    if val == "[]":
        return []
    if val == "{}":
        return {}
    if val in ("null", "Null", "NULL", "~", ""):
        return ""
    if val in ("true", "True"):
        return True
    if val in ("false", "False"):
        return False
    if (val.startswith('"') and val.endswith('"')) or (
        val.startswith("'") and val.endswith("'")
    ):
        try:
            return ast.literal_eval(val)
        except Exception:
            return val[1:-1]
    return val


def _fallback_load(text: str) -> dict[str, Any]:
    lines: list[tuple[int, str]] = []
    for raw_line in text.splitlines():
        cleaned = _strip_comment(raw_line)
        if not cleaned.strip():
            continue
        indent = len(cleaned) - len(cleaned.lstrip(" "))
        lines.append((indent, cleaned.strip()))

    def parse_block(idx: int, min_indent: int) -> tuple[Any, int]:
        if idx >= len(lines):
            return {}, idx
        first_indent, first_content = lines[idx]
        if first_content.startswith("- "):
            result_list: list[Any] = []
            while idx < len(lines):
                ind, content = lines[idx]
                if ind < first_indent:
                    break
                if ind != first_indent or not content.startswith("- "):
                    break
                item_text = content[2:].strip()
                if ":" in item_text and not (
                    item_text.startswith('"') or item_text.startswith("'")
                ):
                    key, _, rest = item_text.partition(":")
                    item_dict: dict[str, Any] = {}
                    key = key.strip()
                    rest = rest.strip()
                    idx += 1
                    if rest:
                        item_dict[key] = _parse_scalar(rest)
                    elif idx < len(lines) and lines[idx][0] > ind:
                        child, idx = parse_block(idx, ind + 1)
                        item_dict[key] = child
                    else:
                        item_dict[key] = ""
                    # Continue reading sibling keys inside this list item mapping
                    while idx < len(lines) and lines[idx][0] > ind:
                        sub_ind, sub_content = lines[idx]
                        if ":" not in sub_content:
                            break
                        sk, _, sr = sub_content.partition(":")
                        sk = sk.strip()
                        sr = sr.strip()
                        idx += 1
                        if sr:
                            item_dict[sk] = _parse_scalar(sr)
                        elif idx < len(lines) and lines[idx][0] > sub_ind:
                            child, idx = parse_block(idx, sub_ind + 1)
                            item_dict[sk] = child
                        else:
                            item_dict[sk] = ""
                    result_list.append(item_dict)
                else:
                    result_list.append(_parse_scalar(item_text))
                    idx += 1
            return result_list, idx
        else:
            result_dict: dict[str, Any] = {}
            while idx < len(lines):
                ind, content = lines[idx]
                if ind < min_indent:
                    break
                if ":" not in content:
                    break
                key, _, rest = content.partition(":")
                key = key.strip()
                rest = rest.strip()
                idx += 1
                if rest:
                    result_dict[key] = _parse_scalar(rest)
                elif idx < len(lines) and lines[idx][0] > ind:
                    child, idx = parse_block(idx, ind + 1)
                    result_dict[key] = child
                else:
                    result_dict[key] = ""
            return result_dict, idx

    parsed, _ = parse_block(0, 0)
    if not isinstance(parsed, dict):
        raise ValueError("YAML 顶层结构必须为映射对象。")
    return parsed


def load_yaml_file(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    try:
        import yaml  # type: ignore

        data = yaml.safe_load(text)
        if not isinstance(data, dict):
            raise ValueError(f"{path} 顶层结构必须为 YAML 映射。")
        return data
    except ImportError:
        return _fallback_load(text)
