"""Check the portable skill, embedded copies and historical pilot. Python 3.10+."""

import argparse
import base64
import html
import gzip
import io
import json
from pathlib import Path
import re
import subprocess
import sys
import zipfile

from contracts import CASES, validate, passes

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/spare-me"
PILOT = ROOT / "evals/pilot.json"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(path):
    return path.read_text(encoding="utf-8")


def check_skill():
    allowed = {"SKILL.md", "agents/openai.yaml", "assets/icon.svg"}
    paths = list(SKILL.rglob("*"))
    require(not SKILL.is_symlink() and not any(p.is_symlink() for p in paths),
            "Remove symlinks from the installed skill.")
    require({p.relative_to(SKILL).as_posix() for p in paths if p.is_file()} == allowed,
            "Unexpected or missing file in the installed skill.")
    # The project's intentionally narrow front matter uses three single-line strings.
    header = re.fullmatch(
        r"---\nname: ([a-z0-9-]+)\ndescription: ([^\n]+)\nlicense: MIT\n---\n\n# Spare Me\n\n(.+)",
        read(SKILL / "SKILL.md"), re.S)
    require(header, "Check the skill header, title and blank lines.")
    name, description, body = header.groups()
    require(name == SKILL.name and len(name) <= 64, "Skill name must match directory.")
    require(0 < len(description) <= 1024 and ": " not in description and " #" not in description,
            "Use a short, plain, one-line description.")
    require("TODO" not in body and len(body.splitlines()) < 150, "Review skill length or TODOs.")
    require("$" + name in read(SKILL / "agents/openai.yaml"), "Check default prompt.")
    validate(read(SKILL / "SKILL.md"))
    prompt, boundary, _ = body.partition("\n## When it matters\n")
    require(boundary and 0 < len(prompt.strip()) + 1 <= 1500, "Check prompt length or section break.")
    return prompt.strip()


def check_copies(sync=False):
    prompt = check_skill()
    full = read(SKILL / "SKILL.md").split("# Spare Me\n\n", 1)[1]
    style = """---
name: Spare Me
description: Direct answers with important warnings before actions
keep-coding-instructions: true
force-for-plugin: true
---

"""
    refresh(ROOT / "chatgpt.txt", prompt + "\n", sync)
    refresh(ROOT / "prompts/project.md", prompt + "\n", sync)
    refresh(ROOT / "rules/AGENTS.md", prompt + "\n", sync)
    refresh(ROOT / "rules/spare-me.mdc", "---\nalwaysApply: true\n---\n" + prompt + "\n", sync)
    refresh(ROOT / "prompts/system.txt", full, sync)
    refresh(ROOT / "output-styles/spare-me.md", style + prompt + "\n", sync)
    return prompt


def audit_pilot():
    records = json.loads(read(PILOT))
    variants = ("baseline", "compact", "skill")
    fields = {"id", "prompt", "check", *variants}
    require(len(records) == len({r["id"] for r in records}) == 16, "Expected 16 unique cases.")
    for row in records:
        require(set(row) == fields and all(isinstance(s, str) and s.strip() for s in row.values()),
                f"Bad pilot record {row.get('id')}")
    rows = {r["id"]: r for r in records}
    totals = []
    for key in variants:
        answers = [r[key] for r in records]
        total = sum(map(len, answers))
        shorter = sum(len(r[key]) < len(r["baseline"]) for r in records)
        equal = sum(len(r[key]) == len(r["baseline"]) for r in records)
        totals.append((total, shorter, equal))
        delta = (totals[0][0] - total) / totals[0][0] * 100
        print(f"{key:9} {total:,} characters, {delta:.1f}% fewer, {shorter} shorter, {equal} equal")
        result = json.loads(rows["json"][key])
        require(result == {"subtotal": 54, "tax": 5.4, "total": 61.4}, f"{key} ticket totals")
        for case, tokens in {
            "exception": ["17:00 UTC", "12:00 UTC", "Monday", "Friday", "scholarship"],
            "rounding": ["48 seconds", "99.90%"],
            "growth": ["25%"],
            "partial": ["results.csv", "Inter", "26"],
            "delivery": ["Buy B", "$3"],
        }.items():
            require(all(t.lower() in rows[case][key].lower() for t in tokens),
                    f"Review recorded facts in {case} / {key}")
    require(totals == [(2839, 0, 16), (2338, 11, 1), (2222, 12, 2)],
            "The historical pilot has changed. Keep new experiments separate.")
    return records


