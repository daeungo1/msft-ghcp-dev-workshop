---
title: 4. Implement (14분)
description: 구현을 실행하고, Agent가 일하는 동안 Team Plugin의 구성을 살펴봅니다
---

# 4. Implement (14분)

| 항목 | 내용 |
|---|---|
| 시간 | 31–45분 |
| 하는 일 | 명령 1개 실행, 대기하는 동안 Plugin 살펴보기 |
| 끝났을 때 | `tasks.md`의 task가 모두 체크됨 |

## 4-1. 구현 실행 (1분)

```text
/speckit-implement
```

Agent가 `tasks.md`를 위에서부터 처리합니다. 끼어들지 않고 둡니다.

## 4-2. 기다리는 동안: Plugin 살펴보기 (10분)

강사 화면을 따라 Plugin의 파일을 엽니다. 방금 겪은 일이 어느 파일에서 왔는지 연결합니다.

| 방금 겪은 일 | 온 곳 | 성격 |
|---|---|---|
| Constitution 5개 조항이 놓여 있었다 | `speckit-preset/` | 파일로 배치 |
| `plan.md`에 팀 stack이 채워졌다 | `skills/team-standards/references/team-profile.md`. Session 시작 때 hook이 주입 | 안내 |
| `tasks.md`가 starter 복사로 시작한다 | `speckit-preset/`의 tasks template | template |
| 지금 Agent가 복사하고 있는 골격 | `skills/team-starter/templates/starter/` | 안내 |
| 복사된 `.github/instructions/team-*.instructions.md` | 골격에 포함된 경로별 규칙 | 안내 |
| 화면의 모양과 구성 | `skills/team-ui/`의 design system. Token, component style, page pattern | 안내 |
| 공통 stylesheet를 고치려 하면 막힌다 | `com.github.copilot/hooks/pre_tool_guard.py` | 강제 |
| 보호 파일 수정이나 위험 명령이 막힌다 | `com.github.copilot/hooks/pre_tool_guard.py` | 강제 |
| 편집 직후 색상 값이나 직접 `fetch`를 지적받는다 | `com.github.copilot/hooks/post_edit_check.py` | 강제 |
| 마지막에 점수를 매긴다 | `skills/team-check/scripts/check.py` | 강제 |

안내는 model이 읽고 따르기를 기대하는 것이고, 강제는 script가 판정하는 것입니다.
대부분은 안내로 맞춰지고, 가끔 새는 것을 강제가 잡습니다.

Skill, instructions, agent, hook의 형식은 GitHub의 awesome-copilot 작성 지침을 따랐습니다.
우리 팀 값으로 바꾼다면 고칠 곳은 `team-profile.md`, starter template, `team-ui`의 asset입니다.

`team-ui`는 화면을 새로 디자인하게 두지 않습니다. 정해진 component와 pattern을 조립하게
합니다. 예시 화면 `skills/team-ui/references/example-list-create.html`을 강사 화면으로 함께 봅니다.

## 4-3. 진행 지켜보기

* `tasks.md`의 체크가 늘어나는지 가끔 확인합니다.
* Hook이 무언가를 막거나 경고하는 메시지가 보이면 손을 들어 주세요. 좋은 사례입니다.

## 확인

* [ ] `backend/`와 `frontend/`가 생겼습니다.
* [ ] `tasks.md`의 task가 모두 체크됐습니다.

## 막혔을 때

| 증상 | 방법 |
|---|---|
| 같은 오류를 반복하며 멈춤 | Agent를 중지하고 "tasks.md의 남은 task부터 이어서 진행해 줘"라고 요청합니다 |
| 45분이 지남 | `bash scripts/hol.sh checkpoint app` |

---

[← 이전: 3. Specify → Plan → Tasks](03-spec-plan-tasks.md) · [다음: 5. 확인과 비교 →](05-verify.md)
