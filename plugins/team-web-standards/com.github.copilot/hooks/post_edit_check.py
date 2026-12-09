#!/usr/bin/env python3
# Copyright (c) Microsoft Corporation.
# SPDX-License-Identifier: MIT

"""Check a just-edited file against the fast Team Web Standards rules."""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path
from typing import Any

EDIT_TOOLS = {
    "edit",
    "create",
    "write",
    "write_file",
    "edit_file",
    "str_replace",
    "str_replace_editor",
    "multi_edit",
    "replace_in_file",
    "apply_patch",
}
HEX_COLOR = re.compile(r"#(?:[0-9a-fA-F]{3,4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})\b")
COLOR_FUNC = re.compile(r"\b(?:rgb|rgba|hsl|hsla)\(")
INLINE_COLOR = re.compile(r"style=\{\{[^}]*\b(?:color|background|backgroundColor|borderColor)\s*:\s*[\"'](?!var\()")
MAX_BYTES = 400_000


def as_dict(value: object) -> dict[str, Any]:
    """Normalize tool arguments, which arrive as a JSON string, to a dictionary."""
    if isinstance(value, str):
        try:
            value = json.loads(value)
        except ValueError:
            return {}
    return value if isinstance(value, dict) else {}


def edited_paths(args: dict[str, Any]) -> list[str]:
    """Extract edited paths from direct arguments and patch bodies."""
    paths = [
        str(args[key])
        for key in ("path", "file_path", "filePath", "file")
        if args.get(key)
    ]
    for text in args.values():
        if isinstance(text, str):
            paths.extend(
                re.findall(r"^\*\*\* (?:Update|Add) File: (.+)$", text, re.MULTILINE)
            )
    return paths


def check_file(relative: str, text: str) -> list[str]:
    """Return rule violations for one project file."""
    problems: list[str] = []
    is_test = ".test." in relative or relative.endswith("test-setup.ts")

    if relative.startswith("frontend/src/") and relative.endswith((".css", ".ts", ".tsx")):
        if not relative.endswith("styles/tokens.css"):
            if HEX_COLOR.search(text) or COLOR_FUNC.search(text) or INLINE_COLOR.search(text):
                problems.append(
                    f"{relative}: 색상 값을 직접 쓰지 않습니다. "
                    "frontend/src/styles/tokens.css의 변수를 var(--...)로 사용하세요."
                )
        if (
            relative.endswith((".ts", ".tsx"))
            and not relative.endswith("src/api.ts")
            and not is_test
            and re.search(r"\bfetch\(", text)
        ):
            problems.append(
                f"{relative}: component에서 fetch를 직접 호출하지 않습니다. "
                "frontend/src/api.ts에 함수를 추가해 사용하세요."
            )
        if relative.endswith((".ts", ".tsx")) and re.search(r":\s*any\b|\bas any\b", text):
            problems.append(f"{relative}: TypeScript any를 사용하지 않습니다.")

    if relative.startswith("backend/app/") and relative.endswith(".py"):
        if not relative.endswith("app/errors.py") and re.search(r"\bHTTPException\(", text):
            problems.append(
                f"{relative}: HTTPException을 직접 던지지 않습니다. app.errors의 예외를 사용하세요."
            )
    return problems


def run(event: dict[str, Any]) -> dict[str, str]:
    """Check edited files and return additional context when rules are broken."""
    if str(event.get("toolName", "")).lower() not in EDIT_TOOLS:
        return {}
    root = Path(str(event.get("cwd") or os.getcwd())).resolve()
    problems: list[str] = []
    for raw_path in edited_paths(as_dict(event.get("toolArgs"))):
        candidate = Path(raw_path)
        absolute = (candidate if candidate.is_absolute() else root / candidate).resolve()
        try:
            relative = absolute.relative_to(root).as_posix()
        except ValueError:
            continue
        if not absolute.is_file() or absolute.stat().st_size > MAX_BYTES:
            continue
        problems.extend(check_file(relative, absolute.read_text(encoding="utf-8", errors="replace")))
    if not problems:
        return {}
    return {
        "additionalContext": "Team Web Standards 위반입니다. 완료를 보고하기 전에 고치세요.\n"
        + "\n".join(f"- {item}" for item in problems)
    }


def main() -> int:
    """Read one hook event and emit one JSON object."""
    try:
        event = json.load(sys.stdin)
        result = run(event if isinstance(event, dict) else {})
    except Exception:
        result = {}
    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