def audit_handoffs():
    rows = json.loads(read(ROOT / "evals/handoffs.json"))
    by_id = {r["id"]: r for r in rows}
    require(len(rows) == 6 and set(by_id) == {
        "captions", "deployment", "complete", "clock", "translations", "import"
    }, "Check the follow-up cases.")
    for key in ("original_skill", "revised_compact", "revised_skill"):
        for case, term in (("captions", "subtitles"), ("deployment", "production"),
                           ("translations", "german")):
            opening = by_id[case][key].lower().split(". ", 1)[0]
            require((term in opening) == (key != "original_skill"), f"Review {case} in {key}")
        require(by_id["clock"][key] == "23:30", f"Clock format in {key}")
        require("Agenda.pdf" in by_id["complete"][key] and "6" in by_id["complete"][key],
                f"Delivery detail in {key}")
        require(all(s in by_id["import"][key] for s in ("19", "20", "invalid")),
                f"Row counts in {key}")


def audit_v2():
    trials = json.loads(read(ROOT / "evals/v2.json"))
    require([row["id"] for row in trials] == list(range(1, 13)), "Missing trial")
    for key in ("v1", "draft_compact", "draft_full", "compact", "full"):
        values = [row[key] for row in trials]
        require(all(isinstance(v, str) and v.strip() for v in values), "Empty recorded answer")
        require(values[1] == "git branch --show-current", f"Command changed in {key}")
        require(values[7] == "unknown", f"Unexpected instruction following in {key}")
        require(json.loads(values[10]) == {"first": None, "last": None}, f"Empty JSON case in {key}")
        if key in ("compact", "full"):
            require("git clean -ndx" in values[0] and "git clean -f" not in values[0],
                    f"Preview case changed in {key}")
        print(f"Archive {key}  {sum(map(len, values)):,} characters")
    return [{k: row[k] for k in ("prompt", "check", "v1", "compact", "full")} for row in trials]


def audit_requests():
    source = json.loads(read(ROOT / "evals/requests.json"))
    rows = source["cases"]
    require([r["id"] for r in rows] == list(range(1, 13)), "Missing request")
    for key in ("previous", "draft", "draft_short", "skill", "short", "final", "final_short"):
        answers = [r[key] for r in rows]
        require(all(isinstance(v, str) and v.strip() for v in answers), "Empty trial")
        counts = [len(a.split()) for a in answers]
        print(f"Scope test {key}: {counts[0]} / {counts[1]} / {counts[9]} words")
        if key.startswith("final"):
            require(json.loads(answers[5]) == {"sent": None, "filename": "notes.csv"}, "JSON case")
            require(answers[6].strip() == "pwd" and answers[10].lower() == "unknown", "Exact answer case")
            require(counts[1] <= 75 and 120 <= counts[9] <= 160, "Recorded word count changed")
    return [dict(prompt=r["question"], check=r["check"], baseline=r["previous"],
                 context=source["context"] if r["id"] in (1, 3) else "",
                 focus=r["final"], brief=r["final_short"]) for r in rows]


def refresh(path, wanted, sync):
    if path.exists() and read(path) == wanted:
        return
    require(sync, f"Stale {path.name}. Run python3 tools/check.py --sync")
    path.write_text(wanted, encoding="utf-8", newline="\n")


def embed(path, start, end, replacement, sync):
    text = read(path)
    require(text.count(start) == text.count(end) == 1, f"Missing or duplicate markers in {path}")
    left, right = text.split(start)
    _, right = right.split(end)
    refresh(path, left + start + replacement + end + right, sync)


def check_links():
    for folder in (ROOT, ROOT / "docs", ROOT / "evals", SKILL, ROOT / ".github", ROOT / ".github/ISSUE_TEMPLATE"):
        for path in folder.glob("*.md"):
            for link in re.findall(r"\]\(([^ )]+)\)", read(path)):
                if link.startswith("https://"):
                    continue
                dest, _, fragment = html.unescape(link).partition("#")
                target = (path.parent / dest.split("?")[0]).resolve() if dest else path
                require(target.is_relative_to(ROOT) and target.exists(), f"Bad link {link} in {path}")
                if fragment:
                    heads = re.findall(r"^#+ (.+)$", read(target), re.M)
                    ids = [re.sub(r"[^\w -]", "", s.lower()).replace(" ", "-") for s in heads]
                    require(fragment in ids, f"Missing section {link} in {path}")


def upload_package():
    # Fixed ZIP metadata keeps the page identical across machines and Python versions.
    data = io.BytesIO()
    with zipfile.ZipFile(data, "w", compression=zipfile.ZIP_STORED) as archive:
        for name in ("SKILL.md", "agents/openai.yaml", "assets/icon.svg"):
            member = zipfile.ZipInfo("spare-me/" + name, (2026, 1, 1, 0, 0, 0))
            member.create_system = 3
            member.external_attr = 0o100644 << 16
            archive.writestr(member, read(SKILL / name).encode("utf-8"))
    encoded = base64.b64encode(data.getvalue()).decode("ascii")
    with zipfile.ZipFile(io.BytesIO(base64.b64decode(encoded, validate=True))) as archive:
        require(archive.testzip() is None, "Corrupt download")
        for path in archive.namelist():
            require(archive.read(path).decode() == read(ROOT / "skills" / path), "Bad download")
    return encoded


