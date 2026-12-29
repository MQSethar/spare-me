#!/usr/bin/env bash
# Keep the real HOME and current project outside the test.
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
work="$(mktemp -d)"
trap 'rm -rf -- "$work"' EXIT
export HOME="$work" CODEX_HOME="$work/.codex" XDG_CONFIG_HOME="$work/.config"
cd "$work"
run() { node "$root/install.mjs" "$@"; }
reject() { if run "$@" >/dev/null 2>&1; then echo "Expected rejection for $*"; exit 1; fi; }
for tool in codex claude gemini opencode antigravity cursor copilot; do
  run "$tool" --preview >/dev/null
  reject "$tool" --check
  run "$tool"
  run "$tool"
  run "$tool" --check
  run "$tool" --remove
  reject "$tool" --check
done
file="$CODEX_HOME/AGENTS.md"
printf 'Keep this.\r\nNo final newline' > original
cp original "$file"
run codex
run codex
run codex --remove
cmp original "$file"
cp original "$CODEX_HOME/AGENTS.override.md"
run codex
cmp original "$file"
run codex --remove
cmp original "$CODEX_HOME/AGENTS.override.md"
rm "$CODEX_HOME/AGENTS.override.md"
run codex
sed -i 's/Brevity comes last/Brevity first/' "$file"
reject codex
reject codex --remove
rm "$file"
ln -s "$work/original" "$file"
reject codex
reject "../codex"
echo "OK. Tested seven persistent setups, repeat installs, removal, overrides, edits and symlinks."
