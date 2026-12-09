#!/usr/bin/env bash
# Prebuild를 만들 때와 갱신할 때 실행됩니다.
# Team starter의 의존성을 uv cache와 npm cache에만 받아 둡니다.
# 표준 파일 자체는 workspace에 남기지 않습니다. Run A의 Agent가 읽으면 안 되기 때문입니다.
set -euo pipefail

REPO="${HOL_MARKETPLACE_REPO:-daeungo1/msft-ghcp-dev-workshop}"
REF="${HOL_MARKETPLACE_REF:-main}"
ASSET="${HOL_STARTER_ASSET:-plugins/team-web-standards/skills/team-starter/templates/starter}"
export PATH="$HOME/.local/bin:$PATH"

WARM="$(mktemp -d)"
trap 'rm -rf "$WARM"' EXIT

echo "==> dependency cache 준비: ${REPO}@${REF}"
if ! git clone --quiet --depth 1 --branch "$REF" "https://github.com/${REPO}.git" "$WARM/src"; then
  echo "skip: marketplace repo를 가져오지 못했습니다. Lab 4에서 설치 시간이 늘어납니다."
  exit 0
fi
if [ ! -d "$WARM/src/$ASSET" ]; then
  echo "skip: ${ASSET} 가 아직 없습니다. starter asset을 추가한 뒤 prebuild를 다시 실행하세요."
  exit 0
fi

if [ -f "$WARM/src/$ASSET/backend/uv.lock" ]; then
  (cd "$WARM/src/$ASSET/backend" && uv sync --frozen)
fi
if [ -f "$WARM/src/$ASSET/frontend/package-lock.json" ]; then
  (cd "$WARM/src/$ASSET/frontend" && npm ci --no-audit --no-fund)
fi
echo "==> cache 준비 완료"
