---
title: Team Harness HoL
description: GitHub Copilot과 Spec Kit으로 우리 팀의 outer harness를 만들어 적용해 보는 60분 Hands-on Lab
ms.date: 2026-12-09
ms.topic: tutorial
---

# Team Harness HoL

같은 요구사항을 두 번 실행합니다. 한 번은 비싼 model에 요구사항만 주고, 한 번은 경제적인
model에 Spec Kit 절차와 Team Plugin을 더해서. 비싼 model을 고르는 것보다 팀의 Harness를
잘 구성하는 쪽이 품질과 비용에서 유리하다는 것을 직접 확인합니다. 60분, 로그인부터
localhost 화면까지입니다.

> [!NOTE]
> 60분 과정으로 다시 구성하는 중인 초안입니다. Starter 골격과 Spec Kit preset은 아직 없습니다.

## 개념: Harness는 두 겹이다

Coding agent는 model만으로 일하지 않습니다. Model을 둘러싼 나머지 전부를 harness라고
부릅니다. 이 중 일부는 제품에 이미 들어 있고, 나머지는 쓰는 팀이 자기 system에 맞춰
쌓습니다.

![가운데 model, 그 바깥에 제품에 내장된 inner harness, 가장 바깥에 팀이 만드는 outer harness. Run A는 비싼 model과 inner harness까지, Run B는 경제적인 model에 outer harness까지 포함한다.](docs/images/harness-layers.svg)

| 층 | 누가 만드나 | 내용 | 팀이 바꿀 수 있나 |
|---|---|---|---|
| Model | Model 제공사 | 추론 | 고르기만 함. 비싼 것도, 경제적인 것도 |
| Inner harness | GitHub Copilot, Claude Code, Codex 같은 제품 | Agent loop, system prompt, 내장 tool, context 관리 | 아니오 |
| Outer harness | 우리 팀 | 절차, 표준, 골격, 검사, CI | 예 |

이 워크숍에서 만드는 Team Plugin은 outer harness 가운데 여러 repository에서 재사용하는
부분을 version을 붙여 배포하는 단위입니다. Spec Kit의 절차, 프로젝트별 spec, CI도 같은
층에 속합니다.

### Guide와 Sensor

Outer harness는 두 가지로 이루어집니다. Agent가 행동하기 전에 방향을 주는 guide와,
행동한 뒤에 결과를 확인해 위반 이유를 되돌려 주는 sensor입니다.

![Guide는 agent가 행동하기 전에 방향을 주고 Sensor는 행동 뒤에 결과를 확인해 위반 이유를 되돌려 준다. 사람은 반복되는 문제를 보고 Guide와 Sensor를 고친다.](docs/images/harness-guides-sensors.svg)

* **둘 다 있어야 합니다.** Sensor만 있으면 agent가 같은 실수를 되풀이하고, guide만 있으면 지켜졌는지 아무도 확인하지 않습니다.
* **빠른 검사는 앞에, 비싼 검사는 뒤에 둡니다.** 편집 직후에는 hook, 완료 전에는 Team Check와 test, 통합 후에는 CI입니다.
* **같은 문제가 반복되면 결과물이 아니라 harness를 고칩니다.** Profile에 한 줄을 더하거나 검사 항목을 늘리고 plugin version을 올립니다.

### 두 축으로 본 Team Plugin

Guide와 sensor는 다시 둘로 나뉩니다. Script가 결정적으로 처리하는 computational과 model의
판단에 기대는 inferential입니다. 아래 배치는 이 워크숍 구성에 맞춘 해석입니다.

| | Guide (행동 전) | Sensor (행동 뒤) |
|---|---|---|
| **Inferential** (model이 읽고 판단) | Team Profile, skill 본문, `.github/instructions`, Spec Kit의 constitution·spec·plan·tasks | Team Reviewer agent |
| **Computational** (script가 결정) | Starter template 복사, `tokens.css` asset, Spec Kit preset template | `pre_tool_guard.py`, `post_edit_check.py`, `check.py` 12항목, pytest, Vitest, CI |

### 이 harness가 다루는 범위

구조, 규칙, stack 같은 유지보수성과 architecture 적합성은 script로 잡습니다. 기능이
요구대로 동작하는지는 spec, 수용 기준 test, 사람의 확인에 여전히 기댑니다. Team Check
12/12는 기능 정확성의 보증이 아닙니다.

