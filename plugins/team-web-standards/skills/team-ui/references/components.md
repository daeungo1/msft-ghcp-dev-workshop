# Components

`components.css`가 제공하는 component입니다. Markup과 class를 그대로 씁니다. 여기에 없는
조합이 필요하면 `SKILL.md`의 "없는 component가 필요할 때"를 따릅니다.

| Component | Class | 쓰는 곳 |
|---|---|---|
| Shell | `team-shell`, `team-header`, `team-main`, `team-content`, `team-footer` | 모든 화면의 바깥 틀. `AppShell`이 제공 |
| Page heading | `team-page-heading`, `team-eyebrow` | 화면의 시작 |
| Section | `team-section`, `team-section__head` | 내용 구획 |
| Button | `team-button`, `--primary`, `--text` | 행동 |
| Chip | `team-chip` | 건수, 환경, 분류 같은 중립 정보 |
| Status | `team-status`, `--success`, `--warning`, `--danger`, `--info` | 상태 표시 |
| Form | `team-form`, `team-field`, `team-input`, `team-form__actions` | 입력 |
| Banner | `team-banner`, `--danger`, `--success` | 결과 알림 |
| List | `team-list`, `team-list__item` | 항목 목록 |
| State | `team-state`, `team-skeleton` | Empty, loading |

## AppShell

Starter의 `frontend/src/components/AppShell.tsx`를 그대로 씁니다. 화면은 `children`으로 넣습니다.

```tsx
<AppShell title="Team Notice">
  <NoticeBoard />
</AppShell>
```

## Page heading

```tsx
<div className="team-page-heading">
  <p className="team-eyebrow">Notice board</p>
  <h1>팀 공지</h1>
  <p>팀 구성원 누구나 공지를 올리고 최신순으로 함께 봅니다.</p>
</div>
```

- Eyebrow는 영어 두세 단어. 화면의 종류를 씁니다
- 설명은 한 문장

## Button

```tsx
<button className="team-button team-button--primary" type="submit" aria-busy={submitting} disabled={submitting}>
  공지 등록
</button>
<button className="team-button team-button--text" type="reset">지우기</button>
```

| Variant | 쓰는 곳 | 화면당 개수 |
|---|---|---|
| `--primary` | 화면의 주된 행동 | 하나 |
| 기본 | 보조 행동 | 제한 없음 |
| `--text` | 취소, 지우기 같은 약한 행동 | 제한 없음 |

- Label은 동사를 포함한 행동 이름. "확인", "OK"를 쓰지 않습니다
- Icon만 있는 button을 만들지 않습니다

## Chip과 Status

```tsx
<span className="team-chip"><span className="team-num">{count}</span>&nbsp;건</span>
<span className="team-status team-status--success">게시됨</span>
```

Chip은 뜻이 중립인 정보, Status는 좋고 나쁨이 있는 정보입니다. Status에는 반드시 글자를 넣습니다.

## Form

```tsx
<form className="team-form" onSubmit={handleSubmit} noValidate>
  {error && (
    <div className="team-banner team-banner--danger" role="alert" data-state="error">
      <strong>{error.message}</strong>
      <span className="team-banner__code">{error.code}</span>
    </div>
  )}
  <div className="team-field">
    <label className="team-field__label" htmlFor="title">
      제목 <span className="team-field__count">{title.length} / 60</span>
    </label>
    <input
      className="team-input"
      id="title"
      name="title"
      maxLength={60}
      required
      value={title}
      onChange={(e) => setTitle(e.target.value)}
      aria-invalid={titleError ? true : undefined}
      aria-describedby={titleError ? "title-error" : undefined}
    />
    {titleError && <span className="team-field__error" id="title-error">{titleError}</span>}
  </div>
  <div className="team-form__actions">
    <button className="team-button team-button--primary" type="submit">공지 등록</button>
  </div>
</form>
```

- `label`의 `htmlFor`와 입력의 `id`를 맞춥니다
- 길이 제한이 있으면 `team-field__count`로 현재 길이를 보여 줍니다
- 도움말은 `team-field__hint`, 오류는 `team-field__error`. 둘 다 `aria-describedby`로 연결합니다
- 오류가 나도 입력값을 유지합니다
- 성공하면 양식을 비우고 `aria-live="polite"` 영역에 결과를 알립니다

## Banner

```tsx
<div className="team-banner team-banner--danger" role="alert" data-state="error">
  <strong>{error.message}</strong>
  <span className="team-banner__code">{error.code}</span>
</div>
```

- 오류는 `role="alert"`, 성공과 정보는 `role="status"`
- Backend가 준 `error.message`를 그대로 보여 주고 `error.code`를 mono로 덧붙입니다

## List

```tsx
<ul className="team-list">
  {notices.map((notice) => (
    <li className="team-list__item" key={notice.id} data-new={notice.id === justAddedId || undefined}>
      <span className="team-list__title">{notice.title}</span>
      <span className="team-list__body">{notice.body}</span>
      <time className="team-list__meta" dateTime={notice.createdAt}>{formatDateTime(notice.createdAt)}</time>
    </li>
  ))}
</ul>
```

- 최신 항목이 위
- 방금 추가된 항목에만 `data-new="true"`. Accent 선과 등장 motion이 붙습니다
- 시각은 `time` 요소와 `YYYY-MM-DD HH:mm`

## State

```tsx
{status === "loading" && (
  <div className="team-skeleton" data-state="loading" aria-busy="true" aria-label="공지를 불러오는 중">
    <span /><span /><span />
  </div>
)}
{status === "ready" && notices.length === 0 && (
  <div className="team-state" data-state="empty">
    <strong>아직 공지가 없습니다</strong>
    <span>위의 양식으로 첫 공지를 등록하세요.</span>
  </div>
)}
```

- Loading은 skeleton. Spinner와 "Loading..." 글자를 쓰지 않습니다
- Empty는 상황 한 줄과 다음 행동 한 줄
- 목록을 불러오지 못했을 때는 Banner의 오류 형식을 목록 자리에 둡니다
