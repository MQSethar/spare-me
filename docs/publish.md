# Publishing Spare Me

Share the [homepage](https://mqsethar.github.io/spare-me/) with someone who wants a quick start. To show the difference first, share the [four-question comparison](https://mqsethar.github.io/spare-me/try.html). Visitors can pick an answer before seeing which side used Spare Me.

## Share the right link

- Send friends straight to [ChatGPT](https://mqsethar.github.io/spare-me/#chatgpt), [Claude](https://mqsethar.github.io/spare-me/#claude), [Gemini](https://mqsethar.github.io/spare-me/#gemini) or [Grok](https://mqsethar.github.io/spare-me/#grok). Each link shows where to paste the note.
- For a team using coding assistants, share [the setup choices](https://mqsethar.github.io/spare-me/guide.html#coding).
- For someone testing the claims, share [results and failures](https://mqsethar.github.io/spare-me/research.html). The four examples are handpicked. Use the full records when reporting scores.

GitHub Actions rebuilds the site and downloads together. A saved note or imported ZIP stays as it was until the user updates it.

## Publish once

The source is [MQSethar/spare-me](https://github.com/MQSethar/spare-me). Use the root of that public repository for plugins. Use `skills/spare-me` for registries that ask for a skill folder. Use Qasim Sethar as the developer, Spare Me as the display name and `1.0.1` as the package version. Check the release before updating a directory.

- Website · [Spare Me](https://mqsethar.github.io/spare-me/)
- Artwork · [Square PNG](https://mqsethar.github.io/spare-me/assets/icon.png) or [SVG](https://mqsethar.github.io/spare-me/assets/icon.svg)
- Help · [Setup and removal](https://mqsethar.github.io/spare-me/guide.html) and [privacy](https://mqsethar.github.io/spare-me/guide.html#privacy)
- Subtitle · Direct answers in your format
- Short description · A note you save in your AI app so you can stop asking for shorter replies. It asks for the answer first and keeps the details you need.

Use one test request across channels. Ask for the current directory in Bash, command only. Check for just `pwd`. Then ask for a beginner lesson and verify that a requested example survives. A directory entry and a working installation are separate checks.

## GitHub and automatic discovery

### Direct installs

The project includes its own Claude Code and Codex marketplaces. The [native commands](https://mqsethar.github.io/spare-me/guide.html#coding) work from GitHub without waiting for a vendor listing. The [Skills CLI](https://github.com/vercel-labs/skills) handles the same skill for many other agents.

### GitHub Skills

GitHub uses the ordinary release for this repository. The [GitHub CLI publisher](https://cli.github.com/manual/gh_skill_publish) validates the skill, checks the agent-skills topic and creates a release. There is no additional store form.

Keep [previous release tags](https://github.com/MQSethar/spare-me/releases) unchanged. The homepage downloads track the current main branch.

1. Check the approved commit and run `gh skill publish --dry-run` in a clean checkout. Resolve unexpected warnings before any new release.
2. Wait for a new version to be approved before publishing again. Use one release route and confirm its tag in [Releases](https://github.com/MQSethar/spare-me/releases).
3. In a temporary project, install the intended tag and inspect the result with `gh skill list`. To verify this release, use this command.

```sh
gh skill install MQSethar/spare-me spare-me --pin v1.0.1
```

### Gemini CLI

The [Gemini CLI gallery](https://geminicli.com/extensions/?name=MQSetharspare-me) can lag behind the repository. To keep it discoverable, follow these steps.

1. Keep `gemini-extension.json` in the public repository root with the skill under `skills/`.
2. In GitHub's About settings add the topic `gemini-cli-extension`. Leave that tag in place for future builds.
3. Check the [Gemini CLI gallery](https://geminicli.com/extensions/) after the daily crawl. If missing after 48 hours, follow Google's [indexing checks](https://geminicli.com/docs/extensions/releasing/). Indexing depends on GitHub search and validation.

### Skills.sh

[Skills.sh](https://www.skills.sh/docs/faq) lists skills based on genuine installer activity. Share `npx skills add MQSethar/spare-me --skill spare-me`. Leave CI telemetry off. The project is installable even if it has no public leaderboard entry.

## Official directories

### Claude and Claude Code

1. Use a paid Claude account with submission rights. Review the [pre-submission checklist](https://claude.com/docs/plugins/pre-submission-checklist). CI runs `claude plugin validate . --profile directory --strict` on the repository.
2. Open the [Claude developer portal](https://claude.ai/directory/manage/new/plugin). Choose a plugin from GitHub. Enter the repository and use its root for the plugin location.
3. Review the detected skill and public profile. Supply any requested contact or ownership information. Submit once and track the existing submission in [Manage](https://claude.ai/directory/manage).
4. After approval choose Publish. Check availability in Claude and the synced Claude Code account. For updates use the existing listing. [Anthropic's publishing process](https://code.claude.com/docs/en/plugins/publish)

### ChatGPT and Codex

1. Check [eligibility](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) first. OpenAI limits directory submissions of skills-only plugins to selected publishers. Personal ZIP imports and public listing have different requirements.
2. In [OpenAI Platform](https://platform.openai.com/plugins) choose the organization and project that will own the plugin. Select Upload new or existing plugin. Choose a verified developer identity. The directory uses the name on that identity, so check that it reads Qasim Sethar before going further.
3. Upload the [OpenAI ZIP](https://mqsethar.github.io/spare-me/spare-me-openai.zip). Check Metadata & Skills, artwork and the public developer name. Keep the subtitle within 30 characters. Resolve validation findings. If eligible, submit the draft for review and publish after approval. Keep this listing for later revisions.
4. If your account cannot submit, keep using the direct install. Adding a server simply to qualify would change what users are trusting. [Official submission steps](https://developers.openai.com/plugins/deploy/submission)

### Cursor and Grok Build

1. Open the [publisher page](https://cursor.com/marketplace/publish) and check for the existing application before starting a new one.
2. Supply the public repository as a single plugin. The project contains a portable manifest and `.cursor-plugin/plugin.json`. Check the skill path, icon and attribution.
3. Preview, submit and track the review. Confirm which clients the resulting listing covers before claiming availability. [Plugin reference](https://cursor.com/docs/plugins/building)

### Google Antigravity

Check for an existing application before submitting.

1. Open [Validate Antigravity](https://github.com/MQSethar/spare-me/actions/workflows/antigravity.yml). Check the latest run for your revision or choose Run workflow on main. The job runs the official CLI in a temporary profile, checks the standalone package in strict mode and tests a local installation. Resolve any warnings about Antigravity files before submitting. The project includes `.antigravity-plugin/plugin.json`, a bundled logo, starter prompts and a README.
2. Use Google's [partner intake form](https://forms.gle/2EX5RFYPoJe1UgxR9) with an email you want Google to use for follow-up. Choose Next and use the repository, publisher name and description above. Follow the review instructions in [Build plugins](https://antigravity.google/docs/build-plugins/).
3. Verify the Marketplace entry before promoting it. The skill installer remains available while a review is pending.

### GitHub Copilot

The Skills CLI or a project skill works today. For community discovery, first check the current [Awesome Copilot contribution policy](https://github.com/github/awesome-copilot#contributing). If a general writing skill fits and there is no equivalent, fork the repository, add just the skill folder, run their checks and open one focused pull request. That is a maintained collection with its own review. Publishing a duplicate copy means maintaining it separately.

## Other options

### ClawHub for OpenClaw

The [existing entry](https://clawhub.ai/mqsethar/skills/spare-me) is a skill. Its registry license is MIT-0. The repository uses MIT. Review [ClawHub’s licensing and publication process](https://docs.openclaw.ai/clawhub/publishing) before updating. Check the owner, open the existing entry and choose a new version only when ready to replace the uploaded snapshot. Use the folder `skills/spare-me`. Check the listing and install in a fresh workspace. A second plugin entry is unnecessary.

### Grok community directories

The submission is live on [Grok Bot Directory](https://grok-bot.directory/apps/spare-me) and [Grok Build Directory](https://grok-build.directory/plugins/spare-me). Check [Your submissions](https://grok-bot.directory/my-bots) first. For a new listing, open the [community app form](https://grok-bot.directory/submit?kind=app) and sign in. Choose App. Paste the public GitHub URL. Confirm Spare Me and one detected skill, then submit once. Track the existing submission. The form covers Grok Bot Directory and Grok Build Directory. The official Grok Marketplace has a separate review.

### Agensi

Wait until the prompt is stable. If people request this channel, use [Creator Mode](https://www.agensi.io/learn/how-to-sell-skills-on-agensi), choose a free listing, upload the skill in the requested layout and review its permissions. Keep one listing and link back to the canonical source.

### ChatGPT Store and Gemini Gems

For an audience that wants a dedicated assistant, a [public GPT](https://help.openai.com/en/articles/8798878-sharing-and-publishing-gpts) or a [Gem](https://support.google.com/gemini/answer/15146780) is a separate product. Create it in the builder, use the [full text](https://mqsethar.github.io/spare-me/prompts/system.txt), add the logo where supported and test privately. Choose the public option only after reviewing the profile and sharing settings. These copies need manual updates and only apply inside their own conversations.

### Other clients and catalogs

OpenCode, Grok chat, local models and editors can use the [existing skill or instructions](https://mqsethar.github.io/spare-me/guide.html). Community catalogs such as [SkillsMP](https://skillsmp.com/) may discover a public repository. Check the exact owner and source before linking a listing. The npm installer runs from GitHub.

## Updates

1. For a website or guide change, keep the existing downloads intact. For a change to the instructions, edit the canonical skill and refresh the generated copies. Test on a branch. The [checks](https://github.com/MQSethar/spare-me/actions) include package, browser and real installer tests.
2. Merge a passing revision to main. GitHub Actions publishes Pages and verifies the downloadable files against the build. Direct URLs stay the same.
3. Reopen a clean client and compare the installed instructions with the source. Cached plugins and ZIP imports can stay on an earlier revision. Reinstall if necessary. Keep the Git commit as the precise revision identifier.
4. For reviewed listings, update the existing entry only when a change is ready for review. If a registry requires a new version, wait for explicit version approval. Never create a second listing just to refresh it.
