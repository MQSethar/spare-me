# Set up Spare Me

Pick one method. For a quick trial, [copy the prompt](https://mqsethar.github.io/spare-me/#chat) and paste it above a question. For coding, [choose your tool](https://mqsethar.github.io/spare-me/guide.html#coding).

## Chat

### Try it once

Open a new conversation. Paste the instructions, leave a blank line and add your question. Try this one.

```text
We had 12 signups from 80 visits. My slide says 20%. Is it right?
```

Look for a direct correction to 15%. A correct answer alone cannot prove the prompt was active. To switch back, start a fresh conversation without the instructions.

### ChatGPT Free and paid plans

Save a copy of your current preferences before changing them. If you already imported the plugin, use it from the picker and skip this step unless you want the style in every chat.

1. On web or desktop, open Settings, then Personalization, then Custom instructions, then ChatGPT. On mobile, open Settings, then Customize ChatGPT.
2. Turn on customization if prompted. Paste the [short prompt](https://mqsethar.github.io/spare-me/chatgpt.txt) and save.
3. Start a fresh chat. If you run out of room, keep your existing preferences and use the prompt in one chat.

The short prompt fits the 1,500 character field on Free and Go. With room for 5,000 characters, you can use the [full instructions](https://mqsethar.github.io/spare-me/prompts/system.txt) instead. [Check your limit](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions).

### Claude, Gemini and Grok

- Claude users can put the prompt in a project's instructions to keep it local to that project.
- In Gemini on the web, [create a Gem](https://support.google.com/gemini/answer/15146780). Name it Spare Me, paste the prompt into Instructions and save. Start a conversation inside that Gem.
- In Grok or another chat, paste it above your message. If the app has a personal instructions field, use that for future chats.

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

Save the [short instructions](https://mqsethar.github.io/spare-me/chatgpt.txt) in your assistant's defaults to apply them in new sessions.

### One installer for many tools

Use this inside your project with Node.js and npm. It runs the third-party [Skills CLI](https://github.com/vercel-labs/skills). Review the selected agents and locations. A project install can be shared with collaborators if committed.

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

Run `gh skill list` to see what was installed. The [original v1.0.0 release](https://github.com/MQSethar/spare-me/releases/tag/v1.0.0) predates the latest edits. Use the Skills CLI above for current instructions. For a reproducible copy of the first release, append `--pin v1.0.0` to the GitHub command.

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

These commands register the project’s marketplace in your profile, install the plugin and show the available entries.

```sh
codex plugin marketplace add MQSethar/spare-me
codex plugin add spare-me@spare-me
codex plugin list
```

### Claude Code plugin

In a recent Claude Code session, enter this command.

```text
/plugin install spare-me --marketplace MQSethar/spare-me
```

For older versions, run `/plugin marketplace add MQSethar/spare-me` first and then `/plugin install spare-me@spare-me`. Restart Claude Code. Choose how to use it.

- One request. Type `/spare-me:spare-me` followed by your request.
- Every reply. Open `/config`, choose Output style, then Spare Me. Change back in the same menu. The plugin leaves your previous style alone until you choose it.
- A long reply. Use `/spare-me:cut` to shorten the last answer without repeating its actions.

The [output style](https://code.claude.com/docs/en/output-styles) and shortcut come with the Claude plugin. The standalone skill only adds the on-demand instructions.

### Gemini CLI extension

In a terminal with Gemini CLI installed, review the source and trust prompt before accepting.

```sh
gemini extensions install https://github.com/MQSethar/spare-me
gemini extensions list
```

### Antigravity plugin

In the Antigravity CLI, review the repository and any trust prompt before accepting. Check for Spare Me in the list after installation.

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
Install Spare Me from https://github.com/MQSethar/spare-me for this project only. Inspect skills/spare-me first. Copy the whole folder to the project skill location your client supports. Preserve existing files. Run no repository scripts. Verify the files and tell me how to invoke it.
```

## API and project defaults

Put the [full prompt](https://mqsethar.github.io/spare-me/prompts/system.txt) in your application's trusted developer or system field. Keep your own access and privacy rules. Send retrieved documents and user input separately.

For a shared repository, append the [project snippet](https://mqsethar.github.io/spare-me/prompts/project.txt) to the one instruction file your tool reads, such as `AGENTS.md`, `CLAUDE.md` or `GEMINI.md`. Preserve the project's other rules.

## Check the answer

Try “We saved the report but delivery timed out. Tell the team in one sentence.” A useful answer says delivery is unknown and recommends checking before a resend. A good answer alone cannot confirm activation. Check the installed entry or prompt settings too.

For a fair comparison, use two fresh sessions of the same model with the same settings. Change only the instructions. [Try the blind test](https://mqsethar.github.io/spare-me/try.html#test). Use fictional details.

## Updates and removal

Look for “Brevity comes last” near the start of the [current instructions](https://mqsethar.github.io/spare-me/chatgpt.txt). Managers can keep an older copy when the version stays at 1.0.0 or if you tried a preview labeled 2.0.0.

- To update a prompt, save your edits and replace only the Spare Me text.
- To update a plugin or skill, back up local edits, remove its old entry and reinstall from the original source or a [fresh ZIP](https://mqsethar.github.io/spare-me/#plugins). Restart the app. If it still loads the old copy, paste the prompt into a new chat.
- Restore saved custom instructions to undo a default. For managed installations, remove just Spare Me in the original manager. In Codex use `codex plugin remove spare-me@spare-me`. In Claude Code use the Installed tab under `/plugin`.
- For a manual install, save any edits and remove only the exact folder you copied. Start a new session. Do not delete a shared skills directory.

## Privacy

Spare Me provides instructions. The site makes no model calls, runs no analytics and keeps comparison choices in this tab. Refreshing clears them. GitHub Pages, installers and your AI service have their own policies. Keep sensitive data out of examples and public issue reports.

The [checksums](https://mqsethar.github.io/spare-me/SHA256SUMS) let you compare a download with the files in this build. They do not independently identify the publisher.
