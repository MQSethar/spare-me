<img src="assets/icon.svg" width="56" alt="">

# Spare Me

Give your AI a better sense of when to stop.

Ask for a command and get a command. Ask for an explanation and get the detail you need. Spare Me tells the assistant to check your premise, follow your format and put important warnings before the step that needs them.

**[Get Spare Me](https://mqsethar.github.io/spare-me/)** · [Setup guide](https://mqsethar.github.io/spare-me/guide.html) · [Blind test](https://mqsethar.github.io/spare-me/try.html) · [What we tested](https://mqsethar.github.io/spare-me/research.html)

> **You** · The report was saved but the email timed out. Should I resend it?
>
> **Spare Me** · Check the sent folder or delivery log first. The email may have gone through, so retrying could send it twice.

## In a chat

[Copy the prompt](https://mqsethar.github.io/spare-me/#chat) and paste it before your question. It works as plain text in ChatGPT, Claude, Gemini and Grok. For a default, save it in custom instructions. Prefer to use it on demand? [Get the plugin](https://mqsethar.github.io/spare-me/#plugins).

## In a project

With Node.js and npm installed, run the Skills CLI inside the project. Choose the tools you use and check the destination.

```sh
npx skills add MQSethar/spare-me --skill spare-me
```

For the Claude Code plugin, use this instead.

```text
/plugin install spare-me --marketplace MQSethar/spare-me
```

[Codex, Gemini CLI, Cursor, OpenCode, Antigravity and more](https://mqsethar.github.io/spare-me/guide.html#coding)

## Try to break it

In two fresh chats, ask the same question with and without Spare Me. Check for correctness and missing details before you decide which answer you prefer. [Try the blind comparison](https://mqsethar.github.io/spare-me/try.html) or [report an example](https://github.com/MQSethar/spare-me/issues/new/choose) with private details removed.

These are instructions. They add no tools, servers or permissions and cannot guarantee accuracy.

Qasim Sethar · Version 1 · MIT
