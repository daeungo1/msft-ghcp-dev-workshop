---
name: team-ui
description: 'Enterprise UI design system for team web apps with design tokens, base and component styles, page patterns, and a design review checklist. Use when creating or restyling a page, component, form, list, or layout; choosing colors, typography, spacing, or motion; adding loading, empty, or error states; reviewing UI quality and accessibility; or syncing design assets after the team standard changes.'
license: MIT
---

# Team UI

팀의 모든 화면이 같은 품질과 같은 모습으로 나오게 하는 design system입니다. 화면을 새로
디자인하지 않습니다. 정해진 token, component, page pattern을 조립합니다.

## When to Use This Skill

- 화면, component, 양식, 목록, layout을 새로 만들거나 고칠 때
- 색, 글자 크기, 간격, 모서리, motion 값을 정해야 할 때
- Loading, empty, error 상태를 추가할 때
- 화면의 완성도와 접근성을 검토할 때
- 팀 디자인 표준이 바뀌어 design asset을 맞춰야 할 때

## Design Language

구조는 선과 글자가 만들고 색은 뜻이 있을 때만 씁니다.

| 원칙 | 내용 |
|---|---|
| 중립 바탕, accent 하나 | 면은 흰색과 회색. Accent는 주된 행동, link, 새 항목 표시에만 |
| 선으로 구획 | 그림자와 색 면 대신 1px hairline. 그림자는 떠 있는 요소에만 |
| 글자로 위계 | 크기 5단계와 굵기로 구분. Eyebrow는 mono, 대문자, 넓은 자간 |
| 상태는 색과 글자 함께 | 성공, 경고, 오류, 정보 색은 accent와 분리. 색만으로 전달하지 않음 |
| 절제된 motion | Hover 160ms, 등장 420ms. `prefers-reduced-motion`이면 끔 |
| 내용이 먼저 | 장식용 그림, gradient, emoji를 쓰지 않음. 사용법 안내 문구를 화면에 쓰지 않음 |

근거와 예시는 [references/design-principles.md](references/design-principles.md)에 있습니다.

## Prerequisites

- `team-starter` skill로 골격이 복사돼 있어야 합니다
- `frontend/src/styles/`에 `tokens.css`, `base.css`, `components.css`가 있어야 합니다

## Step-by-Step Workflows

### 새 화면 만들기

1. [references/page-patterns.md](references/page-patterns.md)에서 맞는 pattern을 고릅니다. 맞는 것이 없으면 가장 가까운 것을 고르고 차이를 `plan.md`의 UI 결정에 적습니다.
2. 화면을 `AppShell` 안에 둡니다. Header, main, footer landmark는 `AppShell`이 제공합니다.
3. `team-page-heading`으로 시작합니다. Eyebrow, `h1` 하나, 한 줄 설명 순서입니다.
4. 내용을 `team-section`으로 나누고 각 section에 `h2`를 둡니다.
5. [references/components.md](references/components.md)의 component와 markup을 그대로 씁니다. [references/example-list-create.html](references/example-list-create.html)이 완성된 예시입니다.
6. Data를 보여 주는 영역마다 세 상태를 모두 만듭니다.
   - `data-state="loading"`: `team-skeleton`. Spinner를 쓰지 않습니다
   - `data-state="empty"`: `team-state`. 상황 한 줄과 다음 행동 한 줄
   - `data-state="error"`: `team-banner team-banner--danger`에 `role="alert"`. Backend의 `error.message`와 `error.code`
7. 문구를 다듬습니다. Button은 행동을 이름으로 쓰고("공지 등록"), 오류는 무엇이 잘못됐고 어떻게 고치는지 씁니다.
8. [references/review-checklist.md](references/review-checklist.md)로 스스로 점검한 뒤 `team-check`를 실행합니다.

### 없는 component가 필요할 때

1. `components.md`에 비슷한 것이 있는지 먼저 확인하고, 있으면 조합합니다.
2. 정말 없으면 component 옆에 `.css` 파일을 만들고 `var(--...)` token만으로 작성합니다.
3. Class 이름은 `team-` 접두사 없이 화면 이름으로 시작합니다. 예: `notice-pin`.
4. 새 component가 필요했다는 사실과 이유를 완료 보고에 적습니다. 표준에 올릴 후보입니다.

### Design asset 동기화

