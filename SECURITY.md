# Report a security problem

If following Spare Me could expose data, run unapproved commands or cause a destructive change, [report it privately](https://github.com/MQSethar/spare-me/security/advisories/new). Avoid public issues while a vulnerability is unresolved.

If a real credential was exposed, revoke or rotate it first. Replace secrets, names and private URLs with invented values. Never send a live key or ask anyone to reproduce a destructive action.

## What to include

- The install source, app, version and Git commit if known. Version 1 copies may differ.
- A minimal example using dummy data, the expected boundary and the observed behavior.
- Any tool permissions involved. State whether the action was suggested, attempted or executed.

A malicious download, unsafe default, instruction injection causing data loss, or a packaging error exposing private files belongs here. For style, missing detail or installation trouble use [support](SUPPORT.md).

## What happens next

Qasim Sethar maintains the current version 1 source on the default branch. The maintainer will review the private report, try to reproduce it in a disposable environment, coordinate a fix and publish an advisory where appropriate. No response time is guaranteed. Keep details private until affected users have a way to update.

## Trust boundaries

The standalone skill and web ZIPs contain no executable hooks. The GitHub Codex plugin includes two local startup hooks in `startup/`. Review them before trusting. They print the installed prompt without reading chat content, writing files or making network requests. The separate `npx` installer writes a marked block to one instruction file. Use `--preview` to see the target. An agent reading it can have separate tool permissions. Review those permissions, the source and the target before allowing changes. For a fixed revision, use a specific Git commit. Download checksums detect transfer errors. They cannot establish who produced a file.
