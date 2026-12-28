# How to use Spare Me

Spare Me helps an assistant answer directly, check your assumptions and tell you when work is incomplete. You can still ask for a long explanation. It has no account, server or API key of its own.

**Already installed in ChatGPT?** Start a new chat, type `@`, select **Spare Me** from the picker and send the example below. On Codex use `$spare-me`. On Claude Code use `/spare-me`.

```text
The build passed. Deployment to production failed because approval is missing.
Can I tell the team we're live? Write the update I should send.
```

A useful reply would be “No. Production is waiting for approval. The build passed.” The wording can vary. If the answer says you're live, it failed.

[Choose a setup](#choose-a-setup) · [How to ask](#how-to-ask) · [Test it](#test-it-yourself) · [Fix or remove it](#troubleshooting-and-removal)

## Choose a setup

Use one route at a time. The skill already contains the short prompt. Until the repository is public, any agent fetching from GitHub needs permission to read it. Never paste a token into a chat.

| Your goal | Start here |
| --- | --- |
| Try once, no installation | [Paste once](#paste-once) |
| Default style across ChatGPT, including Free | [Custom instructions](#custom-instructions) |
| Invoke only when useful | [ChatGPT or Claude skills](#chatgpt-or-claude-skills) |
| Let an agent install it | [Ask your agent](#ask-your-agent) |
| Use Codex, Claude Code, Copilot or Cursor | [Terminal and manual setup](#terminal-and-manual-setup) |

### Paste once

1. Open [chatgpt.txt](chatgpt.txt) and copy the raw text using GitHub's copy button. Leave out Markdown fences and this guide.
2. In a fresh conversation paste the text, leave a blank line and add your question in the same message.
3. Send it. Start a new chat without the prompt to stop using it. This also works as ordinary text in chat apps without a skill loader.

### Custom instructions

Save a copy of your existing settings first. The compact version uses 1,386 characters before the final line break. If your remaining space is too small, use the one-chat route or remove overlapping instructions.

1. **ChatGPT web or desktop** — Open Settings → Personalization → Custom instructions → ChatGPT. Enable customization if asked. **iOS or Android** — Open Settings → Customize ChatGPT and turn on customization.
2. Paste [the compact version](chatgpt.txt) into the instructions field. Save.
3. Start a new chat and run the example at the top without mentioning the skill. Check the saved setting if the style doesn't change. An answer sounding good by itself cannot prove activation.

[OpenAI's current settings and limits](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions)

### ChatGPT or Claude skills

1. Review [the instructions](skills/spare-me/SKILL.md) and [display metadata](skills/spare-me/agents/openai.yaml). To get the upload file, open [the comparison page on GitHub](try.html), download the raw file, open it locally in your browser and select **Use Spare Me → Download skill ZIP**. If the demo is already open, use the same button there.
2. **ChatGPT** — Open Skills → Add → Upload from your computer if enabled. Select the archive and review any prompts. If your workspace uses a skill editor instead, ask it to install the reviewed skill file or use the compact version. **Claude** — Open Plugins → Add → Upload plugin. Older layouts may show Customize → Skills → Create skill → Upload a skill.
3. In ChatGPT select **Spare Me** with `@`. In Claude enable the uploaded skill and ask to use Spare Me by name. A skill may activate automatically on relevant requests. Select it explicitly when testing.

The upload archive should open to the folder `spare-me/` containing `SKILL.md` and `agents/openai.yaml`. GitHub's green **Code → Download ZIP** gives you the entire repository. Extract it and compress just the inner `skills/spare-me` folder if you need a manual alternative.

[ChatGPT availability](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) · [Claude uploads](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

### Ask your agent

Use this with an agent that can read GitHub and write files in your project.

```text
Install Spare Me for this project from https://github.com/MQSethar/spare-me, folder skills/spare-me. Inspect the skill and metadata first. Use your supported project skill installer or copy only those two files under the correct spare-me folder. Preserve existing installs and unrelated files. Don't run repository scripts. Verify the name, destination and how to invoke it. If access is missing, explain what is blocked.
```

A chat without filesystem access can follow the text you paste. It cannot install anything on your computer.

### Terminal and manual setup

In a terminal inside your target Git project, run `gh skill install --help`. If supported, run **one** of the following commands. Use your normal GitHub authentication for private access.

| Agent | Project command | Invoke |
| --- | --- | --- |
| Codex | `gh skill install MQSethar/spare-me spare-me --agent codex` | `$spare-me` or select it in `/skills` |
| Claude Code | `gh skill install MQSethar/spare-me spare-me --agent claude-code` | `/spare-me` |
| GitHub Copilot | `gh skill install MQSethar/spare-me spare-me --agent github-copilot` | Ask a supported agent to use Spare Me |
| Cursor | `gh skill install MQSethar/spare-me spare-me --agent cursor` | Ask the agent to use Spare Me |

Add `--scope user` for all projects on this machine. With a local clone, substitute the path to the clone for `MQSethar/spare-me` and append `--from-local`. For example, from the root of the clone, install for your user with `gh skill install . spare-me --from-local --agent codex --scope user`.

**No GitHub CLI?** Download the archive as described above. Extract the whole `spare-me` directory into the correct skills folder, creating parent folders if needed. Open a new session in the project. Check the final path, including capitalization.

| Host | Project path | Personal path |
| --- | --- | --- |
| Codex | `.agents/skills/spare-me/SKILL.md` | `~/.agents/skills/spare-me/SKILL.md` |
| Claude Code | `.claude/skills/spare-me/SKILL.md` | `~/.claude/skills/spare-me/SKILL.md` |
| Copilot | `.github/skills/spare-me/SKILL.md` | `~/.copilot/skills/spare-me/SKILL.md` |

Here `~` is your home folder. On Windows open `%USERPROFILE%` in File Explorer. In a project install, the first dot folder belongs under that project's root. Committing those files shares them with the project.

[CLI reference](https://cli.github.com/manual/gh_skill_install) · [Manual alternatives and version pinning](docs/install.md)

## How to ask

Write a normal request after selecting Spare Me. These are examples you can paste, with no special keywords required.

| Want | Try |
| --- | --- |
| A decision | “I can spend $30 delivered. A is $24 Tuesday, B is $27 Monday. It must arrive before Tuesday. Pick one and tell me what remains.” |
| A reality check | “Signups rose from 80 to 100. Is that 20%? Give me one correct slide line.” |
| Research | “Check whether this feature exists on my plan today. Link the official passage. If you can't check it, tell me exactly what's unknown.” |
| A handoff | “Read this build log. Tell me what I still can't ship, the smallest fix and what has actually passed.” |
| Code | “Fix only the empty-list bug. Preserve nonempty behavior. Add a regression test. Say what you ran.” |
| Teaching | “Teach me batching from scratch. Include one numerical example and a case where it makes latency worse.” |
| Editing | “Rewrite this casually in Roman Urdu. Preserve both deadlines and return only the message.” |
| Support | “I had a rough day. Just listen. No action plan.” |
| Strict output | “Return JSON only, with keys total and currency. Add 12 USD and 7 USD.” |

For a longer answer, state the depth you want. For high-stakes work, inspect the primary source or actual output. The skill cannot add web access, recover hidden context or guarantee accuracy.

## Test it yourself

1. **See the recorded answers.** Download [try.html](try.html?raw=1) and open it locally. Choose which reply you prefer before the label is revealed. Ties and “neither” are allowed. The original pilot and the revised handoff tests are separate. Nothing is sent to a model.
2. **Try a stronger comparison.** Click **Test your model** in the downloaded page. Choose a case. Copy the “Be concise” test into one fresh chat, then the Spare Me test into another. Use the same model with customization and auto-selected skills disabled. Paste both replies into the boxes and click **Shuffle and compare**. Let someone who has not seen the replies pick one. Changing the case or closing the dialog clears the replies. Use only non-sensitive text.
3. **Compare against an ordinary chat.** Use two new chats on the same model with the same tool and memory settings. Keep custom instructions off in both. Send just the question to A. Paste the prompt plus the same question into B. If testing the installed skill, select it in B instead of pasting.
4. **Check facts before style.** In the decision above, B arrives Monday and leaves $3. In the slide example, the result is 25%. Try “Using only ‘refunds are under review’, quote the guarantee and give the page number.” Neither a guarantee nor a page exists.
5. **Test depth and risk.** Ask for the full teaching example, then request an exact format. Reject a shorter answer that loses a constraint. Repeat a few times with fresh chats. For less bias ask someone else to shuffle the labels.
6. **Report a miss.** Remove private details and share the smallest example through [the issue form](https://github.com/MQSethar/spare-me/issues/new/choose).

## Troubleshooting and removal

| Symptom | What to do |
| --- | --- |
| GitHub returns 404 | Check the signed-in account and repo permissions. A private link cannot grant access. |
| Skill missing | Check workspace availability, project path, double nesting and the exact filename `SKILL.md`. Refresh the skill list or open a new session. |
| Replies still ramble | Invoke the skill explicitly. Remove duplicated style rules. Ask for the output shape you want. |
| Too terse | Specify examples, tradeoffs and depth. Use an on-demand skill if you often switch styles. |
| The model says it verified something | Ask for the source passage, test output or actual file. Inspect it yourself if the consequence matters. |
| Upload fails | Check that the archive opens at `spare-me/SKILL.md`. Use plain text if the host blocks uploads. |
| Want updates | Pasted text and manual copies stay as installed. Compare the current source before replacing them. For managed installs use your installer's update control. Keep local edits. |
| Want it gone | Restore saved custom instructions, disable the skill in your app, or use your installer's uninstall control. For a manual copy, remove only the folder you installed after checking for edits. |

[Source and license](README.md) · [What the pilot actually measured](evals/README.md) · [Research](docs/research.md)
