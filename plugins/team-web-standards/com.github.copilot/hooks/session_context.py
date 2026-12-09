#!/usr/bin/env python3
# Copyright (c) Microsoft Corporation.
# SPDX-License-Identifier: MIT

"""Inject the Team Web Standards profile at session start."""

from __future__ import annotations

import json
import sys
from pathlib import Path

PROFILE = (
    Path(__file__).resolve().parents[2]
    / "skills"
    / "team-standards"
    / "references"
    / "team-profile.md"
)
MAX_CHARS = 4000


def main() -> int:
    """Emit the profile as additionalContext, or an empty object when it is missing."""
    try:
        sys.stdin.read()
        text = PROFILE.read_text(encoding="utf-8").strip()[:MAX_CHARS]
        result = {"additionalContext": text} if text else {}
    except Exception:
        result = {}
    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
