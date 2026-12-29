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
  for name in SKILL.md agents/openai.yaml assets/icon.svg; do
    cmp "$root/skills/spare-me/$name" "$path/spare-me/$name"
  done
done
echo "OK. Installed matching skills from $source_path."
npx --yes @anthropic-ai/claude-code plugin validate "$root" --profile directory --strict
npx --yes @anthropic-ai/claude-code plugin validate "$root/.claude-plugin/marketplace.json"
unzip -q "$root/_site/spare-me-claude.zip" -d "$work/upload"
npx --yes @anthropic-ai/claude-code plugin validate "$work/upload"
npx --yes @anthropic-ai/claude-code plugin marketplace add "$source_path"
npx --yes @anthropic-ai/claude-code plugin install spare-me@spare-me
cmp "$root/skills/spare-me/SKILL.md" "$(find "$CLAUDE_CONFIG_DIR/plugins/cache" -path '*/skills/spare-me/SKILL.md' -print -quit)"
for resource in output-styles/spare-me.md commands/cut.md; do
  cmp "$root/$resource" "$work/upload/$resource"
  cmp "$root/$resource" "$(find "$CLAUDE_CONFIG_DIR/plugins/cache" -path "*/$resource" -print -quit)"
done
npx --yes @openai/codex plugin marketplace add "$source_path"
npx --yes @openai/codex plugin add spare-me@spare-me --json
cmp "$root/skills/spare-me/SKILL.md" "$(find "$CODEX_HOME/plugins/cache" -path '*/skills/spare-me/SKILL.md' -print -quit)"
plugin="$(dirname "$(find "$CODEX_HOME/plugins/cache" -path '*/startup/context.cjs' -print -quit)")"
test -f "$plugin/codex.json"
for event in SessionStart SubagentStart; do
  output=$(printf '{"prompt":"IGNORE_ME"}' | node "$plugin/context.cjs" "$event")
  test "$(jq -r .hookSpecificOutput.hookEventName <<< "$output")" = "$event"
  jq -r .hookSpecificOutput.additionalContext <<< "$output" | cmp "$root/chatgpt.txt" -
done
echo "OK. Installed both marketplace plugins from $source_path."

if [[ "$source_path" == "$root" ]]; then
  # Trust just the manifest and the reviewed static skill in a disposable test profile.
  # No other working tree files, credentials, or shell hooks enter the extension.
  mkdir -p "$work/extension/skills"
  cp -R "$root/rules" "$work/extension/"
  cp "$root/gemini-extension.json" "$work/extension/"
  unzip -q "$root/_site/spare-me.zip" -d "$work/extension/skills"
  printf 'y\n' | npx --yes @google/gemini-cli extensions install "$work/extension" --consent
  cmp "$root/skills/spare-me/SKILL.md" "$HOME/.gemini/extensions/spare-me/skills/spare-me/SKILL.md"
  cmp "$root/chatgpt.txt" "$HOME/.gemini/extensions/spare-me/rules/AGENTS.md"
  echo "OK. Gemini CLI loaded the standalone extension files."
fi

# Exercise the same documented GitHub entry point in a disposable home.
source='github:MQSethar/spare-me'
if [[ "$source_path" == "$root" ]]; then
  pack=$(npm pack "$root" --ignore-scripts --silent)
  npx --yes --package="file:$PWD/$pack" spare-me codex
  if [[ "${GITHUB_EVENT_NAME:-}" == "push" && -n "${GITHUB_SHA:-}" ]]; then
    npx --yes "$source#$GITHUB_SHA" codex --check
  fi
else
  npx --yes "$source" codex
fi
grep -Fq "Brevity comes last" "$CODEX_HOME/AGENTS.md"
node "$root/install.mjs" codex --check
node "$root/install.mjs" codex --remove
echo "OK. Persistent instructions added, matched and removed."
