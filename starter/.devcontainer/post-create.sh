#!/usr/bin/env bash
# 참가자가 Codespace를 만든 직후 실행됩니다. Prebuild에 포함되지 않으므로 가볍게 유지합니다.
set -euo pipefail

chmod +x scripts/*.sh 2>/dev/null || true
# park가 되돌아갈 기준 commit
git rev-parse HEAD > "$HOME/.hol-base"

echo
echo "준비됐습니다. Terminal에서 다음을 실행하세요."
echo "  bash scripts/hol.sh doctor"
