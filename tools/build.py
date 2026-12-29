"""Build the Pages directory and reproducible user downloads with Python 3.10+."""
import base64
import hashlib
import io
import json
import zipfile

from pages import PAGES, build_guides, verify_links
from check import ROOT, check_copies, read, require, upload_package

SITE = ROOT / "_site"
SKILL_FILES = ("skills/spare-me/SKILL.md", "skills/spare-me/agents/openai.yaml",
               "skills/spare-me/assets/icon.svg")
OPENAI = ("plugin.json", ".codex-plugin/plugin.json")
CLAUDE = (".claude-plugin/plugin.json",)


def validate():
    check_copies()
    manifest = json.loads(read(ROOT / "plugin.json"))
    require(manifest["$schema"] == "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
            and manifest["name"] == "spare-me" and manifest["version"] == "1.0.1", "Plugin id or version missing")
    cli = json.loads(read(ROOT / "package.json"))
    require(cli["version"] == manifest["version"] and cli["bin"] == {"spare-me":"install.mjs"}
            and not any(k in cli for k in ("scripts", "dependencies", "optionalDependencies")),
            "Check CLI version, entry point and dependency-free installation")
    require(manifest["author"]["name"] == "Qasim Sethar", "Check author")
    require(manifest["license"] == "MIT" and
            manifest["repository"] == "https://github.com/MQSethar/spare-me" and
            manifest["homepage"] == "https://mqsethar.github.io/spare-me/" and
            set(manifest["extensions"]) == {"com.openai"}, "Check project identity and license")
    homepage = read(ROOT / "index.html")
    require('<meta name="description" content="' in homepage and
            f'<link rel="canonical" href="{manifest["homepage"]}">' in homepage,
            "Specify a search description and use the plugin homepage as canonical")
    require(manifest["extensions"]["com.openai"]["hooks"] ==
            json.loads(read(ROOT / OPENAI[1]))["hooks"] == "./startup/codex.json", "Check Codex startup")
    hooks = json.loads(read(ROOT / "startup/codex.json"))
    expected = {event: [{"hooks": [{"type": "command", "timeout": 5,
                "command": 'node "${PLUGIN_ROOT}/startup/context.cjs" ' + event}]}]
                for event in ("SessionStart", "SubagentStart")}
    require(hooks == {"hooks":expected}, "Unexpected plugin command")
    interface = manifest["extensions"]["com.openai"]["interface"]
    require(interface["developerName"] == manifest["author"]["name"] and
            interface == json.loads(read(ROOT / OPENAI[1]))["interface"], "OpenAI metadata drift")
    # Public directory limits are stricter than ZIP import limits.
    for key, limit in {"displayName": 30, "shortDescription": 30,
                       "longDescription": 4000, "developerName": 80}.items():
        value = interface[key]
        require(isinstance(value, str) and value.strip() and len(value) <= limit,
                f"OpenAI {key} must contain 1 to {limit} characters")
    starters = interface["defaultPrompt"]
    require(1 <= len(starters) <= 3 and len(set(starters)) == len(starters)
            and all(s.strip() and len(s) <= 128 and "@" not in s for s in starters),
            "Check OpenAI conversation starters")
    require(interface["capabilities"] == [] and interface["category"] == "Productivity",
            "Check the listing category and declared capabilities")
    require(interface["logo"] == interface["composerIcon"] == "./assets/icon.png",
            "The OpenAI icons must match the packaged logo")
    png = (ROOT / "assets/icon.png").read_bytes()
    width, height = (int.from_bytes(png[idx:idx+4], "big") for idx in (16, 20))
    require(png.startswith(b"\x89PNG\r\n\x1a\n") and len(png) <= 5 * 1024 * 1024
            and 48 <= width == height <= 4096, "Check the icon format, size and dimensions")
    for path in (".antigravity-plugin/plugin.json", ".cursor-plugin/plugin.json", "gemini-extension.json"):
        data = json.loads(read(ROOT / path))
        for field in ("name", "version", "description"):
            require(data[field] == manifest[field], f"{path} {field} drifted")
        if path == "gemini-extension.json":
            require(set(data) == {"name", "version", "description", "contextFileName"}
                    and data["contextFileName"] == "rules/AGENTS.md", "Unexpected Gemini capability")
        else:
            require(data["displayName"] == interface["displayName"] == "Spare Me",
                    f"Display name mismatch in {path}")
            common = {"name","description","version","author","displayName","logo"}
            if path.startswith(".cursor"):
                require(set(data) == common | {"skills","rules","license","repository","homepage"}
                        and data["rules"] == "./rules/spare-me.mdc"
                        and data["skills"] == "./skills/" and
                        all(data[k] == manifest[k] for k in ("license","homepage","repository")),
                        "Check Cursor sources, attribution and capability fields")
            else:
                require(set(data) == common | {"$schema","suggestedPrompts"} and
                        data["suggestedPrompts"] == starters, "Check Antigravity components")

            require(data["author"] == manifest["author"] and data["logo"] == "assets/icon.svg",
                    f"Wrong identity in {path}")
    for name in ("skills/spare-me/assets/icon.svg", ".claude-plugin/icon.svg"):
        require(read(ROOT / name) == read(ROOT / "assets/icon.svg"), f"Logo mismatch in {name}")
    for filename in OPENAI + CLAUDE:
        spec = json.loads(read(ROOT / filename))
        for field in ("name", "version", "description", "author", "repository", "homepage", "license"):
            require(spec[field] == manifest[field], f"Inconsistent {field} in {filename}")
        require(set(spec) <= {"$schema", "name", "version", "description", "author",
                              "repository", "homepage", "license", "interface", "skills", "extensions", "hooks"},
                f"Unexpected capability in {filename}")
    require(json.loads(read(ROOT / OPENAI[1]))["skills"] == "./skills/",
            "The Codex source must be the packaged skill directory")
    for folder, source in ((".agents/plugins", {"source": "local", "path": "./"}),
                           (".claude-plugin", "./")):
        market = json.loads(read(ROOT / folder / "marketplace.json"))
        entry, = market["plugins"]
        if folder == ".claude-plugin":
            require(market["owner"] == manifest["author"] and
                    entry["description"] == market["description"] == manifest["description"],
                    "Claude marketplace details differ from the plugin")
        else:
            require(market["interface"]["displayName"] == interface["displayName"]
                    and entry["policy"]["installation"] == "AVAILABLE", "Check Codex marketplace")
        require(market["name"] == entry["name"] == manifest["name"] and entry["source"] == source,
                f"Check marketplace in {folder}")


