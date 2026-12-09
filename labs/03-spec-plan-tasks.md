---
title: 3. Specify → Plan → Tasks (11분)
description: Spec Kit 명령 3개로 요구사항을 명세, 계획, 작업 목록으로 바꾸고 Team Plugin이 개입하는 지점을 확인합니다
---

# 3. Specify → Plan → Tasks (11분)

| 항목 | 내용 |
|---|---|
| 시간 | 20–31분 (specify 4, plan 4, tasks 3) |
| Model | MAI Code 2, effort High |
| 하는 일 | 명령 3개 실행, 산출물마다 한 군데씩 확인 |
| 끝났을 때 | `specs/001-*/` 아래 `spec.md`, `plan.md`, `tasks.md` |

## 이 단계에서 보는 것

Spec Kit은 무엇을 만들지를 고정하고, Team Plugin은 어떻게 만들지를 고정합니다.
산출물 전체를 읽지 않습니다. 표시한 한 군데만 봅니다.

| 명령 | 산출물 | 볼 곳 |
|---|---|---|
| `/speckit-specify` | `spec.md` | 수용 기준 5개. 기술 이름이 없는지 |
| `/speckit-plan` | `plan.md` | Team Standard 표. 내가 고르지 않았는데 채워졌는지 |
| `/speckit-tasks` | `tasks.md` | 첫 task와 마지막 task |

## 3-1. Specify (4분)

Terminal에서 Run B의 시간 기록을 시작합니다.

```bash
bash scripts/hol.sh start run-b
```

새 Chat에서 `/speckit-specify`를 입력하고, 한 칸 띄운 뒤 **Run A와 같은**
`REQUIREMENT.md` 전체를 붙여넣어 실행합니다.

```text
/speckit-specify <REQUIREMENT.md 전체 붙여넣기>
```

끝나면 `specs/001-*/spec.md`를 엽니다. 수용 기준 5개가 사용자 관점으로 정리돼 있고
React, FastAPI 같은 기술 이름이 없습니다. 기술 결정은 다음 단계의 몫입니다.

## 3-2. Plan (4분)

```text
/speckit-plan
```

끝나면 `plan.md`에서 **Team Standard** 표를 찾습니다.

* Frontend, Backend, port, 오류 형식, 폴더 구조가 채워져 있습니다.
* 여러분은 이 중 어느 것도 입력하지 않았습니다. Plugin의 Team Profile에서 왔습니다.

여기가 사람이 승인하는 지점입니다. 표를 훑어보고 문제가 없으면 다음으로 갑니다.
Run A에서는 이 결정을 Agent가 혼자 내렸고 여러분은 결과로만 알았습니다.

## 3-3. Tasks (3분)

```text
/speckit-tasks
```

끝나면 `tasks.md`에서 두 줄만 확인합니다.

* 첫 task: 골격을 새로 만들지 않고 team starter를 복사합니다. 화면 task는 `team-ui`의 page pattern을 따릅니다.
* 마지막 task: Team Check를 실행합니다.

## 확인

* [ ] `spec.md`, `plan.md`, `tasks.md`가 있습니다.
* [ ] `plan.md`에 Team Standard 표가 있습니다.
* [ ] `tasks.md`가 team starter 복사로 시작하고 Team Check로 끝납니다.

## 막혔을 때

| 증상 | 방법 |
|---|---|
| Agent가 추가 질문을 함 | "REQUIREMENT.md의 범위 그대로 진행해 줘"라고 답합니다 |
| `plan.md`에 다른 기술이 적힘 | 손을 들어 주세요. 표준이 새는 사례이므로 함께 봅니다 |
| 31분이 지남 | `bash scripts/hol.sh checkpoint spec` |

---

[← 이전: 2. Harness 장착](02-harness.md) · [다음: 4. Implement →](04-implement.md)
