# Changes

## 1.0.1 · 29 December 2026

- Added persistent defaults for seven coding clients. Claude Code automatically applies the style while enabled. Gemini CLI and Antigravity now ship startup context. The GitHub Codex plugin supplies session and subagent context after hook approval. Web ZIPs contain no executable hooks.
- Shortened the default prompt after testing two small models. Removed examples that models copied instead of answering. The full skill keeps task-specific guidance.
- Added repeatable local model comparisons, including the cases where the instructions performed worse. See [results](https://mqsethar.github.io/spare-me/research.html).
- Update existing installs via the [setup guide](https://mqsethar.github.io/spare-me/guide.html#updates-and-removal).

## 1.0.0 · 29 December 2026

First tagged release of Spare Me. One set of instructions powers the prompt, skill and plugins.

- The assistant follows the requested format, keeps essential examples and puts important cautions before commands.
- The [installer](https://mqsethar.github.io/spare-me/) offers the chat prompt, Skills CLI command and separate downloads for ChatGPT, Claude and standalone skills.
- The [blind comparison](https://mqsethar.github.io/spare-me/try.html) includes recorded examples and a local test for your own model. No votes are uploaded.
- GitHub checks the package manifests, installation paths and live downloads.
