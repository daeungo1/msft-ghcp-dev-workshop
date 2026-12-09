---
name: 'Team Web Standards Hooks'
description: 'Injects the team profile at session start, blocks destructive commands and edits to protected team assets, and reports standard violations right after each edit'
tags: ['team-standards', 'guardrails', 'sessionStart', 'preToolUse', 'postToolUse']
---

# Team Web Standards Hooks

Model이 기억해서 지키기를 기대하지 않고 script가 판정하는 세 가지 hook입니다.

| Event | Script | 하는 일 | 실패 시 |
|---|---|---|---|
| `sessionStart` | `session_context.py` | `team-profile.md`를 `additionalContext`로 주입 | 빈 응답. Session은 계속됨 |
| `preToolUse` | `pre_tool_guard.py` | 위험 명령과 보호 파일 편집을 `permissionDecision: deny`로 차단 | 이유를 Agent에게 전달 |
| `postToolUse` | `post_edit_check.py` | 방금 편집한 파일의 색상 literal, 직접 `fetch`, `any`, `HTTPException` 검사 | 위반 목록을 `additionalContext`로 전달 |

## 설계 원칙

- 한 hook은 한 가지 일만 하고 10초 안에 끝납니다. Test 실행, build, network 호출을 넣지 않습니다.
- Python 하나로 작성하고 `bash`와 `powershell` 항목 양쪽에서 같은 script를 부릅니다.
- `preToolUse`의 차단은 exit code가 아니라 stdout의 구조화된 응답으로 합니다. 이유가 Agent에게 전달돼 스스로 고칩니다.
- `toolArgs`는 JSON 문자열로 오므로 한 번 더 parse합니다.
- Script 오류는 작업을 막지 않습니다. 빈 응답을 돌려주고 전체 검사는 `team-check`와 CI가 맡습니다.

## 보호 대상

- `frontend/src/styles/`의 `tokens.css`, `base.css`, `components.css`: `team-ui` skill의 asset을 `cp`로 복사만 허용
- `.github/instructions/team-*.instructions.md`
- `.env`, database 파일, `.git/`, hook 설정

## Test

```bash
python -m unittest plugins/team-web-standards/tests/test_hooks.py -v
```

## 확인이 필요한 점

Hook의 실제 로딩과 `sessionStart`의 `additionalContext` 반영은 client마다 다릅니다.
VS Code와 Copilot CLI에서 각각 확인하고, hook이 실행되지 않는 client에서도
`team-check`와 CI가 같은 위반을 잡도록 유지합니다.
