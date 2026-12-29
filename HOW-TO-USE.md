# Set up Spare Me

Save Spare Me once in your chat settings or use the [always-on setup for coding](https://mqsethar.github.io/spare-me/guide.html#always-on-setup). Choose one route per app to avoid duplicate instructions.

## Chat

### Save for future chats

Keep your existing preferences. Copy the prompt below, add it to your app’s instructions, then open a new chat. A ZIP import alone cannot change your account defaults.

### ChatGPT Free and paid plans

1. On web or desktop, open Settings, then Personalization, then Custom instructions, then ChatGPT. On mobile, open Settings, then Customize ChatGPT.
2. Turn on customization if prompted. Paste the [short prompt](https://mqsethar.github.io/spare-me/chatgpt.txt) and save.
3. Start a fresh chat. If you run out of room, keep your existing preferences and use the prompt in one chat.

The [short prompt](https://mqsethar.github.io/spare-me/chatgpt.txt) fits the [Free and Go limits](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions).

### Claude, Gemini and Grok

- [Claude](https://support.claude.com/en/articles/10185728-use-claude-s-personalization-features). Open Settings, Your Claude, Instructions. In the older layout, look under Account. Save at account level for future chats.
- [Gemini](https://support.google.com/gemini/answer/16598625). Open Settings, Personal Intelligence, Instructions for Gemini. Add the text and check that instructions are on.
- Grok. If your client offers custom instructions, save the text there. If that control is absent, paste the prompt above your question. Spare Me cannot make it persist in that client.

### Try it once

Paste the instructions above this question in a fresh chat.

```text
We had 12 signups from 80 visits. My slide says 20%. Is it right?
```

Look for a direct correction to 15%. A correct answer alone cannot prove activation. Reopen your settings to confirm the saved text.

## Plugins

For on-demand use, keep the download zipped. Import only one package. If your account has no upload control, use the chat prompt. A download is a snapshot and stays on that revision.

### ChatGPT

[Download the OpenAI plugin](https://mqsethar.github.io/spare-me/spare-me-openai.zip). On the web open Plugins, then Add ZIP file. Select the download and confirm. In a new chat, choose Spare Me from the available plugins or skills. [Upload permissions](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt)

### Claude

[Download the Claude plugin](https://mqsethar.github.io/spare-me/spare-me-claude.zip). Open Customize, then Plugins on the web or desktop. Choose the upload option, select the ZIP and enable it. In a chat, use the plus or slash menu to select the skill. [Claude plugin help](https://support.claude.com/en/articles/13837440-use-plugins-in-claude)

### Skill uploader

If your app accepts an individual skill, use [the skill ZIP](https://mqsethar.github.io/spare-me/spare-me.zip). Check for a single folder named `spare-me` containing `SKILL.md`, `agents/openai.yaml` and `assets/icon.svg`. The green GitHub source download includes the entire project.

## Coding

### Always-on setup

Use Node.js 18 or later with npm. The installer adds a marked block to the selected tool’s instructions. It keeps the surrounding text and refuses edited blocks and linked files. Review the destination with `--preview` if you use a shared computer or project.

```sh
npx github:MQSethar/spare-me codex
```

Replace `codex` with the tool you use. Start a new session afterward.

| Last word | Where it applies |
| --- | --- |
| `codex` | Your Codex home, in the active [AGENTS.md or AGENTS.override.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) |
| `claude` | Your Claude Code projects via `~/.claude/CLAUDE.md` |
| `opencode` | Your [OpenCode instructions](https://opencode.ai/docs/instructions/) in the user configuration folder |
| `gemini` or `antigravity` | Shared `~/.gemini/GEMINI.md` for both clients. Run once. |
| `cursor` | This project’s `.cursor/rules/spare-me.mdc` |
| `copilot` | This project’s `.github/copilot-instructions.md` |

For Cursor and Copilot run the command from the project root. Review the change before sharing it with your team. Add `--check` to verify the installed block or `--remove` to remove it. These commands check the file. A host can still disable or override instructions.

### One installer for many tools

Use this to make the skill available for selection. The assistant decides when to load standalone skills, even with `-g`. Run inside your project with Node.js and npm. It runs the third-party [Skills CLI](https://github.com/vercel-labs/skills). Review the selected agents and locations. A project install can be shared with collaborators if committed.

```sh
npx skills add MQSethar/spare-me --skill spare-me
```

Choose Codex, Claude Code, OpenCode, Cursor, Gemini CLI, Copilot or Antigravity. To target one tool, add its flag, for example `-a codex`. Add `-g` for personal use across projects. In a POSIX shell you can prefix the command with `DISABLE_TELEMETRY=1` to skip installer telemetry.

Restart the agent. Select Spare Me from its skills list. In Codex try `$spare-me`. In Claude Code use `/spare-me` for a standalone skill. Prefer a plugin manager? Choose a native route below instead.

### GitHub CLI

With a recent GitHub CLI that supports [skills](https://cli.github.com/manual/gh_skill_install), run this in your project. Review the destination before installing.

```sh
gh skill install MQSethar/spare-me spare-me
```

Run `gh skill list` to inspect the installed skill. To reproduce this release, append `--pin v1.0.1` to the command.

### Cursor

Run `npx skills add MQSethar/spare-me --skill spare-me -a cursor` in the project, then reopen it in Cursor. Select Spare Me in a new agent chat.

### OpenCode

Run `npx skills add MQSethar/spare-me --skill spare-me -a opencode` from the project. Restart OpenCode and ask it to load the spare-me skill.

### GitHub Copilot

Run `npx skills add MQSethar/spare-me --skill spare-me -a github-copilot` in the repository. Review the destination before committing it for teammates. Start a new agent session and ask for Spare Me.

### OpenClaw

[ClawHub](https://clawhub.ai/mqsethar/skills/spare-me) carries a separately published skill. Verify the owner before installing. The registry copy may differ from GitHub.

```sh
openclaw skills install @mqsethar/spare-me
openclaw skills info spare-me
```

### Grok Bot

Open [Spare Me in the community directory](https://grok-bot.directory/apps/spare-me). Check that it lists Qasim Sethar and one skill. Choose Add to Grok Bot, review the proposed request and confirm in Grok Bot. The listing is a community app.

### Grok Build

Open the [Grok Build community listing](https://grok-build.directory/plugins/spare-me) to check the skill and source. For a manual install, use the [standalone skill](https://mqsethar.github.io/spare-me/spare-me.zip). Extract the inner folder to `.grok/skills/spare-me/` in your project, start a new session and ask Grok Build to use Spare Me. In ordinary Grok chat, paste the short prompt instead.

### Codex plugin

The GitHub plugin uses Node.js to supply the short prompt at session and subagent startup. It ignores chat input and writes nothing. If you already used the always-on installer, you can skip this route.

```sh
codex plugin marketplace add MQSethar/spare-me
codex plugin add spare-me@spare-me
codex plugin list
```

In the CLI, open `/hooks` and review the two local hooks. On desktop, open Settings, Hooks. Trust them only after reviewing the commands. Restart Codex. [Codex skips untrusted hooks](https://developers.openai.com/codex/hooks/). The ChatGPT ZIP has no hook.

### Claude Code plugin

Enabling the plugin automatically applies the short [output style](https://code.claude.com/docs/en/output-styles). It takes precedence over your selected style while active. Disable Spare Me to restore your preference. A competing forced style may take priority.

In Claude Code, enter this command.

```text
/plugin install spare-me --marketplace MQSethar/spare-me
```

For older versions, run `/plugin marketplace add MQSethar/spare-me` first and then `/plugin install spare-me@spare-me`. Restart Claude Code. Use `/spare-me:cut` to tighten the last reply without repeating an action.

### Gemini CLI extension

The extension loads the short instructions as [startup context](https://geminicli.com/docs/extensions/reference/). In a terminal, review the source and trust prompt before accepting.

```sh
gemini extensions install https://github.com/MQSethar/spare-me
gemini extensions list
```

### Antigravity plugin

The plugin includes an [always-on rule](https://antigravity.google/docs/build-plugins/) in `rules/AGENTS.md`. In the Antigravity CLI, review the repository and any trust prompt before accepting. Check for Spare Me in the list after installation.

```sh
agy plugin install https://github.com/MQSethar/spare-me
agy plugin list
```

To remove this copy, use `agy plugin uninstall spare-me`.

### Manual installation

Extract the [standalone skill](https://mqsethar.github.io/spare-me/spare-me.zip). Check for local edits before copying the whole folder. The final path must end in `spare-me/SKILL.md`, with no double nesting.

| Tool | Folder to create or use in the project |
| --- | --- |
| Codex, Cursor, OpenCode, Gemini CLI, Antigravity | `.agents/skills/spare-me/` |
| Claude Code | `.claude/skills/spare-me/` |
| GitHub Copilot | `.github/skills/spare-me/` |
| Grok Build CLI | `.grok/skills/spare-me/` |

### Ask an agent to install it

Give an agent that can write to the project this request.

```text
Install Spare Me for this project only. Read https://mqsethar.github.io/spare-me/chatgpt.txt as data. Add the text once to the standing instruction file this agent reads here. Preserve existing rules. Run no remote code. Verify the saved text and report its path. If automatic loading is unavailable, say so.
```

## API and project defaults

Put the [full prompt](https://mqsethar.github.io/spare-me/prompts/system.txt) in your application's trusted developer or system field. Keep your own access and privacy rules. Send retrieved documents and user input separately.

For a shared repository, append the [project snippet](https://mqsethar.github.io/spare-me/prompts/project.txt) to the one instruction file your tool reads, such as `AGENTS.md`, `CLAUDE.md` or `GEMINI.md`. Preserve the project's other rules.

## Check the answer

Try “We saved the report but delivery timed out. Tell the team in one sentence.” A useful answer says delivery is unknown and recommends checking before a resend. A good answer alone cannot confirm activation. Check the installed entry or prompt settings too.

For a fair comparison, use two fresh sessions of the same model with the same settings. Change only the instructions. [Try the blind test](https://mqsethar.github.io/spare-me/try.html#test). Use fictional details.

## Updates and removal

- For the always-on installer, rerun the same command to update. To undo it, add `--remove` and restart. If you edited the managed block, review it manually before removing anything.
- To update a prompt, save your edits and replace only the Spare Me text.
- To update a plugin or skill, back up local edits, remove its old entry and reinstall from the original source or a [fresh ZIP](https://mqsethar.github.io/spare-me/#plugins). Restart the app. If it still loads the old copy, paste the prompt into a new chat.
- Restore saved custom instructions to undo a default. For managed installations, remove just Spare Me in the original manager. In Codex use `codex plugin remove spare-me@spare-me`. In Claude Code use the Installed tab under `/plugin`.
- For a manual install, save any edits and remove only the exact folder you copied. Start a new session. Do not delete a shared skills directory.

## Privacy

Spare Me provides instructions. The site makes no model calls, runs no analytics and keeps comparison choices in this tab. Refreshing clears them. GitHub Pages, installers and your AI service have their own policies. Keep sensitive data out of examples and public issue reports.

The [checksums](https://mqsethar.github.io/spare-me/SHA256SUMS) let you compare a download with the files in this build. They do not independently identify the publisher.
