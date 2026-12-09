# Page Patterns

화면의 뼈대입니다. 요구사항에 가장 가까운 pattern을 고르고 component로 채웁니다.

## 공통 뼈대

```text
AppShell
├─ header   제품 이름, 환경 chip
├─ main
│  └─ team-content            한 열, 최대 --content-width
│     ├─ team-page-heading    eyebrow, h1, 설명
│     ├─ team-section         h2 + 내용
│     └─ team-section
└─ footer   plugin version, Team Check 결과
```

- 한 열 layout이 기본입니다. 읽는 폭을 `--content-width`로 제한합니다
- Section 사이는 `--space-8`, section 안은 `--space-4`
- 760px 아래에서는 좌우 여백이 `--space-4`로 줄고 button이 한 줄을 채웁니다

## Pattern 1. 목록 + 등록

항목을 만들고 바로 아래에서 확인하는 화면입니다. 공지, 메모, 요청 접수에 씁니다.

```text
page-heading
section "등록"    team-form: 오류 banner, field들, primary button
section "목록"    head: h2 + 건수 chip
                  team-list | team-skeleton | team-state | 오류 banner
```

| 순간 | 화면 |
|---|---|
| 처음 열림 | 목록 자리에 skeleton |
| 항목 없음 | 목록 자리에 empty state. 양식은 그대로 |
| 제출 중 | Primary button에 `aria-busy`, 비활성 |
| 검증 실패 | 양식 위에 오류 banner, 해당 field에 `aria-invalid`와 오류 문구, 입력값 유지 |
| 등록 성공 | 양식 비움, 새 항목이 목록 맨 위에 `data-new`로 나타남, `aria-live` 영역에 결과 |
| 목록 불러오기 실패 | 목록 자리에 오류 banner와 "다시 불러오기" button |

완성 예시는 [example-list-create.html](example-list-create.html)입니다.

## Pattern 2. 목록 + 필터

항목이 많아 좁혀 봐야 하는 화면입니다.

```text
page-heading
section           head: h2 + 건수 chip
                  필터 줄: 검색 입력, 선택 chip (button, aria-pressed)
                  team-list | team-skeleton | team-state
```

- 필터를 바꾸면 건수 chip이 함께 바뀝니다
- 결과가 없으면 empty state에 "조건에 맞는 항목이 없습니다"와 "필터 지우기" button
- 선택 chip은 `button`으로 만들고 `aria-pressed`로 상태를 알립니다

## Pattern 3. 상세

항목 하나를 읽는 화면입니다.

```text
page-heading      eyebrow, h1 = 항목 제목, 설명 = 작성 시각
section           본문
section           관련 행동: 기본 button, text button
```

- 목록으로 돌아가는 link를 page heading 위에 둡니다
- 본문 폭은 `--content-width`를 넘기지 않습니다

## 상태를 놓는 자리

세 상태는 내용이 들어갈 바로 그 자리에 놓습니다. 화면 전체를 덮지 않습니다.

| 상태 | Component | 필수 속성 |
|---|---|---|
| Loading | `team-skeleton` | `data-state="loading"`, `aria-busy="true"`, `aria-label` |
| Empty | `team-state` | `data-state="empty"` |
| Error | `team-banner team-banner--danger` | `data-state="error"`, `role="alert"` |

## Pattern에 없는 화면

가장 가까운 pattern에서 출발하고, `plan.md`의 "UI 결정"에 목표, 출발한 pattern, 검토한
대안, 표준과 다른 점을 적습니다. 형식은 [design-principles.md](design-principles.md)의
마지막 절에 있습니다.
