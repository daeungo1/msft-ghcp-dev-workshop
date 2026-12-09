---
name: team-starter
description: 'Starter template for team web applications with a FastAPI backend, a React + Vite + TypeScript frontend, shared error handling, an API client, test setup, and a dev script. Use when starting a new web app, scaffolding a project, creating the initial backend or frontend structure, or running the first setup task of a Spec Kit tasks.md.'
license: MIT
---

# Team Starter

새 web app의 골격을 생성하지 않고 복사합니다. 모든 프로젝트가 같은 출발점에서 시작하도록
하는 것이 목적입니다.

## When to Use This Skill

- 빈 repository에서 web app을 시작할 때
- `tasks.md`의 첫 setup task를 수행할 때
- Backend나 frontend 골격이 아직 없을 때

## Prerequisites

- Node.js 22 이상, Python 3.12 이상, `uv`
- Repository root에 `backend/`와 `frontend/`가 아직 없어야 합니다

## Step-by-Step Workflows

### 골격 복사

1. 이 skill의 `templates/starter/` 전체를 shell의 `cp -R` 명령으로 repository root에 복사합니다. 숨김 폴더 `.github/`도 포함합니다. 파일을 하나씩 새로 작성하지 않습니다.
2. 의존성을 설치합니다.
   ```bash
   (cd backend && uv sync --frozen)
   (cd frontend && npm ci --prefer-offline --no-audit --no-fund)
   ```
3. `bash scripts/dev.sh`로 기동해 `http://localhost:8000/health`와 `http://localhost:5173`을 확인한 뒤 종료합니다.
4. 복사한 파일 목록을 보고합니다.

### 기능 추가

1. Backend 기능은 `backend/app/<domain>/`에 `routes.py`, `service.py`, `repository.py`, `schemas.py`로 추가합니다.
2. 화면은 `frontend/src/components/`에 추가하고 `AppShell` 안에 배치합니다. 모양은 `team-ui` skill의 page pattern과 component를 따릅니다.
3. API 호출 함수는 `frontend/src/api.ts`에 추가합니다.

## Gotchas

- **`npm create vite`, `uv init`, `create-react-app`을 실행하지 않습니다.** 골격은 복사합니다.
- **Template의 공통 파일을 고치지 않습니다.** `app/errors.py`, `app/db.py`, `src/api.ts`의 공통 요청 함수, `AppShell`, `src/styles/`의 세 stylesheet는 그대로 둡니다.
- Lock file을 다시 만들지 않습니다. `--frozen`과 `npm ci`를 씁니다.
- 복사한 `.github/instructions/`는 이후 편집에 자동 적용되는 팀 규칙입니다. 지우지 않습니다.

## Troubleshooting

| 문제 | 해결 |
|---|---|
| `backend/`가 이미 있음 | 복사하지 않고 사용자에게 기존 구조를 유지할지 묻습니다 |
| Port 5173 또는 8000이 사용 중 | 다른 port로 바꾸지 않습니다. 사용 중인 process를 알리고 종료를 요청합니다 |
| `npm ci` 실패 | Lock file을 지우지 않습니다. 오류 내용을 보고합니다 |

## References

- [templates/starter/](templates/starter/): 복사할 골격
- `team-standards` skill의 `references/team-profile.md`: 고정 값
