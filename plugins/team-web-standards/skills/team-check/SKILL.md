---
name: team-check
description: 'Runs the 12-item Team Web Standards conformance check and reports a pass/fail scorecard. Use when asked to run /team-check, verify that a web app follows team standards, finish the last task of a Spec Kit tasks.md, compare two generated apps, or confirm the project still matches the standard after a plugin update.'
license: MIT
---

# Team Check

프로젝트가 팀 표준에 맞는지 script로 판정합니다. 판정은 이 skill의 script가 하고,
model은 결과를 그대로 전달합니다.

## When to Use This Skill

- 사용자가 `/team-check`를 실행했을 때
- `tasks.md`의 마지막 검증 task를 수행할 때
- 구현이 끝나 완료를 보고하기 전
- Plugin update 뒤 프로젝트가 여전히 표준과 맞는지 확인할 때

## Prerequisites

- Python 3.12 이상
- `--run-tests`를 쓸 때는 `uv`와 Node.js 22 이상

## Step-by-Step Workflows

### 검사 실행

1. Repository root에서 이 skill의 script를 실행합니다.
   ```bash
   python3 <이 skill 폴더>/scripts/check.py . --run-tests
   ```
2. 출력된 표와 `Team Check: N/12`를 수정 없이 그대로 보여 줍니다.
3. 실패 항목이 있으면 항목 번호와 script가 알려 준 이유를 그대로 전달합니다.
4. 사용자가 고쳐 달라고 요청한 경우에만 실패 항목을 고치고 다시 실행합니다.

### 두 결과 비교

1. 각 폴더에 대해 script를 따로 실행합니다.
2. 두 scorecard를 나란히 보여 줍니다.

## Gotchas

- **점수를 추정하거나 직접 세지 않습니다.** Script 출력만이 결과입니다.
- **검사를 통과시키려고 script나 test를 고치지 않습니다.** 고칠 대상은 프로젝트 code입니다.
- **Script를 실행하지 못했다면 통과가 아닙니다.** 실행하지 못한 이유를 보고합니다.
- Token 불일치는 `team-ui` skill의 token 동기화 절차로 해결합니다.

## Troubleshooting

| 문제 | 해결 |
|---|---|
| `python3`가 없음 | `python`으로 다시 실행합니다 |
| `--run-tests`에서 test 도구가 없음 | `--run-tests` 없이 실행하고 11번은 정적 검사만 했다고 알립니다 |

## References

- [scripts/check.py](scripts/check.py): 12항목 판정 script
- `team-standards` skill의 `references/team-profile.md`: 검사 기준의 원본
