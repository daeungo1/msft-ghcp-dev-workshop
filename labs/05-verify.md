---
title: 5. 확인과 비교 (8분)
description: 브라우저에서 결과를 확인하고 Team Check 점수로 Run A와 Run B를 비교합니다
---

# 5. 확인과 비교 (8분)

| 항목 | 내용 |
|---|---|
| 시간 | 45–53분 |
| 하는 일 | App 실행, Team Check, 품질·비용·속도 비교 |
| 끝났을 때 | Run B 12/12, 결과 카드 완성 |

## 5-1. 실행해서 보기 (3분)

```bash
bash scripts/dev.sh
```

화면이 뜨면 새 Terminal에서 시간 기록을 멈춥니다.

```bash
bash scripts/hol.sh stop run-b
```

브라우저가 자동으로 열립니다. 열리지 않으면 **Ports** 탭에서 5173을 엽니다.
VS Code desktop에서는 `http://localhost:5173`입니다.

Run A에서 했던 것과 같은 동작을 해 봅니다.

1. 공지가 없을 때의 안내 문구를 확인합니다.
2. 공지를 하나 등록합니다. 목록 맨 위에 나타납니다.
3. 제목을 비우고 등록합니다. 오류가 정해진 형식으로 표시됩니다.
4. 새로 고침합니다. 공지가 남아 있습니다.

화면을 캡처합니다. Footer에 Plugin version이 보입니다. 창을 좁혀 보고, 제목 입력란에서
Tab으로 이동해 보세요. 좁은 화면과 keyboard 조작도 표준에 들어 있습니다.

## 5-2. Team Check (2분)

Chat에서 실행합니다.

```text
/team-check
```

12개 항목의 통과 여부와 점수가 나옵니다. 판정은 model이 아니라 script가 합니다.

## 5-3. Run A와 비교 (2분)

새 Terminal에서 실행합니다.

```bash
bash scripts/hol.sh compare run-a .
```

같은 script로 두 결과를 채점하고 두 Run의 소요 시간을 함께 보여 줍니다.
[결과 카드](README.md#내-결과-카드)의 나머지를 채웁니다.

| 기준 | 보는 것 |
|---|---|
| 품질 | Team Check 점수, 수용 기준 통과 수 |
| 비용 | Model 단가와 사용한 AI credits. Run B의 단가는 Run A의 1/4입니다 |
| 속도 | 첫 요청부터 동작하는 화면까지 걸린 시간 |

> [!NOTE]
> Run B는 단계가 많아 시간이 더 걸릴 수 있습니다. Run A의 결과를 팀 표준에 맞게 고치는 데
> 걸릴 시간까지 더해서 생각해 보세요.

## 5-4. 옆자리와 비교 (1분)

* Run A 캡처끼리 비교합니다.
* Run B 캡처끼리 비교합니다.

요구사항은 두 번 모두 같았습니다. Run B는 더 싼 model을 썼고, 달라진 것은 Harness입니다.

## 시간이 남으면: Team Reviewer

Chat의 agent 목록에서 **Team Reviewer**를 고르고 "이번 변경을 검토해 줘"라고 요청합니다.
구현한 Agent와 다른 맥락에서, 읽기 권한만으로 Team Profile 위반을 찾아 줍니다.

## 확인

* [ ] Run B의 Team Check가 12/12입니다.
* [ ] 결과 카드를 모두 채웠습니다.
* [ ] 옆자리의 Run B 화면이 내 것과 같습니다.

## 막혔을 때

| 증상 | 방법 |
|---|---|
| Team Check 8번 실패 | "team-ui의 asset 동기화를 실행해 줘"라고 요청합니다 |
| 12/12가 아님 | 실패 항목을 복사해 Chat에 "이 항목을 통과하도록 고쳐 줘"라고 요청합니다. 강제가 새는 것을 잡는 장면입니다 |
| Port 5173이 이미 사용 중 | Run A의 서버가 남아 있습니다. 해당 Terminal을 종료합니다 |
| `compare`가 run-a를 찾지 못함 | 1-4의 `park`를 건너뛴 경우입니다. Run B 점수만 기록합니다 |

---

[← 이전: 4. Implement](04-implement.md) · [다음: 6. 표준이 바뀌면 →](06-update.md)
