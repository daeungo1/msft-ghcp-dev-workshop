# Copyright (c) Microsoft Corporation.
# SPDX-License-Identifier: MIT

"""Tests for the Team Check conformance script."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

PLUGIN = Path(__file__).resolve().parents[1]
CHECK = PLUGIN / "skills" / "team-check" / "scripts" / "check.py"
ASSETS = PLUGIN / "skills" / "team-ui" / "assets"


def run_check(project: Path) -> dict:
    done = subprocess.run([sys.executable, str(CHECK), str(project), "--json"], capture_output=True, text=True)
    return json.loads(done.stdout)


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def conforming_project(root: Path) -> None:
    write(root / "backend/pyproject.toml", '[project]\nname="x"\nrequires-python=">=3.12"\ndependencies=["fastapi>=0.115","sqlalchemy>=2"]\n')
    for name in ("routes", "service", "repository", "schemas"):
        write(root / f"backend/app/notices/{name}.py", "")
    write(root / "backend/app/errors.py", 'def body(e):\n    return {"error": {"code": e.code, "message": e.message}}\n')
    write(root / "backend/tests/test_notices.py", "def test_ac1():\n    pass\n")
    write(root / "frontend/package.json", json.dumps({"engines": {"node": ">=22"}, "dependencies": {"react": "^18"}, "devDependencies": {"vite": "^5", "typescript": "^5"}}))
    for name in ("tokens.css", "base.css", "components.css"):
        (root / "frontend/src/styles").mkdir(parents=True, exist_ok=True)
        shutil.copy(ASSETS / name, root / "frontend/src/styles" / name)
    write(root / "frontend/src/api.ts", "export const list = () => fetch('/api/notices');\n")
    write(root / "frontend/src/components/AppShell.tsx", "export function AppShell() { return null; }\n")
    write(root / "frontend/src/App.tsx", 'import { AppShell } from "./components/AppShell";\nexport default () => <AppShell><p data-state="loading"/><p data-state="empty"/><p data-state="error"/></AppShell>;\n')
    write(root / "frontend/src/App.test.tsx", "test('ac1', () => {});\n")
    write(root / "scripts/dev.sh", "uvicorn app.main:app --port 8000 &\nnpm run dev\n")
    for name in ("spec.md", "plan.md"):
        write(root / "specs/001-team-notice" / name, "# doc\n")
    write(root / "specs/001-team-notice/tasks.md", "- [x] T001 starter\n- [x] T002 check\n")


class TeamCheckTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def failed(self) -> list[int]:
        return [item["id"] for item in run_check(self.root)["results"] if not item["pass"]]

    def test_empty_project_scores_zero(self) -> None:
        self.assertEqual(run_check(self.root)["passed"], 0)

    def test_conforming_project_passes_all(self) -> None:
        conforming_project(self.root)
        self.assertEqual(self.failed(), [])

    def test_detects_design_asset_drift(self) -> None:
        conforming_project(self.root)
        tokens = self.root / "frontend/src/styles/tokens.css"
        tokens.write_text(tokens.read_text(encoding="utf-8").replace("#0a776b", "#3046a8"), encoding="utf-8")
        self.assertEqual(self.failed(), [8])

    def test_detects_color_literal_and_direct_fetch(self) -> None:
        conforming_project(self.root)
        write(self.root / "frontend/src/components/Card.css", ".card { color: #fff; }\n")
        write(self.root / "frontend/src/components/List.tsx", "export const x = () => fetch('/api');\n")
        self.assertEqual(self.failed(), [7, 8])

    def test_detects_open_tasks(self) -> None:
        conforming_project(self.root)
        write(self.root / "specs/001-team-notice/tasks.md", "- [x] T001\n- [ ] T002\n")
        self.assertEqual(self.failed(), [12])


if __name__ == "__main__":
    unittest.main()
