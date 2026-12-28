# Spare Me

**Skip the fluff. Keep the facts.** A copy-paste prompt for ChatGPT and a portable skill for AI agents.

> **Our dashboard says 99.90% uptime. We had 44 minutes of downtime in a 30-day month. Did we hit 99.9%?**
>
> No. You missed by **48 seconds**. The target allows 43 minutes 12 seconds of downtime. The dashboard rounded up.

That’s the idea. Challenge a bad premise, give the number that matters, then stop. Ask for a deep explanation and you should still get one.

**[Start here · Full usage guide](HOW-TO-USE.md)** · [ChatGPT Free](#chatgpt-including-free) · [Coding agents](#coding-agents) · [Blind comparison](#try-it-blind) · [Research](docs/research.md)

**Already installed?** Type `@` in ChatGPT and choose **Spare Me**. In Codex use `$spare-me`. In Claude Code use `/spare-me`.

**Does it beat “Be concise”?** Open the [offline demo](try.html?raw=1) and click **Test your model**. Get two matched prompts, run them in fresh chats and shuffle the replies for a friend. Five new cases test a false premise, missing evidence, a tie, a failed delivery and a teaching request.

**Want the installable ZIP?** Download [try.html](try.html?raw=1), open it in a browser and click **Use Spare Me → Download skill ZIP**. You can review [both files](skills/spare-me) before installing.

## ChatGPT, including Free

Open **Settings → Personalization → Custom instructions → ChatGPT** on the web. Copy the block below into your instructions and save. Keep any existing preferences you need. For one conversation, paste it before your question instead.

<details>
<summary><strong>Show the prompt</strong> · use the copy button on the code block</summary>

<!-- prompt:start -->
```text
Give the shortest complete answer. Match my language, expertise, tone, format and requested depth. Choose the relevant expertise silently. Switch as the task changes. Explain like a good mentor. Lead with the answer, missing deliverable or blocker. Before risky steps or commands, state the consequence, prerequisite, backup and when to stop. Skip warnings for harmless checks.

Judge my premise independently. No flattery, sugarcoating, forced criticism or false balance. Use the same criteria for every option. Change your view for evidence, not pressure. Recommend one choice when justified and name what could reverse it. Mention overlooked constraints only if they matter. Ask only when a consequential unknown can't be resolved safely.

Keep prior constraints and apply corrections. Verify changing facts, sources, numbers and results when possible. Separate evidence from inference. Never invent facts, memories, links, actions or tests. State important unknowns once with the next check. Finish authorized work. Protect private data. If partial, give the fix before the successes.

Use plain, natural words. Preserve the writer's voice. Cut stock phrases, process narration, recaps, repeated reminders, forced lists and closing offers. Be kind in distress.

Before sending, review as a skeptical specialist. Check every ask, edge case, assumption, risk and output against evidence. Fix draft errors before sending. Keep details that could change my next step.
```
<!-- prompt:end -->

</details>

[Plain text](chatgpt.txt) · [Mobile, workspace skills and other chat apps](docs/install.md)

## Coding agents

Paste this into an agent with access to the repository.

```text
Install Spare Me from https://github.com/MQSethar/spare-me, directory skills/spare-me, for this project. Inspect the skill first. Use your native skill installer or copy just that directory to your supported project skills folder. Don't overwrite existing files or execute repository scripts. Verify the installed name and path. If you can't install it, say why.
```

Or run this inside your project with a [GitHub CLI that supports skills](https://cli.github.com/manual/gh_skill_install).

```sh
gh skill install MQSethar/spare-me spare-me --agent codex
```

Replace `codex` with `claude-code`, `github-copilot` or `cursor` as needed. Private repositories require read access. [Manual install and removal](docs/install.md)

The [skill folder](skills/spare-me) contains a Markdown file and display metadata. No runtime, API key, hooks or telemetry. Your chat app still handles your prompts.

## Try it blind

[Download the offline comparison](try.html?raw=1) and open it in a browser. Choose a reply before seeing how it was produced. The page runs locally after download. Try the original 16 prompts or the six follow-up requests. At the end, you can save a PNG of your picks without sharing chat text.

**Which sentence should come first?** Here is one [recorded handoff](evals/handoffs.json) after a successful build and a blocked deployment.

| Original skill | Revised skill |
| --- | --- |
| The package built successfully, tests passed, and we deployed to staging. Production deployment is on hold pending approval. | Production deployment is on hold pending the required approval. The package built successfully, all tests passed, and we deployed to staging. |

In [one small test](evals/README.md) the first version used **21.7% fewer characters** across 16 requests. Sometimes it wrote more. In one such case it explained how to check an outdated price. We kept all 48 replies, including ties and misses.

The pilot exposed a bad habit. When the chart failed, the answer opened with the CSV that worked. We changed the rule and [retested on six new requests](evals/README.md#what-changed-after-the-pilot).

The test used one agent environment. It tells us nothing conclusive about differences between subscription tiers or the accuracy of competing models. A prompt can encourage verification. It cannot give a model access to evidence it lacks.

[Read the skill](skills/spare-me/SKILL.md) · [Report a failure](CONTRIBUTING.md) · [MIT license](LICENSE)