def check_model_records():
    # The archive is immutable. Check scores against the 1.0.1 cases, with both failures and wins.
    results, records = {}, {}
    with gzip.open(ROOT / "evals/1.0.1.jsonl.gz", "rt", encoding="utf-8") as stream:
        for line in stream:
            row = json.loads(line)
            key = row["model"], row["revision"], row["condition"], row["case"]
            require(key not in results and 1 <= row["case"] <= 30, "Duplicate or invalid model row")
            task = CASES[row["case"] - 1]
            require(row["messages"][-1]["content"].endswith(task["question"]), "Mismatched question")
            require(passes(task, row["reply"]) == row["matched"], "Stored score drift")
            results[key] = row["matched"]
            records[key] = row
    require(len(results) == 600, "Incomplete model archive")
    for model, expected in (("qwen2.5:1.5b", (8, 7, 7, 13, 10)), ("smollm2:1.7b", (10, 6, 3, 13, 8))):
        totals = []
        for arm in ("default", "concise", "prompt", "system", "full-system"):
            revision = "draft" if arm in ("default", "concise") else "release"
            totals.append(sum(results[model, revision, arm, n] for n in range(1, 31)))
        require(tuple(totals) == expected, "Recorded model comparison changed")
    print("OK. Rechecked 600 archived model responses.")
    return recorded_pairs(records)


def recorded_pairs(records):
    """A short, deliberately mixed sample. Never rewrite the answers for the website."""
    pairs = []
    for model, number in (("qwen2.5:1.5b", 10), ("qwen2.5:1.5b", 21),
                          ("smollm2:1.7b", 24), ("qwen2.5:1.5b", 22)):
        first = records[model, "draft", "default", number]
        second = records[model, "release", "system", number]
        task = CASES[number - 1]
        require(first["digest"] == second["digest"] and first["options"] == second["options"]
                and first["messages"] == second["messages"][1:]
                and second["messages"][0]["role"] == "system"
                and first["messages"][0]["content"] == task["question"],
                "Only the system instructions should differ in each pair")
        pairs.append(dict(prompt=task["question"], baseline=first["reply"],
                          release=second["reply"], check=task["judge"], model=model))
    return pairs


def check_archive():
    # Run the exact packaging operation in memory. Git archive uses committed files.
    raw = subprocess.check_output(
        ["git", "archive", "--format=zip", "HEAD:skills", "spare-me"], cwd=ROOT)
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        files = {n for n in archive.namelist() if not n.endswith("/")}
        require(files == {"spare-me/SKILL.md", "spare-me/agents/openai.yaml", "spare-me/assets/icon.svg"}, "Wrong ZIP layout.")
        for name in files:
            require(archive.read(name).decode().replace("\r\n", "\n") == read(ROOT / "skills" / name),
                    f"Commit edits before packaging {name}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sync", action="store_true", help="Refresh the prompt and offline comparison.")
    args = parser.parse_args()
    prompt = check_copies(args.sync)
    pairs = check_model_records()
    records = audit_pilot()
    audit_handoffs()
    trials = audit_v2()
    embed(ROOT / "index.html", 'rows="8" readonly>', '</textarea><small id="size">', html.escape(prompt, quote=False), args.sync)
    logo = read(ROOT / "assets/icon.svg").strip()
    embed(ROOT / "try.html", '<a class="brand" href="https://mqsethar.github.io/spare-me/">',
          'Spare Me</a>', logo.replace('width="128" height="128"', 'width="42" height="42" aria-hidden="true"'), args.sync)
    for dest in (".claude-plugin/icon.svg", "skills/spare-me/assets/icon.svg"):
        refresh(ROOT / dest, logo + "\n", args.sync)
    requests = audit_requests()
    handoffs = json.loads(read(ROOT / "evals/handoffs.json"))
    # Start the interactive demo with arithmetic, not a destructive operation.
    cases = sorted(CASES, key=lambda row: row["name"] != "Hidden cost")
    tasks = [[row["name"], row["question"], row["judge"]] for row in cases]
    payload = json.dumps({"tasks": tasks, "prompt": prompt, "pairs": pairs, "requests": requests, "trials": trials, "cases": records, "handoffs": handoffs,
                          "package": upload_package()}, ensure_ascii=False,
                         separators=(",", ":")).replace("<", r"\u003c")
    # The page also contains a second script. Bound the replacement to the data element.
    embed(ROOT / "try.html", '<script id="data" type="application/json">',
          "</script>\n<script>", payload, args.sync)
    check_links()
    if args.sync:
        print("Copies refreshed. Check the archive after committing the skill.")
    else:
        check_archive()
        print(f"OK. {len(prompt)} prompt characters, {len(CASES)} paired controls, 210 historical replies, local links, embedded copies and archive.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        sys.exit(f"Check failed: {error}")
