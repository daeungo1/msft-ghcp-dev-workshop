# Team Web Standards Profile

profile-version: 1.0.0

이 workspace에서 web application을 계획하거나 구현할 때 아래 값을 그대로 씁니다.
다른 기술을 제안하거나 추가하지 않습니다.

| 영역 | 고정 값 |
|---|---|
| Frontend | React 18, Vite, TypeScript. `any` 금지 |
| Backend | Python 3.12 이상, FastAPI, SQLAlchemy 2, SQLite |
| Runtime | Node.js 22 이상. `package.json`의 `engines.node`와 `pyproject.toml`의 `requires-python`에 명시 |
| Backend 구조 | `backend/app/<domain>/`에 `routes.py`, `service.py`, `repository.py`, `schemas.py` |
| Frontend 구조 | `frontend/src/components/`, API 호출은 `frontend/src/api.ts`만 경유 |
| 실행 | Frontend 5173, API 8000. `scripts/dev.sh` 한 줄로 기동 |
| Error 형식 | `{"error": {"code": "...", "message": "..."}}`. `app.errors`의 예외만 사용하고 `HTTPException`을 직접 던지지 않음 |
| UI | `frontend/src/styles/`의 `tokens.css`, `base.css`, `components.css`를 그대로 사용. 색과 간격은 token 변수만, 화면은 `team-*` component와 공통 `AppShell`로 구성 |
| UI 상태 | Loading, empty, error 상태를 `data-state="loading"`, `"empty"`, `"error"`로 표시 |
| Test | 수용 기준 하나에 test 하나. pytest, Vitest |

## 금지

- 다른 framework, CSS framework, UI library 추가
- 색상 값을 code에 직접 입력
- `tokens.css`, `base.css`, `components.css` 직접 수정. `team-ui` skill의 asset을 복사만 합니다
- 화면을 새로 디자인. `team-ui` skill의 page pattern과 component를 조립합니다
- Component에서 `fetch` 직접 호출
- 골격을 새로 생성. `team-starter` skill의 template을 복사합니다

## 완료 기준

`team-check` skill의 12항목이 모두 통과해야 완료입니다.
