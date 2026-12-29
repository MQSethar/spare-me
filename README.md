<p align="center">
  <a href="https://mqsethar.github.io/spare-me/"><img src="assets/icon.svg" width="136" height="136" alt="Spare Me, a deadpan crab with a speech bubble for a shell"></a>
</p>

<h1 align="center">Spare Me</h1>
<p align="center"><strong>The missing instruction manual for AI.</strong><br>Spare me the lecture. Just get it done.</p>

<p align="center">
  <a href="https://mqsethar.github.io/spare-me/#chat">Copy the prompt</a> ·
  <a href="https://mqsethar.github.io/spare-me/guide.html">Setup guide</a> ·
  <a href="https://mqsethar.github.io/spare-me/try.html">Blind test</a> ·
  <a href="CONTRIBUTING.md">Contribute</a>
</p>

Ask for a command and get the command. Ask for a lesson and keep the examples. Spare Me gives your assistant a few rules for deciding what to say, what to check and when to stop.

## Install Spare Me

Run this in your project with Node.js installed. Select your agent and check where the installer will write.

```sh
npx skills add MQSethar/spare-me --skill spare-me
```

**Just chatting?** [Copy the prompt](https://mqsethar.github.io/spare-me/#chat) and paste it above your next question. No terminal needed.

| Where you work | Choose one |
| --- | --- |
| ChatGPT, Claude, Gemini or Grok | [Save your preferences](https://mqsethar.github.io/spare-me/guide.html#chat) |
| ChatGPT or Claude with plugin uploads | [Get the right ZIP](https://mqsethar.github.io/spare-me/#plugins) |
| GitHub CLI | `gh skill install MQSethar/spare-me spare-me` |
| Claude Code | `/plugin install spare-me --marketplace MQSethar/spare-me` |
| Codex | [Add the marketplace](https://mqsethar.github.io/spare-me/guide.html#codex-plugin) |
| Cursor, OpenCode or Copilot | [Cursor](https://mqsethar.github.io/spare-me/guide.html#cursor) · [OpenCode](https://mqsethar.github.io/spare-me/guide.html#opencode) · [Copilot](https://mqsethar.github.io/spare-me/guide.html#github-copilot) |
| Gemini CLI or Antigravity | [Gemini extension](https://mqsethar.github.io/spare-me/guide.html#gemini-cli-extension) · [Antigravity plugin](https://mqsethar.github.io/spare-me/guide.html#antigravity-plugin) |
| OpenClaw or Grok Build | [OpenClaw](https://mqsethar.github.io/spare-me/guide.html#openclaw) · [Grok Build](https://mqsethar.github.io/spare-me/guide.html#grok-build) |
| Your own app | [System prompt](https://mqsethar.github.io/spare-me/prompts/system.txt) |

Open a new conversation and select Spare Me if your app uses a skill picker. [Updating or removing a copy](https://mqsethar.github.io/spare-me/guide.html#updates-and-removal)

## Available on

[GitHub Skills](https://github.com/MQSethar/spare-me/releases/tag/v1.0.0) · [Skills.sh](https://www.skills.sh/mqsethar/spare-me) · [Gemini CLI](https://geminicli.com/extensions/?name=MQSetharspare-me) · [ClawHub](https://clawhub.ai/mqsethar/skills/spare-me) · [Grok Bot](https://grok-bot.directory/apps/spare-me) · [Grok Build](https://grok-build.directory/plugins/spare-me)

The Grok listings are community releases. ClawHub carries a separately versioned skill. See [distribution status](DISTRIBUTION.md) for reviews and package differences.

## What changes?

> I only have an old screenshot saying the Basic plan costs $8 a month. No web access for this task. What's the exact price right now?

**Without Spare Me**

> I can’t verify the exact current price from an old screenshot. It shows $8 a month at the time it was taken.

**With Spare Me**

> The current price is unknown. The screenshot only shows an old price of $8/month. Check the provider’s current Basic plan listing to confirm.

Both replies avoided guessing. The second took a few more words to tell the reader where to check. That's a useful trade.

These are [recorded replies](evals/pilot.json) from the original pilot. In that run the early skill gave a shorter answer on 12 of 16 questions. On one it cut a useful rehearsal plan. [Read the results and limitations](https://mqsethar.github.io/spare-me/research.html) or [judge the answers blind](https://mqsethar.github.io/spare-me/try.html).

## What you install

[Read the complete skill](skills/spare-me/SKILL.md). The first five paragraphs double as the short prompt. The rest covers decisions, writing, research and actions that could cost you data. The packages contain no server, hooks or executable code. Your assistant still has its own permissions and can make mistakes.

## Bring a bad answer

[Show us a miss](https://github.com/MQSethar/spare-me/issues/new?template=reply.md) with personal details removed. Tell us which sentence you would cut or which fact you needed. [Contributing](CONTRIBUTING.md) · [Support](SUPPORT.md) · [Accessibility](ACCESSIBILITY.md) · [Security](SECURITY.md)

Built by [Qasim Sethar](https://github.com/MQSethar) · [MIT](LICENSE) · [Version 1.0.0](CHANGELOG.md)
