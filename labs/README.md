---
title: Team Harness HoL (60분)
description: 같은 요구사항을 Harness 없이 한 번, Spec Kit과 Team Plugin으로 한 번 실행해 결과를 비교하는 60분 실습
---

# Team Harness HoL (60분)

같은 요구사항을 두 번 실행합니다. Run A는 비싼 model에 요구사항만 주고, Run B는
경제적인 model에 Spec Kit 절차와 Team Plugin을 더합니다. 품질, 비용, 속도를 비교합니다.

| | Model | Harness |
|---|---|---|
| Run A | GPT-6.1 Sol | 없음 |
| Run B | MAI Code 2, effort High | Spec Kit + Team Plugin |

> [!IMPORTANT]
> 초안입니다. 시간은 설계 목표이며 리허설 실측으로 조정합니다.
> 아래 [이 Lab이 전제하는 것](#이-lab이-전제하는-것)이 준비돼야 그대로 동작합니다.

Harness가 무엇이고 왜 두 번 실행하는지는 [repository README의 개념 설명](../README.md#개념-harness는-두-겹이다)에 있습니다.

## 진행 순서

| 시간 | 단계 | 하는 일 | 끝났을 때 |
|---|---|---|---|
| 0–5 | [0. 환경 열기](00-setup.md) | Codespace 생성, Chat 준비 | `doctor` 결과 OK |
| 5–15 | [1. Run A](01-run-a.md) | 비싼 model에 요구사항만 주고 만들기 | 화면 캡처 1장, 결과 보관 |
| 15–20 | [2. Harness 장착](02-harness.md) | Team Plugin 설치, Spec Kit 초기화, model 전환 | 팀 constitution 5개 조항 |
| 20–31 | [3. Specify → Plan → Tasks](03-spec-plan-tasks.md) | Spec Kit 명령 3개 | `spec.md`, `plan.md`, `tasks.md` |
| 31–45 | [4. Implement](04-implement.md) | 구현 실행, Plugin 살펴보기 | tasks 전부 체크 |
| 45–53 | [5. 확인과 비교](05-verify.md) | 브라우저 확인, Team Check, 품질·비용·속도 비교 | 12/12, 결과 카드 |
| 53–60 | [6. 표준이 바뀌면](06-update.md) | Plugin update 반영, 정리 | 전원 화면이 함께 변경 |

## 창 두 개로 진행합니다

| 창 | 무엇 | 왜 |
|---|---|---|
| 브라우저 탭 | 이 guide | 보면서 따라 합니다 |
| Codespace | 실습 workspace (starter repo) | Agent가 일하는 곳 |

이 guide는 workspace 안에 두지 않습니다. Agent가 guide나 팀 표준을 미리
읽으면 Run A가 "Harness 없음"이 아니게 되기 때문입니다.

## 내 결과 카드

진행하면서 채웁니다. 5단계에서 옆자리와 비교합니다.

| 항목 | Run A | Run B |
|---|---|---|
| Model | GPT-6.1 Sol | MAI Code 2 |
| Output 단가 (100만 token) | $10.00 | $2.50 |
| Frontend / Backend 기술 | | |
| 실행 주소 (port) | | |
| 최상위 폴더 구조 | | |
| 잘못된 입력의 오류 표시 방식 | | |
| Test 개수 | | |
| 수용 기준 통과 | /5 | /5 |
| Team Check 점수 | /12 | /12 |
| 소요 시간 | | |
| 사용한 AI credits | | |

## 막혔을 때

| 상황 | 방법 |
|---|---|
| 3단계가 끝나지 않았는데 31분이 지남 | `bash scripts/hol.sh checkpoint spec` |
| 4단계가 끝나지 않았는데 45분이 지남 | `bash scripts/hol.sh checkpoint app` |
| 명령이나 Plugin이 보이지 않음 | Command Palette에서 `Developer: Reload Window` 실행 후 새 Chat |
| 그 밖의 문제 | 손을 들어 주세요. 각 단계 문서 끝의 "막혔을 때"도 참고합니다 |

Checkpoint로 합류해도 실습 목표는 같습니다. 놓친 단계는 끝난 뒤 다시 해 볼 수 있습니다.

## 이 Lab이 전제하는 것

* Clean starter repo와 Codespaces prebuild ([facilitator/codespaces-prebuild.md](../facilitator/codespaces-prebuild.md))
* `team-web-standards` plugin이 marketplace에 게시돼 있음
* Starter repo에 `REQUIREMENT.md`와 `scripts/hol.sh`가 있음
* Checkpoint용 `cp-spec`, `cp-app` branch가 starter repo에 있음
