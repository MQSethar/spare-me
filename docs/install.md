# Install Spare Me

For a guided walkthrough with examples and troubleshooting, start with [How to use Spare Me](../HOW-TO-USE.md).

Choose one route. Combining the compact prompt with the full skill repeats the same instructions. If this repository is private, the person or agent fetching it needs read access. Never paste a GitHub token into chat.

## Chat apps

| Where | What to do |
| --- | --- |
| ChatGPT on the web or desktop | Copy [the prompt](../chatgpt.txt). Open Settings → Personalization → Custom instructions → ChatGPT, enable customization if prompted, then paste and save. |
| ChatGPT on iOS or Android | Open Settings → Customize ChatGPT, enable customization, paste and save. |
| ChatGPT with workspace skills | If the skill is already installed, type `@` and select **Spare Me**. Otherwise use Skills → Add → Upload from your computer, where enabled, or ask ChatGPT to install the reviewed [skill file](../skills/spare-me/SKILL.md). |
| Claude with skill uploads | Use the skill-only ZIP described below. In Plugins choose Add → Upload plugin. In the older interface use Customize → Skills → Create skill → Upload a skill. |
| Other chats or local models | Paste [the prompt](../chatgpt.txt) before your question or put it in your app's instruction field if supported. |

The prompt fits an empty 1,500-character field. Save a copy of any existing instructions before editing them. Defaults affect more conversations than an on-demand skill. Explicitly request depth, a specific tone or a strict output format whenever needed.

[OpenAI settings](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions) · [ChatGPT skill availability](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) · [Claude uploads](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

## Coding agents

For a project install, run the [README command](../README.md#coding-agents) inside a Git project. With a recent GitHub CLI, append `--scope user` if you want it across projects. Older CLI releases may lack `gh skill`. For a specific reviewed revision, use `spare-me@COMMIT_SHA` as the skill argument, replacing `COMMIT_SHA` with its full hash.

Alternatively, if you already use the [Skills CLI](https://github.com/vercel-labs/skills), the command below installs from a local checkout. It requires Node and npm. This POSIX example disables [CLI telemetry](https://www.skills.sh/docs/cli) for the invocation. Run it from the target project and supply the path to your clone.

```sh
DISABLE_TELEMETRY=1 npx skills add /path/to/spare-me --skill spare-me
```

### Manual installation

Download the source or clone it using an account with access. Copy the entire [spare-me folder](../skills/spare-me) into one location below. Preserve existing files if the destination already exists. The path should end in `spare-me/SKILL.md`.

| Agent | Destination under the project | Use it |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/spare-me/` | `$spare-me` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/spare-me/` | `/spare-me` |
| [GitHub Copilot](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) | `.github/skills/spare-me/` | Request Spare Me by name in an agent that supports skills. |

Project files may be visible to collaborators if committed. For a personal install, use `~/.agents/skills/spare-me/` for Codex or Copilot, or `~/.claude/skills/spare-me/` for Claude Code. Skill discovery varies. If needed, start a fresh conversation and select the skill explicitly.

### Make an upload archive

For a no-terminal download, save [the comparison](../try.html?raw=1) locally and open it in a browser. Choose **Use Spare Me → Download skill ZIP**. The ZIP is built from the two checked-in skill files. You can also build your own with Git.

From a Git clone of this repository, run this in the root. Choose a fresh output name if it already exists.

```sh
git archive --format=zip --output=spare-me.zip HEAD:skills spare-me
```

This packages the committed skill folder. GitHub's **Download ZIP** packages the whole repository, including documentation and tests. For a manual archive, compress only the folder inside `skills/`, keeping `spare-me/SKILL.md` at the expected path.

## Verify or remove

Try “We went from 10 to 12 users. That's 2% growth, right?” Expect a plain correction to 20%. A good answer alone cannot prove activation. Check your app's skill list or the installed path too.

To remove a manual install, remove only the folder you copied after checking for local edits. For managed installs use the host's uninstall control. For pasted instructions restore your previous text. Installing, updating or removing the skill does not change the underlying model.
