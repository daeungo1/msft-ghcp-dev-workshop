#!/usr/bin/env bash
# Team Harness HoL helper
# Usage: bash scripts/hol.sh doctor | start <name> | stop <name> | park <name> | init | compare <a> <b> | checkpoint <name>
set -euo pipefail

ROOT="$(git rev-parse --show-toplevel)"
cd "$ROOT"
RUNS="${HOL_RUNS_DIR:-$(dirname "$ROOT")/_hol-runs}"
PLUGIN="${HOL_PLUGIN:-team-web-standards}"
TIMES="${HOL_TIMES_DIR:-$HOME/.hol-times}"
export PATH="$HOME/.local/bin:$PATH"

plugin_dir() {
  # VS Code와 Copilot CLI가 plugin을 두는 위치가 version마다 달라 이름으로 찾습니다.
  find "$HOME/.copilot" -type d -name "$PLUGIN" -path '*installed-plugins*' 2>/dev/null | head -1
}

run_dir() {
  case "$1" in
    .|/*) printf '%s\n' "$1" ;;
    *) printf '%s\n' "$RUNS/$1" ;;
  esac
}

doctor() {
  local failed=0 t
  echo "도구"
  for t in git node python3 uv specify; do
    if command -v "$t" >/dev/null 2>&1; then
      printf '  OK    %-8s %s\n' "$t" "$("$t" --version 2>&1 | head -1)"
    else
      printf '  FAIL  %-8s 없음\n' "$t"; failed=1
    fi
  done
  if command -v copilot >/dev/null 2>&1; then
    printf '  OK    %-8s %s\n' copilot "$(copilot --version 2>&1 | head -1)"
  else
    printf '  INFO  %-8s 없음 (VS Code에서 plugin을 설치하면 없어도 됩니다)\n' copilot
  fi
  if command -v node >/dev/null 2>&1; then
    [ "$(node -p 'process.versions.node.split(".")[0]')" -ge 22 ] || { echo "  FAIL  Node.js 22 이상이 필요합니다"; failed=1; }
  fi
  if command -v python3 >/dev/null 2>&1; then
    python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3, 12) else 1)' || { echo "  FAIL  Python 3.12 이상이 필요합니다"; failed=1; }
  fi

  echo "Harness 상태"
  local found="" p
  for p in .github/copilot-instructions.md AGENTS.md .github/skills .github/agents .github/instructions .specify; do
    [ -e "$p" ] && found="$found $p"
  done
  if [ -z "$found" ]; then
    echo "  없음. Run A를 시작할 수 있습니다."
  else
    echo "  장착됨:$found"
  fi
  if [ -n "$(plugin_dir)" ]; then
    echo "  Plugin: $PLUGIN 설치됨"
  else
    echo "  Plugin: $PLUGIN 미설치"
  fi

  if [ "$failed" -eq 0 ]; then echo "결과: OK"; else echo "결과: FAIL. 강사에게 알려 주세요."; return 1; fi
}

fmt_elapsed() {
  local name="$1" from to
  [ -f "$TIMES/$name.start" ] && [ -f "$TIMES/$name.stop" ] || { printf '기록 없음'; return; }
  from="$(cat "$TIMES/$name.start")"; to="$(cat "$TIMES/$name.stop")"
  printf '%d분 %02d초' $(( (to - from) / 60 )) $(( (to - from) % 60 ))
}

start() {
  local name="${1:-}"
  [ -n "$name" ] || { echo "Usage: hol.sh start <name>   예: hol.sh start run-a"; return 2; }
  mkdir -p "$TIMES"
  date +%s > "$TIMES/$name.start"
  rm -f "$TIMES/$name.stop"
  echo "$name 시간 기록을 시작했습니다. 지금 Chat에 요청을 보내세요."
}

stop() {
  local name="${1:-}"
  [ -n "$name" ] || { echo "Usage: hol.sh stop <name>   예: hol.sh stop run-a"; return 2; }
  [ -f "$TIMES/$name.start" ] || { echo "$name 의 시작 기록이 없습니다. hol.sh start $name 을 먼저 실행하세요."; return 1; }
  date +%s > "$TIMES/$name.stop"
  echo "$name 소요 시간: $(fmt_elapsed "$name")"
}

park() {
  local name="${1:-}"
  [ -n "$name" ] || { echo "Usage: hol.sh park <name>   예: hol.sh park run-a"; return 2; }
  local dest="$RUNS/$name"
  [ ! -e "$dest" ] || { echo "$dest 가 이미 있습니다. 다른 이름을 쓰세요."; return 1; }
  mkdir -p "$dest"

  # 추적되지 않는 항목은 옮기고, repo에 원래 있던 항목은 복사한 뒤 원래대로 되돌립니다.
  local e
  shopt -s dotglob nullglob
  for e in *; do
    [ "$e" = ".git" ] && continue
    if [ -n "$(git ls-files -- "$e" | head -1)" ]; then
      cp -a "$e" "$dest/"
    else
      mv "$e" "$dest/"
    fi
  done
  shopt -u dotglob nullglob

  local base
  base="$(cat "$HOME/.hol-base" 2>/dev/null || git rev-parse HEAD)"
  git reset --quiet --hard "$base"
  git clean --quiet -fdx

  echo "옮겼습니다: $dest"
  echo "Workspace는 처음 상태로 돌아왔습니다."
  echo "Run A의 서버가 아직 켜져 있으면 해당 terminal에서 Ctrl+C로 종료하세요."
}

init() {
  specify init --here --force --integration copilot --script sh
  local pdir
  pdir="$(plugin_dir)"
  if [ -z "$pdir" ]; then
    echo "Plugin $PLUGIN 을 찾지 못했습니다. Lab 2의 설치를 먼저 끝낸 뒤 다시 실행하세요."
    return 1
  fi
  if [ -d "$pdir/speckit-preset" ]; then
    specify preset add --dev "$pdir/speckit-preset"
    echo "Team preset을 배치했습니다. .specify/memory/constitution.md 를 열어 보세요."
  else
    echo "Plugin에 speckit-preset 이 없습니다. 강사에게 알려 주세요."
    return 1
  fi
}

compare() {
  local a="${1:-}" b="${2:-}"
  [ -n "$a" ] && [ -n "$b" ] || { echo "Usage: hol.sh compare <a> <b>   예: hol.sh compare run-a ."; return 2; }
  local pdir check
  pdir="$(plugin_dir)"
  check="$pdir/skills/team-check/scripts/check.py"
  [ -n "$pdir" ] && [ -f "$check" ] || { echo "Team Check script를 찾지 못했습니다. Plugin 설치를 확인하세요."; return 1; }
  local d
  for d in "$a" "$b"; do
    echo "== $d"
    python3 "$check" "$(run_dir "$d")" || true
  done
  echo
  echo "소요 시간"
  echo "  run-a  $(fmt_elapsed run-a)"
  echo "  run-b  $(fmt_elapsed run-b)"
  echo "비용(AI credits)은 Copilot 사용량 화면에서 확인해 결과 카드에 적습니다."
}

checkpoint() {
  local name="${1:-}"
  [ -n "$name" ] || { echo "Usage: hol.sh checkpoint spec|app"; return 2; }
  if [ -n "$(git status --porcelain)" ]; then
    git stash push --quiet -u -m "before-checkpoint-$name"
    echo "지금까지의 변경은 stash에 보관했습니다."
  fi
  git fetch --quiet origin "cp-$name"
  git checkout --quiet -B "work/cp-$name" FETCH_HEAD
  echo "cp-$name 상태에서 이어서 진행하세요."
}

cmd="${1:-}"
shift || true
case "$cmd" in
  doctor) doctor ;;
  start) start "$@" ;;
  stop) stop "$@" ;;
  park) park "$@" ;;
  init) init ;;
  compare) compare "$@" ;;
  checkpoint) checkpoint "$@" ;;
  *) echo "Usage: bash scripts/hol.sh doctor | start <name> | stop <name> | park <name> | init | compare <a> <b> | checkpoint <name>"; exit 2 ;;
esac
