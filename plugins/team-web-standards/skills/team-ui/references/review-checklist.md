# Design Review Checklist

화면을 완료로 보고하기 전에, 그리고 Team Reviewer가 검토할 때 쓰는 항목입니다. 항목마다
통과, 위반, 확인 불가 중 하나로 판정합니다. 위반에는 파일과 줄을 적습니다.

## 구조

- [ ] 화면이 `AppShell` 안에 있다
- [ ] `team-page-heading`으로 시작하고 `h1`이 하나다
- [ ] 제목 단계를 건너뛰지 않는다 (`h1` → `h2` → `h3`)
- [ ] Primary button이 화면에 하나다

## 색과 글자

- [ ] 색상 값이 `tokens.css` 밖에 없다. Inline style 포함
- [ ] Accent가 주된 행동, link, 새 항목 표시 외에 쓰이지 않았다
- [ ] 상태 색에 글자가 함께 있다
- [ ] 숫자와 시각이 mono, `tabular-nums`이고 시각 형식이 `YYYY-MM-DD HH:mm`이다

## 상태

- [ ] Data 영역마다 `data-state="loading"`, `"empty"`, `"error"`가 모두 있다
- [ ] Loading이 skeleton이다
- [ ] 실패가 빈 목록이나 성공처럼 보이지 않는다
- [ ] 오류에 backend의 `error.message`와 `error.code`가 보인다

## 양식

- [ ] 모든 입력에 `label`이 연결돼 있다. Placeholder가 label을 대신하지 않는다
- [ ] 오류와 도움말이 `aria-describedby`로 입력과 이어져 있다
- [ ] 길이 제한이 있는 입력에 현재 길이가 보인다
- [ ] 제출 중 button이 비활성이고 `aria-busy`가 있다
- [ ] 검증에 실패해도 입력값이 남아 있다

## 접근성

- [ ] Keyboard만으로 모든 동작을 할 수 있고 focus 위치가 보인다
- [ ] 누를 수 있는 것이 `button`이나 `a`다
- [ ] 오류 알림에 `role="alert"`, 성공 알림에 `role="status"`나 `aria-live`가 있다
- [ ] `html`에 `lang="ko"`가 있다

## 반응형과 theme

- [ ] 360px 너비에서 가로 scroll이 없다
- [ ] Dark mode에서 모든 글자가 읽힌다

## 문구

- [ ] Button label이 행동 이름이다
- [ ] 오류 문구가 무엇이 잘못됐고 어떻게 고치는지 말한다
- [ ] 화면 사용법을 설명하는 문장이 없다
- [ ] 장식용 그림, emoji, gradient가 없다

## 의존성

- [ ] CSS framework, UI library, icon library가 추가되지 않았다
- [ ] `tokens.css`, `base.css`, `components.css`가 plugin의 asset과 같다
