# Install reference

[First-time walkthrough](../HOW-TO-USE.md) · [Downloads](https://mqsethar.github.io/spare-me/) · [Troubleshooting](../HOW-TO-USE.md#troubleshooting-and-removal)

Use one format per context. A global prompt affects unrelated conversations. A project install can be shared if committed. Inspect [the two skill files](../skills/spare-me) before installing. Keep your own settings and local changes.

## Chat and desktop

| Surface | Setup |
| --- | --- |
| ChatGPT web, desktop, iOS and Android | [Prompt](../chatgpt.txt) in [Custom Instructions](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions). For plugin imports, use the web interface. |
| ChatGPT workspace with uploads | [OpenAI plugin](https://mqsethar.github.io/spare-me/spare-me-openai.zip). Check [permissions and import controls](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt). For a skill-only loader, use the [skill archive](https://mqsethar.github.io/spare-me/spare-me.zip) instead. |
| Claude web and desktop | Upload [Claude plugin](https://mqsethar.github.io/spare-me/spare-me-claude.zip) from [Customize → Plugins](https://support.claude.com/en/articles/13837440-use-plugins-in-claude) where available. Select the skill with the slash or plus menu. |
| Gemini | On the web, [create a Gem](https://support.google.com/gemini/answer/15146780), name it Spare Me, paste [the text](../chatgpt.txt) under Instructions, save and start a chat with that Gem. |
| Grok or another chat | Paste [the text](../chatgpt.txt) directly above the question. If the client offers custom instructions, save it there to keep it. This route needs no plugin support. |
| Applications and local runtimes | Put [system.txt](../prompts/system.txt) in the trusted developer or system field. Keep the question and retrieved documents separate. If the model has no system role, use the short prompt. |

## Agent Skills

Use Node.js with npm or extract the [standalone skill](https://mqsethar.github.io/spare-me/spare-me.zip) manually. The [Skills CLI](https://github.com/vercel-labs/skills) is third-party software. Review its prompts and chosen destinations. In a POSIX shell, prefix the command with `DISABLE_TELEMETRY=1` to opt out of CLI telemetry for that run.

```sh
npx skills add MQSethar/spare-me --skill spare-me
```

For a specific agent, append `-a codex`, replacing `codex` with a key below. Add `-g` only for a personal install across projects. The owner is part of the source. A bare project name can resolve differently. No npm package named spare-me is needed.

| Agent | CLI key | Manual project location for the unzipped folder |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `codex` | `.agents/skills/spare-me/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `claude-code` | `.claude/skills/spare-me/` |
| [OpenCode](https://opencode.ai/docs/skills/) | `opencode` | `.agents/skills/spare-me/` |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `gemini-cli` | `.agents/skills/spare-me/` |
| [Cursor](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) | `cursor` | `.agents/skills/spare-me/` |
| [Antigravity](https://antigravity.google/docs/skills/) | `antigravity` | `.agents/skills/spare-me/` |
| [GitHub Copilot](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) | `github-copilot` | `.github/skills/spare-me/` |
| [Grok Build](https://docs.grok.com/build/agents-window/skills) | Use a manual install | `.grok/skills/spare-me/` for the CLI or `~/.agents/skills/spare-me/` across surfaces |

Some installers use a shared folder or links. For a manual install the inner path must end in `spare-me/SKILL.md`. Keep `agents/openai.yaml` alongside it in its subfolder. Start a fresh session at the project root. Try `$spare-me` in Codex, `/spare-me` for a standalone Claude Code skill, or select the skill by name. Check the host's skill list. A fluent answer alone proves nothing about activation.

## Native plugins

These include the same skill. Choose them if you use a plugin manager. A plugin sourced from this repository uses the repository root. For local marketplace testing, start from a clean checkout with no private files. Some managers cache that entire folder. A ZIP contains only the runtime files, short README, license and relevant metadata.

### Claude Code

For recent clients use `/plugin install spare-me --marketplace MQSethar/spare-me`. Alternatively, run these two lines separately inside Claude Code.

```text
/plugin marketplace add MQSethar/spare-me
/plugin install spare-me@spare-me
```

Reopen the session or reload plugins and invoke `/spare-me:spare-me`. Check the installed entry in `/plugin`. [Marketplace reference](https://code.claude.com/docs/en/plugin-marketplaces)

### Codex

Run in a terminal with a recent Codex CLI. The marketplace command registers the source in your profile.

```sh
codex plugin marketplace add MQSethar/spare-me
codex plugin add spare-me@spare-me
codex plugin list
```

Find the enabled plugin and select its skill. If `codex plugin --help` lacks these commands, use the standalone skill. [OpenAI plugin packaging](https://developers.openai.com/plugins/build/plugins)

## Pin or build locally

For a reviewed revision, select an exact full commit hash on GitHub. Replace `COMMIT_SHA` below with it. This requires a [GitHub CLI with skill support](https://cli.github.com/manual/gh_skill_install).

```sh
gh skill install MQSethar/spare-me spare-me@COMMIT_SHA --agent codex
```

To build from a clean checkout with Python 3.10+ and Git, keep the generated `_site/` directory for build output only. The builder replaces files there. Run from the repository root.

```sh
python3 tools/check.py
python3 tools/build.py
```

The standalone archive starts at `spare-me/SKILL.md`. The OpenAI ZIP starts at `plugin.json` with a Codex compatibility manifest. Claude uses `.claude-plugin/plugin.json`. Both plugins contain `skills/spare-me/SKILL.md`. Keep hidden files when repacking. GitHub's source ZIP has an extra enclosing folder and is unsuitable for direct import.

To compare a downloaded file with the published build, use `sha256sum spare-me.zip` on Linux, `shasum -a 256 spare-me.zip` on macOS, or `Get-FileHash .\spare-me.zip` in PowerShell. Match the entry in [SHA256SUMS](https://mqsethar.github.io/spare-me/SHA256SUMS). This checks the bytes against that site. It does not independently authenticate the publisher.

## Update or remove

For a ZIP or pasted copy, review the updated files and replace only your previous copy. For a managed installation, use the original manager's update or uninstall action. In Claude Code, use the Installed tab of `/plugin`. In Codex, `codex plugin remove spare-me@spare-me` removes the plugin. To remove a manual install, inspect the exact folder first and retain local edits. Avoid removing a shared skills directory or changing other plugins. Restart the session and check the picker.
