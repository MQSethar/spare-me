# Help make one answer better

Bring a short example where the assistant missed the point. You can help without writing code or running an expensive model.

## Five minutes

1. [Compare two replies](https://mqsethar.github.io/spare-me/try.html) before revealing the labels. Check the facts and requested format first.
2. Pick one thing the better answer kept, or one thing both missed. A tie is useful. If one reply dropped an exception, tell us who would act differently because of it.
3. [Share the result](https://github.com/MQSethar/spare-me/issues/new?template=trial.md). Use fictional details and include failures. Never paste private chat history.

If someone can’t find a setting, [tell us where they got stuck](https://github.com/MQSethar/spare-me/issues/new?template=setup.md). A phone model, app name and the last menu label you saw are enough to start.

For a first pull request, try correcting a menu path in [the setup guide](HOW-TO-USE.md), supplying a counterexample to an existing rule or adding a small reproducible test. No issue is needed for a typo. Discuss a new platform, dependency or default behavior first.

## Choose the right file

| Change | Edit | Check |
| --- | --- | --- |
| How an answer reads | [Canonical skill](skills/spare-me/SKILL.md) | Give a failing prompt and a case where the new instruction should stay quiet. |
| Install or uninstall steps | [Setup guide](HOW-TO-USE.md) | Use a fresh profile and name the app version. |
| Examples and scoring | [Evaluation guide](evals/README.md) | Keep old replies intact. Include controls, ties and omissions. |
| Website | `index.html`, `site.css`, `site.js` or [guide renderer](tools/pages.py) | Test keyboard use, narrow screens and a blocked clipboard. |
| Listings | [Publishing guide](docs/publish.md) | Link to the owner’s public entry. Keep private correspondence out. |

## Run the checks

Use Git and Python 3.10 or later in a checkout. No API key is needed. Work on a branch in your own fork. Review every changed file before committing.

The text before “When it matters” also serves as the short prompt. Keep it within 1,500 characters. For an intentional change to the skill, review the diff and add a failing case and a passing control in [the test set](evals/contracts.json). Only then update the reviewed digest with `sha256sum skills/spare-me/SKILL.md | cut -d" " -f1 > evals/reviewed.sha256`. The digest detects changes. It cannot judge wording.

After editing the skill, examples or logo, regenerate the copies including the Claude output style.

```sh
python3 tools/check.py --sync
git diff --stat
git diff --check
```

Review and commit your changes. The archive check reads the committed skill. Then run the following from the project root. Chrome or Chromium is needed for the last command. GitHub Actions runs it if you don't have Chrome locally.

```sh
python3 tools/check.py
python3 tools/build.py
python3 tools/browser_check.py
```

Open `_site/index.html` to review the built site. Keep `_site` out of Git. For a comparison that others can repeat, follow the [independent test protocol](evals/README.md#independent-replication).

The optional `bash tools/install_check.sh` downloads and executes third-party clients through npm. Review the script and use a disposable environment. CI runs those clients separately from the deployment job.

## Send a pull request

Keep one purpose per change. Explain what a reader gains, include the test you ran and name anything you couldn't verify. Use the [pull request checklist](.github/PULL_REQUEST_TEMPLATE.md). Follow the [code of conduct](CODE_OF_CONDUCT.md). Use [private reporting](SECURITY.md) for security concerns.

Keep package versions aligned. Check the tagged installation and verify each download before announcing a release.