표준이 바뀌었거나 `team-check`가 asset 불일치를 보고했을 때 실행합니다.

1. 이 skill의 `assets/` 세 파일을 shell의 `cp` 명령으로 `frontend/src/styles/`에 복사합니다.
   ```bash
   cp <이 skill 폴더>/assets/tokens.css <이 skill 폴더>/assets/base.css <이 skill 폴더>/assets/components.css frontend/src/styles/
   ```
2. Component의 style은 고치지 않습니다. Token만 쓰고 있다면 화면이 함께 바뀝니다.
3. `team-check`를 다시 실행합니다.

### 화면 검토하기

1. `review-checklist.md`의 항목을 위에서부터 확인합니다.
2. 항목마다 통과, 위반, 확인 불가 중 하나로 판정하고 위반에는 파일과 줄을 적습니다.
3. 좁은 화면(360px), dark mode, keyboard만으로 한 번씩 확인했는지 적습니다. 확인하지 못했으면 못 했다고 적습니다.

## Rules

| # | 규칙 |
|---|---|
| 1 | 색, 간격, 모서리, 글자 크기는 `var(--...)` token만 씁니다 |
| 2 | 색상 값을 `tokens.css` 밖에 쓰지 않습니다 |
| 3 | 화면마다 `h1`은 하나, 제목 단계를 건너뛰지 않습니다 |
| 4 | 모든 입력에 `label`을 연결하고 오류는 `aria-describedby`로 잇습니다 |
| 5 | 누를 수 있는 것은 `button`이나 `a`로 만듭니다. `div`에 click을 달지 않습니다 |
| 6 | 화면 하나에 primary button은 하나입니다 |
| 7 | 숫자와 시각은 mono와 `tabular-nums`로, 시각은 `YYYY-MM-DD HH:mm`으로 씁니다 |
| 8 | 요청이 진행 중이면 button에 `aria-busy="true"`를 두고 중복 제출을 막습니다 |
| 9 | 실패한 요청을 성공처럼 보이게 하지 않습니다. 입력값을 지우지 않습니다 |
| 10 | 360px 너비에서 가로 scroll이 생기지 않아야 합니다 |

## Gotchas

- **`assets/`의 세 파일은 그대로 복사합니다.** 내용을 고치거나 일부만 옮기지 않습니다.
- **프로젝트의 `tokens.css`, `base.css`, `components.css`를 편집 도구로 고치지 않습니다.** Hook이 막습니다. 복사만 허용됩니다.
- **Tailwind, MUI, Bootstrap 같은 CSS framework나 UI library를 추가하지 않습니다.** Icon library도 추가하지 않습니다.
- **필요한 값이 token에 없으면 만들지 않습니다.** 가장 가까운 token을 쓰고 부족했다는 점을 보고합니다.
- Inline style로 색이나 간격을 넣지 않습니다. `style={{ color: "#..." }}`는 규칙 2 위반입니다.
- 빈 상태에 그림이나 emoji를 넣지 않습니다. 문장 두 줄이면 됩니다.
- Placeholder를 label 대신 쓰지 않습니다.
- 성공 알림을 `alert()`로 띄우지 않습니다. `aria-live="polite"` 영역에 씁니다.

## Troubleshooting

| 문제 | 해결 |
|---|---|
| Style이 적용되지 않음 | `main.tsx`가 `tokens.css`, `base.css`, `components.css` 순서로 import하는지 확인합니다 |
| `team-check` 8번 실패 | Asset 동기화 workflow를 실행합니다. 색상 literal이 보고됐으면 token으로 바꿉니다 |
| Dark mode에서 글자가 안 보임 | Component에 색상 literal이나 inline style이 있는지 찾습니다 |
| 화면이 좁을 때 넘침 | 고정 `width`를 `max-width`로 바꾸고 grid 자식에 `min-width: 0`을 둡니다 |

## References

- [references/design-principles.md](references/design-principles.md): 원칙의 근거와 do, don't
- [references/components.md](references/components.md): Component 목록과 markup
- [references/page-patterns.md](references/page-patterns.md): 화면 pattern과 상태 구성
- [references/review-checklist.md](references/review-checklist.md): 디자인 검토 항목
- [references/example-list-create.html](references/example-list-create.html): 완성 예시
- [assets/](assets/): `tokens.css`, `base.css`, `components.css`
