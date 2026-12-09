---
title: 2. Harness 장착 (5분)
description: Team Plugin을 설치하고 Spec Kit을 팀 preset과 함께 초기화합니다
---

# 2. Harness 장착 (5분)

| 항목 | 내용 |
|---|---|
| 시간 | 15–20분 |
| 하는 일 | Plugin 설치 1회, 초기화 명령 1줄, model 전환 |
| 끝났을 때 | 팀 constitution 5개 조항, Chat에 `speckit-*`와 `team-check` 명령 |

## 이 단계에서 보는 것

팀의 개발 방식이 문서가 아니라 설치하는 package로 온다는 점입니다.

## 2-1. Team Plugin 설치 (3분)

1. Command Palette에서 **Chat: Open Customizations**를 실행합니다.
2. **Plugins** → **Browse** → **Configure Marketplaces** → **Add Marketplace**를 선택합니다.
3. 강사가 알려 준 marketplace 주소를 입력합니다.
4. Browse로 돌아가 `team-web-standards`를 열고 **Install**을 선택합니다.
5. 신뢰 확인 창이 뜨면 출처를 확인하고 승인합니다.

> [!NOTE]
> Plugin은 skills, agent, hooks를 설치합니다. 실제 업무에서는 설치 전에
> `plugin.json`과 hook script를 검토합니다. 4단계에서 함께 열어 봅니다.

## 2-2. Spec Kit 초기화 (1분)

```bash
bash scripts/hol.sh init
```

이 명령은 두 가지를 합니다.

```text
specify init --here --force --integration copilot --script sh   # Spec Kit 절차 설치
specify preset add --dev <plugin>/speckit-preset                # 팀 template 배치
```

## 2-3. 설치된 것 확인 (1분)

1. `.specify/memory/constitution.md`를 엽니다. 팀이 정한 조항 5개가 있습니다.

   | 조항 | 내용 |
   |---|---|
   | 1 | 팀 표준 stack만 사용한다 |
   | 2 | 정해진 폴더 구조를 따른다 |
   | 3 | 오류 응답 형식은 하나다 |
   | 4 | UI는 팀 token과 공통 shell로 만든다 |
   | 5 | 수용 기준 하나에 test 하나를 둔다 |

2. 새 Chat을 열고 입력창에 `/`를 입력합니다. `speckit-specify`, `speckit-plan`,
   `speckit-tasks`, `speckit-implement`, `team-check`가 보입니다.

Constitution은 여러분이 만들지 않았습니다. 팀이 정한 것이 놓였습니다.

## 2-4. Model 바꾸기 (30초)

Chat의 model을 **MAI Code 2**로 바꾸고 effort를 **High**로 둡니다. Run B는 이 model로
진행합니다. Token 단가가 GPT-6.1 Sol의 1/4입니다.

> [!NOTE]
> 비싼 model을 고르는 대신 경제적인 model에 팀의 Harness를 더하면 어떤 결과가 나오는지
> 보는 것이 Run B입니다.

## 확인

* [ ] Customizations의 Plugins에 `team-web-standards`가 Enabled로 보입니다.
* [ ] `constitution.md`에 조항 5개가 있습니다.
* [ ] `/` 목록에 `speckit-*`와 `team-check`가 있습니다.
* [ ] Model이 MAI Code 2, effort가 High입니다.

## 막혔을 때

| 증상 | 방법 |
|---|---|
| 명령이 `/` 목록에 없음 | `Developer: Reload Window` 실행 후 새 Chat |
| Marketplace 추가가 거부됨 | 조직 정책일 수 있습니다. 강사가 대체 설치 방법을 안내합니다 |
| `init`이 Plugin을 찾지 못함 | 2-1의 Install이 끝났는지 확인한 뒤 다시 실행합니다 |

---

[← 이전: 1. Run A](01-run-a.md) · [다음: 3. Specify → Plan → Tasks →](03-spec-plan-tasks.md)