def plugin(manifests):
    files = {path: path for path in (*manifests, *SKILL_FILES, "LICENSE")}
    if manifests == CLAUDE:
        for file in (".claude-plugin/icon.svg", "output-styles/spare-me.md", "commands/cut.md"):
            files[file] = file
    if manifests == OPENAI:
        files["assets/icon.png"] = "assets/icon.png"
    files["README.md"] = "prompts/plugin-readme.md"
    # Web uploads are data-only. Never ship runtime hooks or dangling references in those ZIPs.
    def content(path):
        data = (ROOT / files[path]).read_bytes()
        if path not in OPENAI:
            return data
        spec = json.loads(data)
        extension = spec["extensions"]["com.openai"] if "extensions" in spec else spec
        del extension["hooks"]
        return (json.dumps(spec, ensure_ascii=False, indent=2) + "\n").encode()

    payload = io.BytesIO()
    with zipfile.ZipFile(payload, "w") as archive:
        for path in files:
            member = zipfile.ZipInfo(path, (2026, 1, 1, 0, 0, 0))
            member.create_system = 3
            member.external_attr = 0o100644 << 16
            archive.writestr(member, content(path))
    with zipfile.ZipFile(payload) as archive:
        require(archive.namelist() == list(files) and archive.testzip() is None, "Corrupt plugin")
        for path in files:
            require(archive.read(path) == content(path), f"Check {path}")
    return payload.getvalue()


def main():
    validate()
    require(not SITE.is_symlink(), "Unexpected output directory")
    SITE.mkdir(exist_ok=True)
    allowed = {"index.html", "sitemap.xml", "try.html", "chatgpt.txt", "prompts", "prompts/system.txt",
               "prompts/project.md", "LICENSE", "spare-me.zip", "spare-me-openai.zip",
               "spare-me-claude.zip", "SHA256SUMS"}
    assets = {"assets/space-grotesk.woff", "assets/space-grotesk-license.txt", "assets/icon.png", "assets/icon.svg", "assets/crab.webp", "site.css", "site.js"}
    copies = {"docs.css":"web/docs.css", "docs.js":"web/docs.js", "requests.json": "evals/requests.json", "prompts/project.txt": "prompts/project.md"}
    allowed.update({"assets", *assets, *PAGES, *copies})
    for path in SITE.rglob("*"):
        require(not path.is_symlink() and path.relative_to(SITE).as_posix() in allowed,
                f"Unexpected {path}. Build in a clean directory.")
    for path in ("index.html", "try.html", "chatgpt.txt", "prompts/system.txt",
                 "prompts/project.md", "LICENSE"):
        target = SITE / path
        target.parent.mkdir(exist_ok=True)
        target.write_bytes(read(ROOT / path).encode())
    for dest, src in {**{item: item for item in assets}, **copies}.items():
        out = SITE / dest
        out.parent.mkdir(exist_ok=True)
        out.write_bytes((ROOT / src).read_bytes())
    build_guides(SITE)
    (SITE / "spare-me.zip").write_bytes(base64.b64decode(upload_package(), validate=True))
    for kind, manifests in (("openai", OPENAI), ("claude", CLAUDE)):
        (SITE / f"spare-me-{kind}.zip").write_bytes(plugin(manifests))
    files = sorted(path for path in SITE.rglob("*") if path.is_file() and path.name != "SHA256SUMS")
    lines = [f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.relative_to(SITE).as_posix()}\n"
             for path in files]
    (SITE / "SHA256SUMS").write_bytes("".join(lines).encode())
    verify_links(SITE)
    print(f"OK. Built {len(files)} files and SHA256SUMS in _site.")


if __name__ == "__main__":
    main()
