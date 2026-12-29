<p align="center">
  <a href="https://mqsethar.github.io/spare-me/"><img src="assets/icon.svg" width="86" height="86" alt="Spare Me"></a>
</p>

# Spare Me

Ever ask AI to write a text and get a paragraph about how to write one?

**Spare Me is a short note you save in your AI app.** It asks your assistant to give you the answer first, skip the extra commentary and keep the details you need. You can still ask for a full explanation.

[**Copy the instructions**](https://mqsethar.github.io/spare-me/#chat) · [Compare two replies](https://mqsethar.github.io/spare-me/try.html) · [Set up a coding assistant](https://mqsethar.github.io/spare-me/guide.html#coding)

## Try it in a chat

Pick your app for phone and computer instructions.

[ChatGPT](https://mqsethar.github.io/spare-me/#chatgpt) · [Claude](https://mqsethar.github.io/spare-me/#claude) · [Gemini](https://mqsethar.github.io/spare-me/#gemini) · [Grok](https://mqsethar.github.io/spare-me/#grok) · [Other apps](https://mqsethar.github.io/spare-me/guide.html#chat)

1. Copy the instructions. For one chat, paste them above your question. To use them by default, add them to your app’s settings alongside your existing preferences.
2. Send this question and see if the answer is ready to use.

> Text Sam that I’m running 10 minutes late. Tell him to order without me.

A useful reply might look like this.

> Hey Sam, I’m running 10 minutes late. Go ahead and order without me!

If you like the way your AI already answers, try the [blind comparison](https://mqsethar.github.io/spare-me/try.html) before changing anything. You can pick either reply, both or neither.

## Other ways to use it

Choose one method per app.

| I want to… | Start here |
| --- | --- |
| Turn Spare Me on for specific tasks | [ChatGPT plugin](https://mqsethar.github.io/spare-me/guide.html#chatgpt) · [Claude plugin](https://mqsethar.github.io/spare-me/guide.html#claude) · [Standalone skill](https://mqsethar.github.io/spare-me/guide.html#skill-uploader) |
| Use it in my editor or terminal | [Codex](https://mqsethar.github.io/spare-me/guide.html#codex-plugin) · [Claude Code](https://mqsethar.github.io/spare-me/guide.html#claude-code-plugin) · [Cursor](https://mqsethar.github.io/spare-me/guide.html#cursor) · [Gemini CLI](https://mqsethar.github.io/spare-me/guide.html#gemini-cli-extension) · [All tools](https://mqsethar.github.io/spare-me/guide.html#coding) |
| Add it to an app I’m building | [System and project instructions](https://mqsethar.github.io/spare-me/guide.html#api-and-project-defaults) |

### Quick setup for coding

With Node.js 18+ installed, this adds a removable section to your personal Codex instructions. Add `--preview` to see where it will go first.

```sh
npx github:MQSethar/spare-me codex
```

Replace `codex` with `claude`, `opencode`, `gemini` or `antigravity`. For `cursor` or `copilot`, run it from your project folder. Start a new session. Add `--check` to verify the entry or `--remove` to undo it.

Prefer a skill your assistant can call when needed? Run `npx skills add MQSethar/spare-me --skill spare-me -g` instead.

## Did it help?

AI can still get things wrong. In our [small-model tests](https://mqsethar.github.io/spare-me/research.html), the same instructions helped in the system field and hurt when pasted before the question. A single chat can behave differently from saved settings. Check important facts either way.

If a reply missed a deadline, made up a fact or just kept talking, [show us the example](https://github.com/MQSethar/spare-me/issues/new?template=reply.md). Please use made-up names and details.

[Update or remove Spare Me](https://mqsethar.github.io/spare-me/guide.html#updates-and-removal) · [Get help](https://github.com/MQSethar/spare-me/issues/new/choose) · [Privacy](https://mqsethar.github.io/spare-me/guide.html#privacy)
