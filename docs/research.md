# Why a short answer can still be bad

For the user report review, see [user reports, studies and regression checks](failure-modes.md). The original analysis follows.

“Looks good, ship it” is concise. If the tests failed, the reader still has to start over.

A useful reply answers the question at the right level of detail, makes uncertainty visible where it changes a decision, and stops once the reader has what they need. The Claude-like quality worth keeping is **judgment about emphasis**.

## Where the two products differ

Anthropic's [published Sonnet 5.5 chat instructions](https://platform.claude.com/docs/en/release-notes/system-prompts/claude-sonnet-5-5) favor conversational prose for simple questions, selective formatting for complex ones and constructive disagreement. They also address unnecessary questions and checking that an attachment exists. Those choices can make a reply feel edited.

OpenAI has [documented work on ChatGPT's excessive caveats, tone and preambles](https://openai.com/index/gpt-5-3-instant/). It also [rolled back a GPT-4o update](https://openai.com/index/sycophancy-in-gpt-4o/) after short-term feedback helped push the model toward undue agreement. These are specific product reports. They cannot diagnose an individual reply or every model on a plan.

### The ranking changes with the task

[Borisov et al., YapBench v0.1, Table 6](https://arxiv.org/html/2601.00624v1) tested 304 English prompts chosen for short answers. These selected rows show **median extra characters** beyond the authors' target answer in each category. Smaller numbers mean less excess text. The rows use the model labels without the separate reasoning suffix.

| Model | Ambiguous inputs | Short facts | One-line coding |
| --- | ---: | ---: | ---: |
| GPT-4o mini | 72.5 | 104.5 | 372.5 |
| GPT-5.2 | 190 | 49.5 | 21 |
| Claude Opus 4.5 | 217.5 | 50.5 | 23 |
| Claude Sonnet 4.5 | 283.5 | 130 | 441.5 |

For a command, Opus 4.5 was much shorter by this measure than GPT-4o mini. On ambiguous inputs the direction reversed. This preprint measured excess length, leaving correctness, empathy and preference open. A model benchmark cannot establish a universal winner between today's chat apps or a causal effect of price. The [Spare Me pilot](../evals/README.md) compares instructions within one environment.

## What goes wrong in a reply

The examples below illustrate failure modes. They are original examples, separate from the recorded [pilot answers](../evals/pilot.json).

| Failure | What the reader experiences | Better behavior |
| --- | --- | --- |
| Delayed answer | “Great question. Let's explore…” before a yes or no | Start with the verdict and its decisive reason. |
| Repeated conclusion | One fact appears in the intro, bullets and summary | Keep the version closest to the action. |
| False emphasis | Six bold headings give every detail equal weight | Highlight the one number or exception that changes the decision. |
| Option dumping | Five plausible choices leave the original decision untouched | Use the user's constraints to choose. Give a threshold when the answer depends on an unknown. |
| Reflexive agreement | “Exactly” endorses a mistaken calculation | Recalculate independently and give the corrected sentence. |
| Unnecessary pushback | A request for a warmer email becomes a critique of the user's strategy | Correct material errors. Respect harmless preferences. |
| Empty caution | A generic disclaimer buries the one real risk | Name the concrete consequence before the risky step. |
| Confident guessing | An old screenshot becomes today's price | Date the evidence, name the missing fact and give the shortest way to check. |
| Citation theater | A nearby link mentions the topic without supporting the claim | Check the passage, date, version and scope. Narrow or remove unsupported claims. |
| Lost context | A new delivery date wipes out the earlier budget | Apply corrections while retaining constraints that still hold. |
| Unnecessary questions | The assistant asks for a preference already inferable from the request | Proceed on a low-risk assumption. Ask when the missing detail could change the outcome. |
| False completion | “Done” masks a failed upload or a test that never ran | Distinguish attempted, produced and verified. State the smallest recovery step. |
| Format drift | A preface breaks JSON, a command or a ready-to-send message | Return exactly the requested artifact. |
| Robotic empathy | A vulnerable disclosure gets a productivity checklist | Acknowledge the experience and respect requests to just listen. |
| Excess compression | The shorter answer loses units, a deadline or an exception | Check what has to survive before deleting text. |
| Unasked expansion | A one-line bug fix becomes a rewrite | Preserve the interface, fix the defect and check the edge case. |

## Which fixes have evidence?

| Evidence | What it supports here | Limit |
| --- | --- | --- |
| [Dubois et al., Length-Controlled AlpacaEval](https://arxiv.org/abs/2404.04475) | Automated judges can reward verbosity. Hide labels and judge correctness before reading length. | Human priorities still vary. |
| [Zhao et al., ACL 2025](https://aclanthology.org/2025.findings-acl.161/) | In their long-form experiments, factual precision fell as answers stretched beyond reliable knowledge. Avoid unsupported embellishment. | Short answers can be false too. |
| [OpenAI on hallucinations](https://openai.com/index/why-language-models-hallucinate/) and [Anthropic's grounding guidance](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) | Reward appropriate uncertainty and ask for support from inspected evidence. | Instructions cannot supply missing information, tools or reasoning ability. |
| [Gao et al., ALCE](https://aclanthology.org/2023.emnlp-main.398/) | Check whether citations actually support each claim and cover the claims needing evidence. | A well-formatted bibliography alone tells us little. |
| [Anthropic's sycophancy study](https://www.anthropic.com/research/towards-understanding-sycophancy-in-language-models) | Several assistants sometimes favored the user's view over truth. Recheck a premise before endorsing it. | The paper studies specific models and tasks. |
| [Liu et al., Lost in the Middle](https://aclanthology.org/2024.tacl-1.9/) | Recall varied with the location of information in long inputs. Recheck earlier constraints and later corrections. | A checklist cannot recover truncated or inaccessible messages. |
| [Anthropic's Claude Code postmortem](https://www.anthropic.com/research/april-23-postmortem) | A length instruction was associated with a 3% drop on one evaluation for two Opus versions. Give depth requests priority over a word cap. | This was a coding product and one reported evaluation. |

## Rules we deliberately left out

- **Always lead with warnings.** It trains the reader to ignore warnings. Lead with a real blocker when acting on the answer would otherwise go wrong.
- **Always give three blind spots, three ripple effects and a closing maxim.** A quota invites the assistant to fill space after the useful point. Check objections quietly and surface the one that changes the recommendation.
- **Always ask before starting.** If the break-even point is four uses, give that point. Asking for exact usage can wait.
- **Always choose one.** When the evidence cannot distinguish two options, name the missing condition. A made-up tie-breaker is another hallucination.
- **Always speak as an expert.** The useful behavior is the check an expert performs. A confident job title supplies no evidence.
- **Always sound witty.** A joke that lands in a casual chat can be cruel in a painful one. Follow the reader's tone.

## Why this stack

[Agent Skills](https://agentskills.io/specification) supports a portable Markdown entry point. Short [custom instructions](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions) reach people whose apps lack skill uploads. Both here share the same opening paragraphs. The extended skill adds task-specific guidance and examples. No proxy, plugin server or model API is necessary.

Related work solves adjacent problems. [Caveman](https://github.com/JuliusBrussee/caveman) targets token use, [Crisp](https://github.com/shubhamV123/crisp) emphasizes terse technical replies, and [Humanizer](https://github.com/blader/humanizer) edits AI-sounding writing. Spare Me's most useful test is whether a reader can still make the right decision after the edit. Try the [blind comparison](../try.html?raw=1) and judge it yourself.
