---
title: Starter repository source
description: 60분 HoL 참가자가 Codespace로 여는 clean starter repository의 원본
---

# Starter repository source

이 폴더의 내용을 별도 repository의 root로 옮겨 참가자용 starter repository를 만듭니다.
이 workshop repository 안에서는 동작하지 않습니다.

| 파일 | 역할 |
|---|---|
| `.devcontainer/` | Codespaces prebuild 구성 |
| `scripts/hol.sh` | 점검, 시간 기록, Run A 보관, 초기화, 비교, checkpoint |
| `REQUIREMENT.md` | 두 Run의 공통 입력 |

Starter repository에는 Harness, plugin source, lab guide를 두지 않습니다. Run A가
"Harness 없음"이 되려면 workspace에 팀 표준이 없어야 합니다. 이 `README.md`도 옮기지
않습니다.

설정 순서와 점검 항목은 [facilitator/codespaces-prebuild.md](../facilitator/codespaces-prebuild.md)에 있습니다.
