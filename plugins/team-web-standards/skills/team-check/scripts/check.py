#!/usr/bin/env python3
# Copyright (c) Microsoft Corporation.
# SPDX-License-Identifier: MIT

"""Team Web Standards conformance check.

Usage: python3 check.py [project_dir] [--run-tests] [--json]
Exit code 0 when all 12 items pass, 1 otherwise.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path
from typing import Callable

Result = tuple[bool, str]
SKIP_DIRS = {"node_modules", ".venv", "dist", "build", "__pycache__", ".git"}
HEX_COLOR = re.compile(r"#(?:[0-9a-fA-F]{3,4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})\b")
COLOR_FUNC = re.compile(r"\b(?:rgb|rgba|hsl|hsla)\(")
UI_ASSETS = Path(__file__).resolve().parents[2] / "team-ui" / "assets"
STYLE_FILES = ("tokens.css", "base.css", "components.css")


def read(path: Path) -> str:
    """Read a text file, returning an empty string when it is missing."""
    try:
        return path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def walk(base: Path, suffixes: tuple[str, ...]) -> list[Path]:
    """List files under base with the given suffixes, skipping vendored folders."""
    if not base.is_dir():
        return []
    return sorted(
        path
        for path in base.rglob("*")
        if path.is_file()
        and path.suffix in suffixes
        and not SKIP_DIRS.intersection(path.relative_to(base).parts)
    )


def package_json(root: Path) -> dict:
    """Load frontend/package.json, returning an empty dict when unusable."""
    try:
        data = json.loads(read(root / "frontend" / "package.json"))
    except ValueError:
        return {}
    return data if isinstance(data, dict) else {}


def pyproject(root: Path) -> dict:
    """Load backend/pyproject.toml, returning an empty dict when unusable."""
    try:
        return tomllib.loads(read(root / "backend" / "pyproject.toml"))
    except tomllib.TOMLDecodeError:
        return {}


def is_test_file(path: Path) -> bool:
    return ".test." in path.name or path.name == "test-setup.ts"


def c01_frontend_stack(root: Path) -> Result:
    pkg = package_json(root)
    deps = {**pkg.get("dependencies", {}), **pkg.get("devDependencies", {})}
    missing = [name for name in ("react", "vite", "typescript") if name not in deps]
    if not pkg:
        return False, "frontend/package.json 이 없습니다"
    return (not missing, f"없는 의존성: {', '.join(missing)}" if missing else "")


def c02_backend_stack(root: Path) -> Result:
    project = pyproject(root).get("project", {})
    if not project:
        return False, "backend/pyproject.toml 이 없습니다"
    deps = " ".join(project.get("dependencies", [])).lower()
    missing = [name for name in ("fastapi", "sqlalchemy") if name not in deps]
    return (not missing, f"없는 의존성: {', '.join(missing)}" if missing else "")


def c03_runtime_floor(root: Path) -> Result:
    node = str(package_json(root).get("engines", {}).get("node", ""))
    python = str(pyproject(root).get("project", {}).get("requires-python", ""))
    problems = []
    if not re.search(r">=\s*(2[2-9]|[3-9]\d)", node):
        problems.append("package.json engines.node 가 >=22 가 아닙니다")
    if not re.search(r">=\s*3\.(1[2-9]|[2-9]\d)", python):
        problems.append("pyproject.toml requires-python 이 >=3.12 가 아닙니다")
    return not problems, "; ".join(problems)


def c04_structure(root: Path) -> Result:
    app = root / "backend" / "app"
    required = ("routes.py", "service.py", "repository.py", "schemas.py")
    domains = [
        d.name
        for d in (sorted(app.iterdir()) if app.is_dir() else [])
        if d.is_dir() and all((d / name).is_file() for name in required)
    ]
    problems = []
    if not domains:
        problems.append("backend/app/<domain>/ 에 routes, service, repository, schemas 가 모두 있는 폴더가 없습니다")
    if not (root / "frontend" / "src" / "components").is_dir():
        problems.append("frontend/src/components/ 가 없습니다")
    return not problems, "; ".join(problems)


def c05_run(root: Path) -> Result:
    dev = read(root / "scripts" / "dev.sh")
    problems = []
    if not dev:
        problems.append("scripts/dev.sh 가 없습니다")
    elif "8000" not in dev:
        problems.append("scripts/dev.sh 가 API를 8000 에서 띄우지 않습니다")
    ports = re.findall(r"--port[ =](\d+)", dev)
    for name in ("vite.config.ts", "vite.config.js"):
        ports += re.findall(r"\bport\s*:\s*(\d+)", read(root / "frontend" / name))
    wrong = sorted({p for p in ports if p not in ("5173", "8000")})
    if wrong:
        problems.append(f"표준이 아닌 port: {', '.join(wrong)}")
    return not problems, "; ".join(problems)


def c06_error_contract(root: Path) -> Result:
    envelope = re.compile(r"""["']error["']\s*:\s*\{[^}]*["']code["'][^}]*["']message["']""", re.DOTALL)
    problems = []
    if not (root / "backend" / "app" / "errors.py").is_file():
        problems.append("backend/app/errors.py 가 없습니다")
    if not any(envelope.search(read(path)) for path in walk(root / "backend" / "app", (".py",))):
        problems.append('backend/app 에 {"error": {"code", "message"}} 응답 형식이 없습니다')
    direct = [
        path.relative_to(root).as_posix()
        for path in walk(root / "backend" / "app", (".py",))
        if path.name != "errors.py" and re.search(r"\bHTTPException\(", read(path))
    ]
    if direct:
        problems.append(f"HTTPException 직접 사용: {', '.join(direct[:3])}")
    return not problems, "; ".join(problems)


def c07_api_client(root: Path) -> Result:
    src = root / "frontend" / "src"
    if not (src / "api.ts").is_file():
        return False, "frontend/src/api.ts 가 없습니다"
    direct = [
        path.relative_to(root).as_posix()
        for path in walk(src, (".ts", ".tsx"))
        if path.name != "api.ts" and not is_test_file(path) and re.search(r"\bfetch\(", read(path))
    ]
    return (not direct, f"fetch 직접 호출: {', '.join(direct[:3])}" if direct else "")


def c08_tokens(root: Path) -> Result:
    src = root / "frontend" / "src"
    styles = src / "styles"
    missing = [name for name in STYLE_FILES if not (styles / name).is_file()]
    if missing:
        return False, f"frontend/src/styles 에 없는 파일: {', '.join(missing)}"
    problems = []
    drift = [
        name
        for name in STYLE_FILES
        if (UI_ASSETS / name).is_file() and read(UI_ASSETS / name).strip() != read(styles / name).strip()
    ]
    if drift:
        problems.append(f"plugin의 현재 표준과 다른 파일: {', '.join(drift)}. team-ui skill의 asset 동기화를 실행하세요")
    literal = [
        path.relative_to(root).as_posix()
        for path in walk(src, (".css", ".ts", ".tsx"))
        if path != styles / "tokens.css" and (HEX_COLOR.search(read(path)) or COLOR_FUNC.search(read(path)))
    ]
    if literal:
        problems.append(f"색상 값 직접 입력: {', '.join(literal[:3])}")
    return not problems, "; ".join(problems)


def c09_app_shell(root: Path) -> Result:
    src = root / "frontend" / "src"
    if not (src / "components" / "AppShell.tsx").is_file():
        return False, "frontend/src/components/AppShell.tsx 가 없습니다"
    used = any(
        "AppShell" in read(path)
        for path in walk(src, (".tsx",))
        if path.name != "AppShell.tsx" and not is_test_file(path)
    )
    return used, "" if used else "AppShell 을 사용하는 화면이 없습니다"


def c10_ui_states(root: Path) -> Result:
    text = "\n".join(
        read(path) for path in walk(root / "frontend" / "src", (".tsx",)) if not is_test_file(path)
    )
    missing = [state for state in ("loading", "empty", "error") if f'data-state="{state}"' not in text]
    return (not missing, f'없는 상태 표시: {", ".join(missing)}' if missing else "")


def run_command(command: list[str], cwd: Path) -> Result:
    try:
        done = subprocess.run(command, cwd=cwd, capture_output=True, text=True, timeout=300)
    except (OSError, subprocess.TimeoutExpired) as exc:
        return False, f"{' '.join(command)} 실행 실패: {exc}"
    if done.returncode == 0:
        return True, ""
    tail = (done.stdout + done.stderr).strip().splitlines()[-1:] or [""]
    return False, f"{' '.join(command)} 실패: {tail[0][:160]}"


def make_c11(run_tests: bool) -> Callable[[Path], Result]:
    def c11_tests(root: Path) -> Result:
        backend = [p for p in walk(root / "backend" / "tests", (".py",)) if p.name.startswith("test_")]
        frontend = [p for p in walk(root / "frontend" / "src", (".ts", ".tsx")) if ".test." in p.name]
        problems = []
        if not backend:
            problems.append("backend/tests 에 test 가 없습니다")
        if not frontend:
            problems.append("frontend/src 에 component test 가 없습니다")
        if problems or not run_tests:
            return not problems, "; ".join(problems)
        for command, cwd in ((["uv", "run", "pytest", "-q"], root / "backend"), (["npm", "test"], root / "frontend")):
            ok, detail = run_command(command, cwd)
            if not ok:
                return False, detail
        return True, ""

    return c11_tests


def c12_traceability(root: Path) -> Result:
    specs = root / "specs"
    features = [
        d
        for d in (sorted(specs.iterdir()) if specs.is_dir() else [])
        if d.is_dir() and all((d / name).is_file() for name in ("spec.md", "plan.md", "tasks.md"))
    ]
    if not features:
        return False, "specs/<feature>/ 에 spec.md, plan.md, tasks.md 가 없습니다"
    open_tasks = sum(len(re.findall(r"^\s*[-*] \[ \]", read(d / "tasks.md"), re.MULTILINE)) for d in features)
    return (open_tasks == 0, f"끝나지 않은 task {open_tasks}개" if open_tasks else "")


def checks(run_tests: bool) -> list[tuple[str, Callable[[Path], Result]]]:
    return [
        ("Frontend: React + Vite + TypeScript", c01_frontend_stack),
        ("Backend: FastAPI + SQLAlchemy", c02_backend_stack),
        ("Runtime 하한 명시", c03_runtime_floor),
        ("Domain별 폴더 구조", c04_structure),
        ("Port 5173·8000, dev.sh 기동", c05_run),
        ("Error 응답 형식", c06_error_contract),
        ("API 호출은 api.ts 경유", c07_api_client),
        ("Design asset 일치, 색상은 token만", c08_tokens),
        ("공통 AppShell 사용", c09_app_shell),
        ("Loading·empty·error 상태", c10_ui_states),
        ("Test 통과" if run_tests else "Test 존재 (실행 안 함)", make_c11(run_tests)),
        ("Spec 추적성", c12_traceability),
    ]


def main() -> int:
    parser = argparse.ArgumentParser(description="Team Web Standards conformance check")
    parser.add_argument("project", nargs="?", default=".")
    parser.add_argument("--run-tests", action="store_true", help="pytest와 npm test를 실제로 실행")
    parser.add_argument("--json", action="store_true", help="JSON으로 출력")
    args = parser.parse_args()

    root = Path(args.project).resolve()
    if not root.is_dir():
        print(f"폴더가 없습니다: {root}", file=sys.stderr)
        return 2

    results = []
    for number, (title, check) in enumerate(checks(args.run_tests), start=1):
        try:
            ok, detail = check(root)
        except Exception as exc:  # 한 항목의 오류가 전체 검사를 멈추지 않게 합니다
            ok, detail = False, f"검사 중 오류: {exc}"
        results.append({"id": number, "title": title, "pass": ok, "detail": detail})

    passed = sum(1 for item in results if item["pass"])
    if args.json:
        print(json.dumps({"project": str(root), "passed": passed, "total": len(results), "results": results}, ensure_ascii=False, indent=2))
    else:
        for item in results:
            mark = "PASS" if item["pass"] else "FAIL"
            suffix = f"  ← {item['detail']}" if item["detail"] else ""
            print(f"{mark}  {item['id']:02d}  {item['title']}{suffix}")
        print(f"\nTeam Check: {passed}/{len(results)}")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