개념의 틀은 Birgitta Böckeler의
[Harness engineering for coding agent users](https://martinfowler.com/articles/harness-engineering.html)를
따랐습니다. 그림은 이 워크숍용으로 새로 그린 것이며, 원문에는 변경 lifecycle과 harness
template을 포함한 더 넓은 설명이 있습니다.

## 워크숍에서 하는 일

| | Run A | Run B |
|---|---|---|
| Model | GPT-6.1 Sol | MAI Code 2, effort High |
| 쓰는 층 | Model + inner harness | Model + inner harness + outer harness |
| 입력 | `REQUIREMENT.md` 그대로 | 같은 `REQUIREMENT.md` |
| 기술과 구조를 정하는 주체 | Agent | Team Profile |
| 확인 | 브라우저 화면 | 브라우저 화면, Team Check 12항목 |

### Model: 비싼 것을 고르기 전에 Harness를

| Model | Input | Output | 비고 |
|---|---|---|---|
| GPT-6.1 Sol | $2.00 | $10.00 | Run A |
| MAI Code 2 | $0.50 | $2.50 | Run B. 2027-05-17까지의 가격 |
| MAI Code 2 | $1.00 | $5.00 | 2027-05-17 이후 |

100만 token당 가격이며 [GitHub Docs의 가격표](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)
기준입니다. 1 AI credit은 0.01달러입니다.

두 Run을 세 가지로 비교합니다.

| 기준 | 재는 것 |
|---|---|
| 품질 | Team Check 12항목, 수용 기준 5개 통과 수 |
| 비용 | Run별로 쓴 AI credits |
| 속도 | 첫 요청부터 동작하는 화면까지 걸린 시간 |

> [!IMPORTANT]
> 아직 실측 전입니다. 단가는 Run B가 1/4이지만 Run B는 Spec Kit 단계와 effort High 때문에
> token을 더 쓰고 시간도 더 걸릴 수 있습니다. 리허설에서 Run마다 3회씩 재서 채웁니다.
> Model과 Harness를 함께 바꾸므로, 기여를 분리하려면 MAI Code 2에 Harness 없이 실행한
> 대조군을 하나 더 둡니다.

| 시간 | 단계 |
|---|---|
| 0–5 | [0. 환경 열기](labs/00-setup.md) |
| 5–15 | [1. Run A: Harness 없이 만들기](labs/01-run-a.md) |
| 15–20 | [2. Harness 장착](labs/02-harness.md) |
| 20–31 | [3. Specify → Plan → Tasks](labs/03-spec-plan-tasks.md) |
| 31–45 | [4. Implement](labs/04-implement.md) |
| 45–53 | [5. 확인과 비교](labs/05-verify.md) |
| 53–60 | [6. 표준이 바뀌면](labs/06-update.md) |

시간은 설계 목표이며 리허설 실측으로 조정합니다.

## Team Plugin 구성

[`plugins/team-web-standards`](plugins/team-web-standards/)에 있습니다.

| 종류 | 이름 | 역할 |
|---|---|---|
| Skill | `team-standards` | Stack, 구조, port, 오류 형식을 값으로 고정한 profile |
| Skill | `team-starter` | 골격 template 복사 |
| Skill | `team-ui` | Design system. Token, component style, page pattern, 검토 checklist |
| Skill | `team-check` | 12항목 검사. `/team-check` |
| Instructions | `team-backend`, `team-frontend` | 경로별 code 규칙 |
| Agent | Team Reviewer | Profile 기준 read-only 검토 |
| Hook | `sessionStart`, `preToolUse`, `postToolUse` | Profile 주입, 차단, 편집 직후 검사 |

형식은 [github/awesome-copilot](https://github.com/github/awesome-copilot)의 작성 지침을 따릅니다.

## 시작하기

참가자는 [labs/README.md](labs/README.md)부터 따라 합니다.

진행자는 다음 문서를 먼저 봅니다.

* [Codespaces prebuild 구성](facilitator/codespaces-prebuild.md)
* [Plugin 구성과 작성 기준](plugins/team-web-standards/README.md)

## Repository 구조

```text
labs/                        60분 단계별 guide
plugins/team-web-standards/  Team Plugin
facilitator/                 진행자용 문서
docs/images/                 개념 도식
.github/plugin/              Marketplace catalog
```

실습 workspace는 별도의 starter repository입니다. Guide와 plugin source를 workspace에
두면 Run A의 agent가 읽을 수 있어 비교가 성립하지 않기 때문입니다.

## 참고 자료

* [Harness engineering for coding agent users](https://martinfowler.com/articles/harness-engineering.html), Birgitta Böckeler
* [GitHub Spec Kit](https://github.com/github/spec-kit)
* [github/awesome-copilot](https://github.com/github/awesome-copilot)
* [Agent plugins in VS Code](https://code.visualstudio.com/docs/agent-customization/agent-plugins)

## License

[MIT License](LICENSE)
