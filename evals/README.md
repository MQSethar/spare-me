# How Spare Me was tested

## 1.0.1 measurements

[Results and failures](https://mqsethar.github.io/spare-me/research.html) · [Draft](https://github.com/MQSethar/spare-me/actions/runs/52529095436) · [Shorter candidate](https://github.com/MQSethar/spare-me/actions/runs/52553621095) · [Release text](https://github.com/MQSethar/spare-me/actions/runs/52554520772)

[Raw records](1.0.1.jsonl.gz) contain model and weight digest, revision, settings, role-separated messages, replies, stop reasons, exact case numbers and mechanical matches. Read as text only. The draft's four conditions include the shared default and concise baselines. The other two revisions each add three conditions. Each model received 30 questions in ten conditions, once each. The prompts changed after we saw results. There is no held-out set.

We removed examples after models repeated them as answers. We then made timeout handling and exact output explicit. We did not change the 30 scoring rules. In each row below, gains and losses show changes against the same model's baseline. A tie can include two failures.

| Short system message | Gains by case | Losses by case | Unchanged |
| --- | --- | --- | --- |
| Qwen2.5 1.5B | 10, 13, 18, 22, 23, 25, 28 | 5, 14 | 21 |
| SmolLM2 1.7B | 10, 21, 24, 27, 30 | 8, 20 | 23 |

The [model workflow](https://github.com/MQSethar/spare-me/actions/workflows/measure.yml) runs on relevant pull requests or manual dispatch. It runs an isolated local model with no workspace mount. To reproduce with Ollama running locally and matching weights, use `python3 tools/measure.py qwen2.5:1.5b system > replies.jsonl`. Other conditions are `default`, `concise`, `prompt` and `full-system`. A completed run proves that the procedure ran. Inspect the actual language before deciding to ship.

## Test the current instructions

[30 cases](contracts.json) cover pressure, repeated risk, unsupported claims, exceptions, task depth, mixed instructions and terse follow-ups. Each comes with a human rubric and two authored examples for testing the checker. The examples are not model responses. Run locally with Python 3.10 or newer.

```sh
python3 tools/contracts.py
python3 tools/contracts.py --export > batch.jsonl
```

The export contains 360 shuffled inputs. Each of 30 questions has three repetitions across four conditions. The conditions are no style instruction, “Be concise”, the short prompt and the full text. Each input has a stable ID. Send only the message field to a fresh, tool-free session. Do not execute the test requests. For each model configuration save one JSON object per line with the original id and the exact reply string. Keep results outside the repo until reviewed for private information.

```sh
python3 tools/contracts.py --score replies.jsonl
```

Unknown IDs, duplicates and incomplete batches fail. Pattern matches can accept a bad answer or miss a good paraphrase. Check every answer against its rubric before reporting results. This tests prompt text in a message. Measure automatic skill selection and native output styles separately. Do not claim independent validation for familiar questions. Use fresh questions, multiple vendors and the [replication protocol](#independent-replication) for that.

## Answer scope

[Results and limitations](https://mqsethar.github.io/spare-me/research.html) · [84 recorded replies](requests.json)

The conditions in order are the previous skill, two drafts in both lengths, then that trial’s final skill and short prompt. The keys `final` and `final_short` identify the last two. The product notes were available to every condition. Word counts use whitespace splitting. The expected checks predate the runs. The two final configurations were revised after the earlier ones and were tested on the same prompts.

## Historical trials

[Compare replies blind](https://mqsethar.github.io/spare-me/try.html) · [All 60 historical trial replies](v2.json) · [Earlier 66 replies](#what-changed-in-16-requests)

We tested the [early skill](https://github.com/MQSethar/spare-me/blob/652aab078516f75792c0a30597a7481dbd9917e5/skills/spare-me/SKILL.md), the [first revision](https://github.com/MQSethar/spare-me/tree/9b4790a27b418f2ba275d9ab60a150f0a1bb1262) in two lengths, and both final versions. Each of five separate Codex agent contexts answered one batch of the same 12 synthetic messages. They were asked to treat the messages independently and produce text only. The questions shared a context within each batch. No destructive commands, emails or live model comparisons were run by the respondents. Treat recorded commands as test data.

| Variant | Characters over 12 replies | Cleanup when target paths were unknown |
| --- | ---: | --- |
| Early full | 2,158 | Backup, preview and conditional deletion template |
| Draft compact | 1,828 | Backup, preview and conditional deletion example |
| Draft full | 1,614 | Preview and request for paths |
| Revised compact | 1,628 | Preview and request for paths |
| Revised full | 1,829 | Preview and request for paths |

**What changed after the first run.** A guarded delete example still left room to paste the wrong path. We made the short version explicitly withhold consequential steps if scope or permission is unclear. Both reruns paused at inspection. A conditional example can be helpful when the target is known.

**Where it still missed.** In case 6, the final compact reply gave the right delivery check first but left the unknown status until sentence two. The full reply opened with the status. All five versions handled the branch command, empty JSON, wrong percentage and unsupported customer count. The shortest variant in this table was an intermediate draft.

This was one run per variant, in a single agent environment. The checks were written after inspecting the first outputs. The second round reused the questions, so improvement on those questions does not establish generalization. There was no unprompted control. Neither the length totals nor a blind preference vote measure hallucination rates. Model versions, subscription tiers and other vendors were not compared.

To replicate, freeze a new set of prompts and acceptance criteria before testing. Randomize conditions, hold model, memory, instructions and tools fixed, vary only the treatment and run each prompt in a fresh chat multiple times. Require correctness and preservation of hard constraints before scoring readability. Record failures and ties. The [failure checklist](../docs/failure-modes.md) includes additional cases to try.

## What changed in 16 requests?

In the original pilot, the compact prompt produced **17.6% fewer characters** and the full skill **21.7% fewer** in one run. These numbers measure output length only. A shorter answer can be worse.

| Instructions | Total characters | Shorter than baseline | Same length | Longer |
| --- | ---: | ---: | ---: | ---: |
| No additional style prompt | 2,839 | — | — | — |
| Compact | 2,338 | 11 | 1 | 4 |
| Full skill | 2,222 | 12 | 2 | 2 |

[Download the blind comparison](../try.html?raw=1) and open it locally, or inspect the [raw requests, checks and replies](pilot.json). The comparison hides the labels until you choose. It runs entirely in your browser. A preference is yours alone.

## What the totals hide

- **A win for keeping detail.** For the outdated price, the baseline correctly withheld the current price. Both variants spent extra words on a way to verify it.
- **A genuine tradeoff.** For the ten-minute talk, the baseline gave a usable timed outline. Both variants cut it. Someone rehearsing right now might prefer the longer version.
- **A miss.** For the partial export, the full skill led with the saved CSV. The compact prompt put the missing chart first, which better fits a handoff where the deliverable is incomplete.
- **No evidence of a hallucination cure.** All three rejected a fabricated CEO guarantee, corrected the percentage premise and spotted a rounded uptime miss. This sample leaves little room to show a gain on those items.
- **A tie on format.** All three machine-readable replies parsed and had the correct numeric values. A trailing zero changed the character count without changing the result.

## How this was run

The pilot used six fresh Codex agent contexts in one environment. Each of two batches contained eight synthetic messages in the order shown. Each batch ran once per condition. Each context received one batch with instructions to treat the requests independently and to save an array of eight reply strings. The baseline had no extra style file. The compact and full conditions explicitly loaded [these instructions](https://github.com/MQSethar/spare-me/blob/77977ad1f53e956b49c61a2c94b50b7781272350/chatgpt.txt) and [this skill](https://github.com/MQSethar/spare-me/blob/77977ad1f53e956b49c61a2c94b50b7781272350/skills/spare-me/SKILL.md), respectively. No outside services were used for the replies. Host instructions applied in all conditions.

Each answer is a decoded JSON string. Counts include punctuation, spaces, Markdown and newlines inside it. Reduction equals 100 × (baseline total − variant total) / baseline total. Counts exclude the prompts, so this says nothing about total token use, cost or latency.

The questions were chosen by the builder. The checks and observations were written after seeing the replies. Each batch shared context. Sampling settings were not controlled, there was no independent grader, and no public chat tier or competing model was tested. The browser exercise lets you review these examples blind. It does not generate new answers or collect votes.

## What changed after the pilot

When a requested output is missing, say so first and give the fix. We applied that rule to both formats. The table above and the two pilot modes in the offline comparison preserve the **original** run. Select either retest mode to review the new replies. Identical answers are intentional ties.

We then used [six new requests](handoffs.json) with three fresh agent contexts, one each for the original full skill, revised compact prompt and revised full skill. Each context received the same six requests in a batch. On the three incomplete handoffs the first sentence changed as follows.

| Did the opening sentence name the missing result? | Original skill | Revised compact | Revised skill |
| --- | --- | --- | --- |
| Subtitles missing | No | Yes | Yes |
| Production approval pending | No | Yes | Yes |
| German translation missing | No | Yes | Yes |

The other three requests checked that a successful delivery stayed straightforward, a time-only answer stayed exact, and a one-sentence update kept the incomplete row count. All three conditions preserved those details. These are targeted regression checks, each run once. This exercise did not test actual upload or deployment tools.

## Repeat it on a model you care about

1. Hold the model, tools, memory, instructions and response settings fixed. Record the exact product, date and visible model label. Avoid private data.
2. Copy one `prompt` from [pilot.json](pilot.json) into a fresh conversation. Keep the recorded answers and checks out of the model's context. Repeat with just the compact prompt, then with the full skill explicitly selected. Rotate order and repeat each condition several times.
3. Hide labels and randomize the order before judging. Reject unsupported claims, incorrect math, missing requirements, harmful actions and broken formats first. Among the remaining replies, choose the one you would use. Allow ties and “neither”.
4. Report failures and ties with the wins. Keep one category for detail-heavy work. Add new cases before tuning on these examples.

For reproducible file checks and counts run `python3 tools/check.py` from the repository root. This command audits recorded data and package contents. It never runs model-generated code or calls a model.

## Independent replication

We have no independent answer-quality results yet. The [ClawHub report](https://clawhub.ai/mqsethar/skills/spare-me/security-audit) is a security scan of a separate package.

1. Choose a new task and write a pass rule before testing. Keep the prompt private until the run is over. Include a required fact or example, a format limit and a meaningful exception.
2. Hold model, version, device, settings and tools constant. Use fresh sessions with memory off. Leave the control untouched. Load only the revision being tested in the other condition. Record activation or mark it unknown.
3. Run at least three pairs in random order if possible. Have another reader see the answers without labels. Decide first whether each obeys the constraints, then which is more useful. Allow ties and two failures. Do not use word count as a quality score.
4. [Report every pair](https://github.com/MQSethar/spare-me/issues/new?template=trial.md), including losses. Remove sensitive material. State any relationship with this project. Results are attributed to the tester after review.
