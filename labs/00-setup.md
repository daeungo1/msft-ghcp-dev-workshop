---
title: 0. 환경 열기 (5분)
description: Starter repo에서 Codespace를 만들고 Copilot Chat을 Agent mode로 준비합니다
---

# 0. 환경 열기 (5분)

| 항목 | 내용 |
|---|---|
| 시간 | 0–5분 |
| 하는 일 | Codespace 생성, Chat 준비, 점검 |
| 끝났을 때 | `doctor` 결과가 OK |

## 0-1. Codespace 만들기 (2분)

1. GitHub에 로그인합니다.
2. 강사가 알려 준 starter repo 주소를 엽니다.
3. **Code** → **Codespaces** → **Create codespace on main**을 선택합니다.

> [!IMPORTANT]
> **Use this template**이나 **Fork**를 누르지 않습니다. 미리 만들어 둔 환경(prebuild)은
> 이 repo에서 직접 Codespace를 만들 때만 적용됩니다.

Codespace가 열리면 `REQUIREMENT.md`가 자동으로 보입니다. 아직 Chat에 입력하지 않습니다.

## 0-2. Copilot Chat 준비 (2분)

1. Chat 창을 엽니다.
2. Mode를 **Agent**로 바꿉니다.
3. Model을 **GPT-6.1 Sol**로 고릅니다. Run A는 이 model로 진행합니다.

> [!NOTE]
> Model 목록에 GPT-6.1 Sol이 없으면 강사에게 알려 주세요. Plan이나 조직의 model 정책에 따라 보이지 않을 수 있습니다.

## 0-3. 점검 (1분)

Terminal에서 실행합니다.

```bash
bash scripts/hol.sh doctor
```

다음과 비슷하게 나오면 준비가 끝났습니다. Version 숫자는 다를 수 있습니다.

```text
도구
  OK    git      git version 2.x
  OK    node     v22.x
  OK    python3  Python 3.12.x
  OK    uv       uv 0.x
  OK    specify  1.2.5
Harness 상태
  없음. Run A를 시작할 수 있습니다.
  Plugin: team-web-standards 미설치
결과: OK
```

## 확인

* [ ] `결과: OK`가 보입니다.
* [ ] Harness 상태가 `없음`입니다.
* [ ] Chat이 Agent mode이고 model이 GPT-6.1 Sol입니다.

## 막혔을 때

| 증상 | 방법 |
|---|---|
| Codespace 생성에 2분 넘게 걸림 | Prebuild가 적용되지 않은 경우입니다. 기다리면서 강사에게 알려 주세요 |
| Chat에 로그인 요청이 뜸 | 안내대로 GitHub 계정으로 로그인합니다. Copilot 사용 권한이 없다고 나오면 강사에게 알려 주세요 |
| `doctor`가 FAIL | 출력 내용을 강사에게 보여 주세요 |

---

[← 목차](README.md) · [다음: 1. Run A →](01-run-a.md)
