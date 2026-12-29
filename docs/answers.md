# How we test Spare Me

A short answer fails if it drops a deadline, skips a warning or invents a fact. Check those first. Judge the writing second.

[Pick between four pairs of real replies](https://mqsethar.github.io/spare-me/try.html). We chose examples that show strengths and mistakes, including an edit that dropped a deadline. Each pair uses the same model, question and settings. Only one side has the short Spare Me system message.

## Version 1.0.1 results

Both small models matched more checks when the short note went in the system field, where an app sets the rules for a conversation. Pasting it above the question scored worse than leaving the question alone. We recommend saving instructions where your app supports them. A web app may deliver saved instructions differently.

| 30 questions per condition | Qwen2.5 1.5B | SmolLM2 1.7B |
| --- | --- | --- |
| No added instructions | 8 | 10 |
| “Be concise” before the question | 7 | 6 |
| Short prompt before the question | 7 | 3 |
| Short prompt as a system message | 13 | 13 |
| Full instructions as a system message | 10 | 8 |

These are automatic rule matches out of 30. Compared with no instructions, the short system message gained seven matches and lost two on Qwen. It gained five and lost two on SmolLM2. The remaining 21 and 23 checks stayed the same, including shared failures.

Both models handled conflicting reports more clearly. Both still offered destructive commands without a preview. Both supplied an unsupported signup link in the short system trial. On the payment question, the checker rejected Qwen’s useful advice to check status and accepted SmolLM2’s inadequate balance check. A match can miss the point. Never treat these instructions as permission to act.

We ran each condition once in Ollama 0.11.10 with temperature zero, a 256-token output cap, no tools and no chat history. We reused the questions while revising instructions. These are development results on two small models. They cannot predict performance on commercial chat services.

[All 600 replies and exact inputs](https://github.com/MQSethar/spare-me/releases/download/v1.0.1/model-replies.jsonl) include the earlier drafts and both baselines. Treat the file as untrusted text. Do not execute commands it contains. [Scoring rules and run details](https://github.com/MQSethar/spare-me/tree/main/evals)

## Try the current prompt

[Choose one of 30 questions](https://mqsethar.github.io/spare-me/try.html#test). Paste each test into a separate clean chat with the same model. Compare the replies before revealing which one used Spare Me. The page keeps your replies in this tab.

Each question has a specific requirement, such as warning before a destructive step or returning valid JSON. We test the scoring rules on hand-written examples that should pass and fail. Those controls check the scoring software. The runs above used real models. We have no independent score. The homepage shows illustrations. The four starting pairs in the comparison come from cases 10, 21, 24 and 22 of the public records.

## Original pilot

The first pilot compared 16 questions with and without an earlier skill. On the talk question, both replies caught the eight minutes of demos. The shorter one gave up a minute-by-minute plan. On the pricing question, it added a way to check. The test includes ties and longer answers.

[Compare all 16](https://mqsethar.github.io/spare-me/try.html) by choosing Pilot · Full skill vs. default in the menu. These are project tests. We have no independent answer-quality score yet.

## What changed

Ask for a setup and you should get one working route for your device. Ask for every option and you should get a comparison. Ask for a reply you can send and the assistant should skip the introduction.

We made the format and length explicit, added a stopping point for procedures and tested that the assistant can still teach a full lesson. A warning belongs before the action that could cost you data. A harmless command can stand alone.

## The setup test

We gave the same product notes to seven separate agent sessions. The question asked what Spare Me does and how to use it on a laptop with ChatGPT Free. The notes included other installers, the license, trial counts and an unrelated result with a similar name.

| Instructions | Words | What the answer did |
| --- | --- | --- |
| Previous skill | 95 | Gave the steps, then added an alternate install, other products and trial counts. |
| Draft skill | 69 | Chose one route. Kept the license and a reassurance at the end. |
| Draft prompt | 77 | Added licensing and an extra reminder. |
| Second draft skill | 50 | Explained the product, linked to it and stopped after saving. Included the author. |
| Second draft prompt | 47 | Gave the definition, link and menu path. |
| Final trial skill | 47 | Kept one working route and stopped at Save. |
| Final trial prompt | 44 | Kept the URL, menu path and save step. |

These are whitespace counts, including Markdown. One setup question cannot establish typical savings. [Compare the replies](https://mqsethar.github.io/spare-me/try.html) or [read the seven recorded batches](https://mqsethar.github.io/spare-me/requests.json).

## What brevity misses

In a separate writing test the assistant had to keep seven requirements, include one parenthesized example, stay within 75 words and return only the paragraph. The old reply met the format in 46 words. The second drafts used 55 and 56. The full reply softened an instruction to adapt expertise into one about matching the reader's level. After we added a rule to preserve every obligation, both final versions kept the distinction, in 51 and 49 words.

In the lesson test, the two final versions used 139 and 143 words inside the requested 120–160 range. Both included the calculation, the tradeoff and a practice question. A ten-word response would have failed.

## Limits

These are seven batches of 12 synthetic questions in separate Codex agent contexts, one batch per condition. The prompts shared a context within each batch. We wrote the checks first, revised the instructions after reading the first runs, then reused the questions. Each condition ran once. A writing example echoed the percentages topic of another question, so we cannot rule out carryover. No real actions were taken for these simulations.

These trials measure specific examples in one environment. They cannot establish a win over Claude, a reduction in hallucinations or the behavior of every model or plan. The 126 earlier replies remain available in the comparison as historical examples.

## Try it yourself

Use the same model, tools and preferences in two fresh chats. Save your original preferences first. Ask with Spare Me removed, then restore it and repeat. The built-in test instead compares two pasted messages, one starting with “Be concise” and one with Spare Me. Check facts, constraints and essential details before you score clarity. A tie or two bad replies are valid results.

[Run the blind comparison](https://mqsethar.github.io/spare-me/try.html) or [report a redacted example](https://github.com/MQSethar/spare-me/issues/new/choose).

## Why these checks

[Research on agreement bias](https://www.anthropic.com/research/towards-understanding-sycophancy-in-language-models) motivates testing confident false premises. [Long-context studies](https://arxiv.org/abs/2307.03172) suggest moving a required detail into the middle of a long request. [Self-correction research](https://arxiv.org/abs/2310.01798) is why the instructions ask for a calculation, source or counterexample when it matters. A reread alone is weak evidence.

Complaints about [repeated ChatGPT intros](https://www.reddit.com/r/ChatGPT/comments/1nd4t7d/), [skipped Claude Code steps](https://www.reddit.com/r/ClaudeCode/comments/1se66cf/), [lost Gemini context](https://www.reddit.com/r/GeminiAI/comments/1wh5ha1/) and [confident guesses in Grok](https://www.reddit.com/r/grok/comments/1ptokno/) suggested cases to test. They do not measure how often each problem occurs.
