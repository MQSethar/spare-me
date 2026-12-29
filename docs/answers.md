# How we test Spare Me

A short answer fails if it drops a deadline, skips a warning or invents a fact. Check those first. Judge the writing second.

## Try the current prompt

[Choose one of 30 questions](https://mqsethar.github.io/spare-me/try.html#test). Paste each test into a separate clean chat with the same model. Compare the replies before revealing which one used Spare Me. The page keeps your replies in this tab.

Each question has a specific requirement, such as warning before a destructive step or returning valid JSON. We test the scoring rules on hand-written examples that should pass and fail. That checks the scoring software. We have no independent score for the current instructions. The homepage shows illustrative answers.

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

Use the same model, tools and preferences in two fresh chats. Give one the question alone and the other the same question with Spare Me. Check facts, constraints and essential details before you score clarity. A tie or two bad replies are valid results.

[Run the blind comparison](https://mqsethar.github.io/spare-me/try.html) or [report a redacted example](https://github.com/MQSethar/spare-me/issues/new/choose).

## Why these checks

[Research on agreement bias](https://www.anthropic.com/research/towards-understanding-sycophancy-in-language-models) motivates testing confident false premises. [Long-context studies](https://arxiv.org/abs/2307.03172) suggest moving a required detail into the middle of a long request. [Self-correction research](https://arxiv.org/abs/2310.01798) is why the instructions ask for a calculation, source or counterexample when it matters. A reread alone is weak evidence.

Complaints about [repeated ChatGPT intros](https://www.reddit.com/r/ChatGPT/comments/1nd4t7d/), [skipped Claude Code steps](https://www.reddit.com/r/ClaudeCode/comments/1se66cf/), [lost Gemini context](https://www.reddit.com/r/GeminiAI/comments/1wh5ha1/) and [confident guesses in Grok](https://www.reddit.com/r/grok/comments/1ptokno/) suggested cases to test. They do not measure how often each problem occurs.
