---
name: team-standards
description: 'Team Web Standards profile that fixes the tech stack, folder structure, ports, error contract, and UI rules for team web applications. Use when choosing a framework or library, writing or reviewing plan.md and tasks.md (/speckit-plan, /speckit-tasks), designing architecture for a new web app or feature, or deciding whether code follows the team standard.'
license: MIT
---

# Team Web Standards

팀 web application의 기술 선택을 값으로 고정한 profile입니다. 이 skill이 적용되는
작업에서는 기술을 새로 고르지 않고 profile의 값을 그대로 씁니다.

## When to Use This Skill

- Framework, library, database, port, 폴더 구조를 정해야 할 때
- `/speckit-plan`으로 `plan.md`를 쓰거나 검토할 때
- `/speckit-tasks`로 작업을 나눌 때
- 기존 code가 팀 표준에 맞는지 질문을 받았을 때

## Step-by-Step Workflows

### Plan에 표준 반영하기

1. [references/team-profile.md](references/team-profile.md)를 읽습니다.
2. `plan.md`에 `Team Standard` 표를 만들고 profile의 값을 그대로 옮깁니다.
3. 요구사항이 profile과 충돌하면 임의로 바꾸지 않고 충돌 내용을 plan에 적은 뒤 사용자에게 묻습니다.
4. Profile에 없는 결정은 `가정`으로 표시합니다.

### Tasks에 표준 반영하기

1. 첫 task는 `team-starter` skill로 골격을 복사하는 작업입니다.
2. 수용 기준 하나에 test task 하나를 둡니다.
3. 마지막 task는 `team-check` skill 실행입니다.

## Gotchas

- **Stack을 추천하거나 비교하지 않습니다.** Profile에 값이 있으면 그 값이 답입니다.
- **Profile의 값을 요약하며 바꾸지 않습니다.** Port, 경로, error 형식은 글자 그대로 옮깁니다.
- `spec.md`에는 기술 이름을 쓰지 않습니다. 기술 결정은 `plan.md`부터입니다.

## References

- [references/team-profile.md](references/team-profile.md): 고정 값 전체
- `team-starter` skill: 골격 복사
- `team-ui` skill: 화면 규칙
- `team-check` skill: 12항목 검사
