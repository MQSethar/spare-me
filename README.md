<p align="center">
  <a href="https://mqsethar.github.io/spare-me/"><img src="assets/icon.svg" width="92" height="92" alt="Spare Me"></a>
</p>

<h1 align="center">Spare Me</h1>
<p align="center"><strong>Spare me the lecture. Just get it done.</strong></p>

<p align="center"><a href="https://mqsethar.github.io/spare-me/#chat"><strong>Copy the prompt</strong></a> · <a href="https://mqsethar.github.io/spare-me/guide.html">Find your app</a> · <a href="https://mqsethar.github.io/spare-me/try.html#test">Test your AI</a></p>

Spare Me gives your AI a few rules for answering you. A quick question gets a direct answer. A lesson keeps the examples. If a command could erase your work, the warning comes first.

## Set it up once

**ChatGPT, Claude, Gemini and Grok**<br>
[Copy the short prompt](https://mqsethar.github.io/spare-me/#chat) and add it to [your app’s instructions](https://mqsethar.github.io/spare-me/guide.html#chat). Open a new chat. If your app has no saved instructions, paste it above your question.

**Coding assistants**<br>
With Node.js 18+ installed, run this for Codex. It adds a marked block to your personal instructions. Start a new session.

```sh
npx github:MQSethar/spare-me codex
```

Replace `codex` with `claude`, `opencode`, `gemini` or `antigravity`. For `cursor` and `copilot`, run it from the project root. Add `--preview` to see the destination first, `--check` to verify or `--remove` to undo it.

Already using a plugin manager? [Claude Code](https://mqsethar.github.io/spare-me/guide.html#claude-code-plugin) applies the style while enabled. [Codex](https://mqsethar.github.io/spare-me/guide.html#codex-plugin) needs one-time hook approval. Choose one setup per tool.

**Standalone skill**<br>
Run `npx skills add MQSethar/spare-me --skill spare-me -g` to make it available across projects, or [download a ZIP](https://mqsethar.github.io/spare-me/#plugins). Your app decides when to load a standalone skill.

## Try it

> My invoice upload timed out. Should I upload it again?

A useful answer would be “Check the invoice list for that number first. If it’s missing and no upload is pending, retry once.”

Spare Me can’t see your invoices or guarantee the answer.

[Update or remove it](https://mqsethar.github.io/spare-me/guide.html#updates-and-removal) · [How we test](https://mqsethar.github.io/spare-me/research.html) · [Get help](https://github.com/MQSethar/spare-me/issues/new/choose)
