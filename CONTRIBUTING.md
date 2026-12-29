# Help improve Spare Me

A bad answer is more useful than a new slogan. [Open an issue](https://github.com/MQSethar/spare-me/issues/new/choose) with a small, reproducible example. Remove private context, secrets and personal information first. Synthetic examples are welcome.

For changes, name the fact or decision a reader would lose. Try the same request with and without the change, keeping model, tools and settings fixed. Include at least one case where being too brief would hurt. Keep failed runs.

Edit [SKILL.md](skills/spare-me/SKILL.md). The opening paragraphs also serve as the short prompt. Run `python3 tools/check.py --sync` to refresh the copies, then commit your changes and run `python3 tools/check.py` to verify the committed archive. Build the site and ZIPs with `python3 tools/build.py`. Then run `python3 tools/browser_check.py` with Chrome installed to exercise the site and blind comparison. These checks use Python 3.10+ and Git, with Chrome for the UI test. To run the installation tests, review `tools/install_check.sh` first. It downloads and runs the Skills, Claude Code, Gemini and Codex CLIs via npm in disposable profiles. Run `bash tools/install_check.sh` from a clean checkout after building.

The [pilot](evals/README.md) is a historical record. Keep it intact when updating the prompt. Add new trials as separate records with their own methodology. Keep runtime scripts and dependencies out of the installed folder.

For behavior changes, use the [regression checklist](docs/failure-modes.md#regression-checklist). Keep installer code and test fixtures out of the published ZIPs. Keep the version at 1.0.0 until Qasim Sethar explicitly authorizes a change. Track revisions by Git commit. Replace `immediate.md` at the end of each sprint with just the completed work and remaining owner actions.
