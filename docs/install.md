# Installation reference

Read [the setup guide](https://mqsethar.github.io/spare-me/guide.html) for every supported route, including removal.

## Development

Use a fresh checkout. Some marketplace installers cache the whole checkout, including local files. Avoid including sensitive material.

Run these from the project root with Python 3.10+ and Git. Keep `_site/` for generated files only.

```sh
python3 tools/check.py
python3 tools/build.py
```

Open the generated site with `python3 -m http.server 8000 --directory _site --bind 127.0.0.1` and visit http://127.0.0.1:8000/. The site, prompt and ZIP downloads come from this folder.

To pin a revision with the GitHub CLI, replace `COMMIT_SHA` below with a reviewed full commit hash. Requires [gh skill](https://cli.github.com/manual/gh_skill_install).

```sh
gh skill install MQSethar/spare-me spare-me@COMMIT_SHA --agent codex
```
