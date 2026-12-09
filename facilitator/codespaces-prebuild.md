---
title: Codespaces prebuild 구성
description: 60분 HoL용 starter repo의 devcontainer 구성, prebuild 설정 순서, 리허설 점검 항목
---

# Codespaces prebuild 구성

60분 안에 로그인부터 끝내려면 Codespace가 2분 안에 열려야 합니다. Starter repo에
prebuild를 걸어 도구 설치와 의존성 download를 미리 끝내 둡니다.

## 구성 파일

Starter repo에 다음 파일을 둡니다.

| 파일 | 실행 시점 | 하는 일 |
|---|---|---|
| `.devcontainer/devcontainer.json` | | Image, Node.js 22, port, extension, 설정 |
| `.devcontainer/on-create.sh` | Prebuild 생성 시 1회 | uv, Spec Kit, Copilot CLI 설치 |
| `.devcontainer/update-content.sh` | Prebuild 생성과 갱신 시 | Team starter 의존성을 cache에만 download |
| `.devcontainer/post-create.sh` | 참가자가 Codespace를 만든 직후 | 권한 설정, 기준 commit 기록, 안내 출력 |

Prebuild에 포함되는 것은 `onCreateCommand`와 `updateContentCommand`까지입니다.
`postCreateCommand`는 포함되지 않으므로 느린 작업을 두지 않습니다.

> [!NOTE]
> 기존 workshop repo의 `.devcontainer`는 설치 전체를 `postCreateCommand`에 두고
> 있어 prebuild를 걸어도 참가자마다 설치가 다시 실행됩니다. 새 구성은 이를 옮긴 것입니다.

## Starter repo에 두지 않는 것

Run A가 "Harness 없음"이 되려면 workspace에 다음이 없어야 합니다.

* `.github/copilot-instructions.md`, `AGENTS.md`, `.github/skills`, `.github/agents`, `.github/instructions`
* Plugin source, Team Check script, starter asset
* Lab guide. 참가자는 브라우저 탭으로 봅니다

`update-content.sh`는 starter asset을 임시 폴더에 받아 의존성만 cache에 채우고 지웁니다.

## Prebuild 설정 순서

1. Starter repo에서 **Settings** → **Codespaces** → **Set up prebuild**를 엽니다.
2. Branch는 `main`, 구성 파일은 `.devcontainer/devcontainer.json`을 고릅니다.
3. Trigger는 **On configuration change**를 고릅니다. 행사 전에는 수동으로 한 번 더 실행합니다.
4. Region은 참가자가 배정되는 곳만 남깁니다. Region마다 storage 비용이 붙습니다.
5. Template history는 기본값 2를 유지합니다.
6. 실패 알림에 본인을 추가합니다.
7. 저장하면 Actions에서 prebuild workflow가 실행됩니다. 끝날 때까지 기다립니다.

GitHub Actions가 repo에서 켜져 있어야 합니다.

## Plugin이나 starter asset을 바꿨을 때

Starter asset은 marketplace repo에 있으므로 그쪽을 바꿔도 starter repo의 prebuild는
자동으로 갱신되지 않습니다. Starter asset의 lock file을 바꿨다면 starter repo의
prebuild를 수동으로 다시 실행합니다.

## 리허설 점검

Admin이 아닌 계정으로 확인합니다. 본인 계정에서는 보이지 않는 문제가 여기서 나옵니다.

| 항목 | 확인 방법 | 안 되면 |
|---|---|---|
| Prebuild 적용 | Codespace 생성 화면에 prebuild 표시가 있고 2분 안에 열림 | Prebuild workflow 성공 여부, region, machine type 확인 |
| 참가자 계정으로 생성 가능 | 쓰기 권한 없는 계정으로 **Create codespace on main** | Repo 공개 범위, 참가자 계정 유형과 조직의 Codespaces 정책 확인 |
| 도구 | `bash scripts/hol.sh doctor`가 OK | `on-create.sh` log 확인 |
| 의존성 cache | Lab 4에서 설치가 수 초 안에 끝남 | `update-content.sh` log에 `skip`이 있는지 확인 |
| Harness 없음 | `doctor`의 Harness 상태가 `없음` | Starter repo에 섞여 들어간 파일 제거 |
| Port | `dev.sh` 실행 시 5173이 브라우저로 열림 | `portsAttributes` 확인 |
| Tool 승인 | Run A 동안 승인 클릭 횟수 | 자동 승인 설정을 `devcontainer.json`에 추가 |
| Machine type | 4-core에서 Lab 4 소요 시간 | 14분을 넘으면 범위를 줄이거나 starter asset을 늘림 |

## 행사 전 체크리스트

* [ ] 참가자 계정 유형 확인. 회사 관리 계정은 외부 repo에서 Codespace를 만들 수 없는 경우가 있습니다
* [ ] Codespaces 비용 주체 확인. 참가자 개인 무료 사용량으로 할지, 조직이 부담할지
* [ ] 전날 prebuild 수동 실행과 성공 확인
* [ ] 전날 새 계정으로 0단계부터 5단계까지 1회 통과
* [ ] Codespaces를 쓸 수 없는 참가자용 대체 경로 (Dev Container)
