#!/usr/bin/env bash
# Prebuild를 만들 때 한 번 실행됩니다. 느린 도구 설치는 모두 여기에 둡니다.
set -euo pipefail

SPECKIT_VERSION="${HOL_SPECKIT_VERSION:-v1.2.5}"
COPILOT_CLI_VERSION="${HOL_COPILOT_CLI_VERSION:-latest}"
export PATH="$HOME/.local/bin:$PATH"

echo "==> uv"
if command -v pipx >/dev/null 2>&1; then
  pipx install uv
else
  python3 -m pip install --user uv
fi

echo "==> Spec Kit (specify CLI ${SPECKIT_VERSION})"
uv tool install specify-cli --force \
  --from "git+https://github.com/github/spec-kit.git@${SPECKIT_VERSION}"

echo "==> GitHub Copilot CLI (${COPILOT_CLI_VERSION})"
npm install -g "@github/copilot@${COPILOT_CLI_VERSION}"

echo "==> versions"
node -v
python3 --version
uv --version
specify --version
copilot --version || true
