---
title: 6. 표준이 바뀌면 (7분)
description: 팀 표준이 바뀌었을 때 Plugin update로 전원에게 반영되는 흐름을 확인하고 실습을 정리합니다
---

# 6. 표준이 바뀌면 (7분)

| 항목 | 내용 |
|---|---|
| 시간 | 53–60분 (update 5, 정리 2) |
| 하는 일 | Plugin update, 변경 감지, 반영 |
| 끝났을 때 | 화면의 색이 전원 함께 바뀜 |

시간이 부족하면 강사 화면 시연으로 대신합니다.

## 6-1. 강사가 표준을 바꿉니다

강사가 Team Profile의 brand color를 바꾸고 Plugin을 새 version으로 게시합니다.
바꾼 것은 값 하나입니다.

## 6-2. Update 받기 (1분)

Command Palette에서 **Chat: Update Plugins**를 실행한 뒤 새 Chat을 엽니다.

## 6-3. 변경 감지와 반영 (4분)

```text
/team-check
```

Design asset이 plugin의 표준과 다르다는 8번 항목이 실패로 나옵니다. 내 프로젝트가 새 표준과
어긋났다는 것을 script가 알려 준 것입니다. 이어서 요청합니다.

```text
실패한 항목을 새 표준에 맞게 반영해 줘
```

브라우저 화면의 색이 바뀝니다. 옆자리도 같은 색으로 바뀌었는지 봅니다.

## 6-4. 정리 (2분)

오늘 한 일을 세 문장으로 줄이면 이렇습니다.

* 같은 요구사항으로 두 번 만들었습니다. 비싼 model 단독보다 경제적인 model에 Harness를 더한 쪽이 팀 표준에 맞았습니다.
* Spec Kit이 무엇을 만들지를, Team Plugin이 어떻게 만들지를 고정했습니다.
* 표준은 version이 있는 package이고, 바꾸면 전원에게 함께 반영됩니다.

## 우리 팀에 가져가려면

| 하고 싶은 일 | 손댈 곳 |
|---|---|
| 우리 stack, port, 오류 형식으로 바꾸기 | `skills/team-standards/references/team-profile.md` |
| 우리 골격 code로 바꾸기 | `skills/team-starter/templates/starter/` |
| 우리 디자인으로 바꾸기 | `skills/team-ui/assets/`의 stylesheet 3개와 `references/` |
| 편집 직후 잡을 규칙 추가하기 | `com.github.copilot/hooks/post_edit_check.py` |
| 검사 항목 추가하기 | `skills/team-check/scripts/check.py` |
| 같은 검사를 PR에서도 돌리기 | CI에서 `check.py` 실행 |
| Repo를 열면 Plugin이 권장되게 하기 | Repo의 `.github/copilot/settings.json` |

---

[← 이전: 5. 확인과 비교](05-verify.md) · [목차](README.md)
