#!/usr/bin/env bash
# Exercise the actual third-party CLIs in an empty project and separate user scope.
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
work="$(mktemp -d)"
trap 'rm -rf -- "$work"' EXIT
export HOME="$work/home" CODEX_HOME="$work/codex" CLAUDE_CONFIG_DIR="$work/claude"
export DISABLE_TELEMETRY=1 CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1
mkdir -p "$HOME" "$CODEX_HOME" "$work/target"
cd "$work/target"
git init -q
source_path="$root"
if [[ "${1-}" == public ]]; then
  source_path=MQSethar/spare-me
fi
npx --yes skills add "$source_path" --skill spare-me -a codex -a claude-code -a gemini-cli \
  -a opencode -a cursor -a antigravity -a github-copilot --copy -y
for path in .agents/skills .claude/skills; do
  cmp "$root/skills/spare-me/SKILL.md" "$path/spare-me/SKILL.md"
done
echo "OK. Installed matching skills from $source_path."
if [[ "$source_path" != "$root" ]]; then exit 0; fi
npx --yes @anthropic-ai/claude-code plugin validate "$root"
npx --yes @anthropic-ai/claude-code plugin validate "$root/.claude-plugin/marketplace.json"
unzip -q "$root/_site/spare-me-claude.zip" -d "$work/upload"
npx --yes @anthropic-ai/claude-code plugin validate "$work/upload"
npx --yes @anthropic-ai/claude-code plugin marketplace add "$root"
npx --yes @anthropic-ai/claude-code plugin install spare-me@spare-me
find "$CLAUDE_CONFIG_DIR/plugins/cache" -name SKILL.md -print | grep -F '/skills/spare-me/SKILL.md'
npx --yes @openai/codex plugin marketplace add "$root"
npx --yes @openai/codex plugin add spare-me@spare-me --json
find "$CODEX_HOME/plugins/cache" -name SKILL.md -print | grep -F '/skills/spare-me/SKILL.md'
echo "OK. Installed both local marketplace plugins."
