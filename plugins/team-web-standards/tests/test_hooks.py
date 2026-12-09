# Copyright (c) Microsoft Corporation.
# SPDX-License-Identifier: MIT

"""Tests for the Team Web Standards hook scripts."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

PLUGIN = Path(__file__).resolve().parents[1]
HOOKS = PLUGIN / "com.github.copilot" / "hooks"


def run_hook(script: str, event: dict) -> dict:
    done = subprocess.run(
        [sys.executable, str(HOOKS / script)],
        input=json.dumps(event),
        capture_output=True,
        text=True,
        check=True,
    )
    return json.loads(done.stdout)


def event(tool: str, args: dict, cwd: str) -> dict:
    # toolArgs는 host가 JSON 문자열로 전달합니다
    return {"toolName": tool, "toolArgs": json.dumps(args), "cwd": cwd}


class SessionContextTest(unittest.TestCase):
    def test_injects_team_profile(self) -> None:
        result = run_hook("session_context.py", {})
        self.assertIn("Team Web Standards Profile", result["additionalContext"])
        self.assertIn("5173", result["additionalContext"])


class PreToolGuardTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.cwd = self.tmp.name

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_denies_editing_tokens(self) -> None:
        result = run_hook("pre_tool_guard.py", event("edit", {"path": "frontend/src/styles/tokens.css"}, self.cwd))
        self.assertEqual(result["permissionDecision"], "deny")
        self.assertIn("team-ui", result["permissionDecisionReason"])

    def test_denies_editing_shared_stylesheets(self) -> None:
        for name in ("base.css", "components.css"):
            result = run_hook("pre_tool_guard.py", event("edit", {"path": f"frontend/src/styles/{name}"}, self.cwd))
            self.assertEqual(result["permissionDecision"], "deny")

    def test_denies_editing_team_instructions(self) -> None:
        path = ".github/instructions/team-frontend.instructions.md"
        result = run_hook("pre_tool_guard.py", event("create", {"path": path}, self.cwd))
        self.assertEqual(result["permissionDecision"], "deny")

    def test_denies_destructive_command(self) -> None:
        result = run_hook("pre_tool_guard.py", event("bash", {"command": "rm -rf backend"}, self.cwd))
        self.assertEqual(result["permissionDecision"], "deny")

    def test_allows_copying_tokens_with_shell(self) -> None:
        command = "cp skills/team-ui/assets/tokens.css frontend/src/styles/tokens.css"
        self.assertEqual(run_hook("pre_tool_guard.py", event("bash", {"command": command}, self.cwd)), {})

    def test_allows_normal_edit(self) -> None:
        result = run_hook("pre_tool_guard.py", event("edit", {"path": "frontend/src/components/NoticeList.tsx"}, self.cwd))
        self.assertEqual(result, {})


class PostEditCheckTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def write(self, relative: str, text: str) -> dict:
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return run_hook("post_edit_check.py", event("edit", {"path": relative}, str(self.root)))

    def test_flags_color_literal(self) -> None:
        result = self.write("frontend/src/components/Card.css", ".card { color: #2563eb; }")
        self.assertIn("tokens.css", result["additionalContext"])

    def test_flags_direct_fetch_and_any(self) -> None:
        result = self.write("frontend/src/components/List.tsx", "const x: any = await fetch('/api/notices');")
        self.assertIn("api.ts", result["additionalContext"])
        self.assertIn("any", result["additionalContext"])

    def test_flags_http_exception(self) -> None:
        result = self.write("backend/app/notices/routes.py", "raise HTTPException(status_code=400)")
        self.assertIn("app.errors", result["additionalContext"])

    def test_passes_conforming_files(self) -> None:
        self.assertEqual(self.write("frontend/src/components/Card.css", ".card { color: var(--color-brand); }"), {})
        self.assertEqual(self.write("frontend/src/api.ts", "export const list = () => fetch('/api/notices');"), {})
        self.assertEqual(self.write("frontend/src/styles/tokens.css", ":root { --color-brand: #0a776b; }"), {})

    def test_ignores_non_edit_tools(self) -> None:
        self.assertEqual(run_hook("post_edit_check.py", event("bash", {"command": "ls"}, str(self.root))), {})


if __name__ == "__main__":
    unittest.main()
