"""Build the Pages directory and reproducible user downloads with Python 3.10+."""
import base64
import hashlib
import io
import json
import re
import zipfile

from check import ROOT, check_skill, read, require, upload_package

SITE = ROOT / "_site"
SKILL_FILES = ("skills/spare-me/SKILL.md", "skills/spare-me/agents/openai.yaml")
OPENAI = ("plugin.json", ".codex-plugin/plugin.json")
CLAUDE = (".claude-plugin/plugin.json",)


def validate():
    check_skill()
    manifest = json.loads(read(ROOT / "plugin.json"))
    require(manifest["name"] == "spare-me" and manifest["version"], "Plugin id or version missing")
    for filename in OPENAI + CLAUDE:
        spec = json.loads(read(ROOT / filename))
        for field in ("name", "version", "description", "author", "repository", "homepage", "license"):
            require(spec[field] == manifest[field], f"Inconsistent {field} in {filename}")
        require(set(spec) <= {"$schema", "name", "version", "description", "author",
                              "repository", "homepage", "license", "interface", "skills"},
                f"Unexpected capability in {filename}")
    for folder, source in ((".agents/plugins", {"source": "local", "path": "./"}),
                           (".claude-plugin", "./")):
        market = json.loads(read(ROOT / folder / "marketplace.json"))
        entry, = market["plugins"]
        require(market["name"] == entry["name"] == manifest["name"] and entry["source"] == source,
                f"Check marketplace in {folder}")


def plugin(manifests):
    files = {path: path for path in (*manifests, *SKILL_FILES, "LICENSE")}
    if manifests == CLAUDE:
        files[".claude-plugin/icon.svg"] = ".claude-plugin/icon.svg"
    files["README.md"] = "prompts/plugin-readme.md"
    payload = io.BytesIO()
    with zipfile.ZipFile(payload, "w") as archive:
        for path in files:
            member = zipfile.ZipInfo(path, (2026, 1, 1, 0, 0, 0))
            member.create_system = 3
            member.external_attr = 0o100644 << 16
            archive.writestr(member, read(ROOT / files[path]).encode())
    with zipfile.ZipFile(payload) as archive:
        require(archive.namelist() == list(files) and archive.testzip() is None, "Corrupt plugin")
        for path in files:
            require(archive.read(path).decode() == read(ROOT / files[path]), f"Check {path}")
    return payload.getvalue()


def main():
    validate()
    require(not SITE.is_symlink(), "Unexpected output directory")
    SITE.mkdir(exist_ok=True)
    allowed = {"index.html", "try.html", "chatgpt.txt", "prompts", "prompts/system.txt",
               "prompts/project.md", "LICENSE", "spare-me.zip", "spare-me-openai.zip",
               "spare-me-claude.zip", "SHA256SUMS"}
    for path in SITE.rglob("*"):
        require(not path.is_symlink() and path.relative_to(SITE).as_posix() in allowed,
                f"Unexpected {path}. Build in a clean directory.")
    for path in ("index.html", "try.html", "chatgpt.txt", "prompts/system.txt",
                 "prompts/project.md", "LICENSE"):
        target = SITE / path
        target.parent.mkdir(exist_ok=True)
        target.write_bytes(read(ROOT / path).encode())
    (SITE / "spare-me.zip").write_bytes(base64.b64decode(upload_package(), validate=True))
    for kind, manifests in (("openai", OPENAI), ("claude", CLAUDE)):
        (SITE / f"spare-me-{kind}.zip").write_bytes(plugin(manifests))
    files = sorted(path for path in SITE.rglob("*") if path.is_file() and path.name != "SHA256SUMS")
    for href in re.findall(r'href="([^"]+)"', read(SITE / "index.html")):
        if not href.startswith(("https://", "#")):
            require(href == "SHA256SUMS" or SITE / href in files, f"Missing public file {href}")
    lines = [f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.relative_to(SITE).as_posix()}\n"
             for path in files]
    (SITE / "SHA256SUMS").write_bytes("".join(lines).encode())
    print(f"OK. Built {len(files)} files and SHA256SUMS in _site.")


if __name__ == "__main__":
    main()
