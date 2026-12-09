---
title: team-web-standards
description: 팀 web application 표준을 GitHub Copilot에 설치하는 Agent Plugin. 60분 HoL용 lite 구성
---

# team-web-standards

팀 web application의 stack, 구조, 화면, 오류 형식을 값으로 고정하고, 지켜졌는지를
script로 판정하는 Agent Plugins 1.0 package입니다. Spec Kit과 함께 씁니다. Spec Kit이
무엇을 만들지를, 이 plugin이 어떻게 만들지를 고정합니다.

## 구성

| 종류 | 이름 | 하는 일 | 성격 |
|---|---|---|---|
| Skill | [`team-standards`](skills/team-standards/) | 고정 값 profile. Plan과 tasks에 반영 | 안내 |
| Skill | [`team-starter`](skills/team-starter/) | 골격 template 복사 | 안내 |
| Skill | [`team-ui`](skills/team-ui/) | Design system. Token, component style, page pattern, 검토 checklist | 안내 |
| Skill | [`team-check`](skills/team-check/) | 12항목 검사. `/team-check` | 강제 |
| Instructions | [`team-backend`, `team-frontend`](skills/team-starter/templates/starter/.github/instructions/) | 경로별 code 규칙. 골격과 함께 프로젝트에 복사됨 | 안내 |
| Agent | [`Team Reviewer`](com.github.copilot/agents/team-reviewer.agent.md) | Profile 기준 read-only review | 독립 검토 |
| Hook | [`sessionStart`, `preToolUse`, `postToolUse`](com.github.copilot/hooks/) | Profile 주입, 보호 파일·위험 명령 차단, 편집 직후 검사 | 강제 |

## 우리 팀 값으로 바꾸기

| 바꾸려는 것 | 고칠 곳 |
|---|---|
| Stack, port, 오류 형식 | `skills/team-standards/references/team-profile.md` |
| 골격 code | `skills/team-starter/templates/starter/` |
| 색, 간격, 글자 | `skills/team-ui/assets/tokens.css` |
| Component 모양 | `skills/team-ui/assets/components.css` |
| 화면 pattern, 검토 항목 | `skills/team-ui/references/` |
| 검사 항목 | `skills/team-check/scripts/check.py` |
| 편집 직후 규칙 | `com.github.copilot/hooks/post_edit_check.py` |

값을 바꾼 뒤 `plugin.json`과 marketplace의 version을 함께 올립니다.

## 작성 기준

[github/awesome-copilot](https://github.com/github/awesome-copilot)의 작성 지침을 따릅니다.

| 종류 | 따르는 규칙 |
|---|---|
| Plugin | `$schema`는 Agent Plugins 1.0.0. `name`은 폴더 이름과 같음. Skill은 `skills/`, Copilot 전용 구성은 `com.github.copilot/` |
| Skill | `name`은 폴더 이름과 같은 소문자 hyphen. `description`은 무엇을 하는지와 언제 쓰는지를 함께 적음. 본문은 When to Use, Workflows, Gotchas 순서. 그대로 쓰는 파일은 `assets/`, 고쳐 쓰는 골격은 `templates/`, 실행 파일은 `scripts/` |
| Instructions | `description`과 `applyTo` 필수. 명령형 문장, good/bad example, validation 절 |
| Agent | `description` 필수, 표시용 `name`, 최소 권한 `tools`. 파일 이름은 소문자 hyphen |
| Hook | `version: 1`. `bash`와 `powershell` 모두 제공. 차단은 stdout의 `permissionDecision`. 한 hook은 한 가지 일, 짧은 timeout |

두 가지는 의도적으로 다르게 했습니다.

* Agent에 `model`을 지정하지 않습니다. awesome-copilot은 지정을 강하게 권하지만, 이 workshop은 두 실행을 같은 model로 비교하고 model 선택을 session에 맡깁니다.
* 항상 적용할 규칙을 plugin의 instructions로 싣지 않습니다. awesome-copilot의 plugin은 agents, hooks, skills로 구성됩니다. Profile은 `sessionStart` hook으로 주입하고, 경로별 규칙은 표준 위치인 프로젝트의 `.github/instructions/`에 둡니다.

## 디자인 언어

`team-ui`의 디자인 언어는 [caldova-kr/microsoft-ignite-2026](https://caldova-kr.github.io/microsoft-ignite-2026/)
site의 방식을 이 워크숍의 web app에 맞게 옮긴 것입니다. 중립 회색 바탕에 accent 하나, 선과
글자로 만드는 구조, 절제된 motion, dark mode, 실패해도 내용이 보이는 구성을 따릅니다.
[예시 화면](skills/team-ui/references/example-list-create.html)을 browser로 열어 볼 수 있습니다.

## 검증

```bash
python -m unittest plugins/team-web-standards/tests/test_hooks.py -v
python plugins/team-web-standards/skills/team-check/scripts/check.py <project>
python scripts/validate-marketplace.py
```

## 아직 없는 것

* `skills/team-starter/templates/starter/`의 backend, frontend 골격 code
* Spec Kit preset (팀 constitution, plan과 tasks template)
