# Starter template

`team-starter` skill이 repository root로 복사하는 골격입니다.

현재 들어 있는 것은 `.github/instructions/`의 팀 규칙 두 개입니다. 다음 파일은 아직
작성 전입니다. 기존 TeamFeed의 `errors.py`, `db.py`, `api.ts`, test 설정을 추려 넣습니다.

```text
backend/pyproject.toml, uv.lock
backend/app/main.py, db.py, errors.py
backend/tests/conftest.py
frontend/package.json, package-lock.json, vite.config.ts, tsconfig.json
frontend/src/main.tsx, App.tsx, api.ts
frontend/src/components/AppShell.tsx
frontend/src/styles/tokens.css, base.css, components.css   (team-ui asset과 동일)
scripts/dev.sh
```
