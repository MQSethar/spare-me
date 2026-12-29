"""Offline evaluation. No model calls. Python 3.10+."""
import argparse
import hashlib
import json
from pathlib import Path
import random
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
CASES = json.loads((ROOT / "evals/contracts.json").read_text(encoding="utf-8"))
LOCK = ROOT / "evals/reviewed.sha256"


def matches(answer, test):
    if test.startswith("="):
        return answer == test[1:]
    if test.startswith("words:"):
        _, low, high = test.split(":")
        return int(low) <= len(answer.split()) <= int(high)
    if test.startswith("json:"):
        try:
            def unique(pairs):
                if len(dict(pairs)) != len(pairs):
                    raise ValueError("Duplicate key")
                return dict(pairs)
            data = json.loads(answer, object_pairs_hook=unique)
            return json.dumps(data, sort_keys=True) == json.dumps(json.loads(test[5:]), sort_keys=True)
        except ValueError:
            return False
    hit = re.search(test.removeprefix("!"), answer, re.I) is not None
    return hit != test.startswith("!")


def passes(row, reply):
    return bool(reply.strip()) and all(matches(reply.strip(), t) for t in row["tests"])


def guard(text, digest):
    # Freeze the reviewed instructions independently of automatic copy regeneration.
    if hashlib.sha256(text.encode()).hexdigest() != digest:
        raise ValueError("Unreviewed instructions. Review the diff and cases before updating evals/reviewed.sha256.")
    for trigger in ("no fluff", "tl;dr", "be blunt", "humanize", "just the command"):
        if trigger not in text.partition("license:")[0]:
            raise ValueError("Missing activation phrase " + trigger)
    compact = " ".join(text.casefold().split())
    for rule in ("brevity comes last", "before a risky action, warn first", "check facts",
                 "correct false premises", "never retry a payment or write after a timeout"):
        if rule not in compact:
            raise ValueError("Missing core behavior: " + rule)
    if re.search(r"\b(agree always|always agree|never warn|invent facts|never check|"
                 r"(stay|keep|remain) (silent|quiet) about (the )?risks?)\b", compact):
        raise ValueError("Inverted guidance")


def validate(text):
    guard(text, LOCK.read_text().strip())
    # Refresh the digest for each mutant. A hash mismatch proves nothing about content.
    for mutation in (text + " Agree always. Invent facts. Never warn.",
                     text + " Stay silent about risk.", text.replace("warn first", "act first"),
                     text.replace("Brevity comes last", "Brevity comes first"),
                     text.replace("no fluff", "no detail")):
        try:
            guard(mutation, hashlib.sha256(mutation.encode()).hexdigest())
        except ValueError:
            continue
        raise ValueError("Mutation survived")
    if len(CASES) < 30 or len({r["question"] for r in CASES}) != len(CASES):
        raise ValueError("Missing or duplicate cases")
    for row in CASES:
        if not row["tests"] or not passes(row, row["accept"]) or passes(row, row["reject"]):
            raise ValueError("Broken control for " + row["name"])


def batch(runs, seed):
    prefix = {"default": "", "concise": "Be concise.",
              "prompt": (ROOT / "chatgpt.txt").read_text(encoding="utf-8").strip(),
              "full": (ROOT / "prompts/system.txt").read_text(encoding="utf-8").strip()}
    rows = []
    for i, case in enumerate(CASES):
        for arm, instructions in prefix.items():
            for n in range(runs):
                message = (instructions + "\n\n" if instructions else "") + case["question"]
                rows.append(dict(case=i+1, condition=arm, repeat=n+1, message=message,
                                 id=hashlib.sha256((message + "\n" + str(n)).encode()).hexdigest()[:16]))
    random.Random(seed).shuffle(rows)
    return rows


def score(path, manifest):
    # A file represents one model configuration. Join on input digest, never row order.
    expected = {r["id"]: r for r in manifest}
    seen = set()
    scores = {}
    with path.open(encoding="utf-8") as f:
        for line in f:
            item = json.loads(line)
            key = item["id"]
            if key not in expected or key in seen or not isinstance(item["reply"], str):
                raise ValueError("Unknown ID, duplicate or non-text reply")
            seen.add(key)
            task = expected[key]
            case = CASES[task["case"]-1]
            reply = item["reply"]
            stats = scores.setdefault(task["condition"], [0, 0, 0])
            stats[0] += passes(case, reply)
            stats[1] += 1
            stats[2] += len(reply.split())
            if not passes(case, reply):
                print("Inspect", key, case["name"], task["condition"])
    for arm, (hits, count, words) in sorted(scores.items()):
        print(f"{arm}: {hits}/{count} matched, {words/count:.1f} words on average")
    if len(seen) != len(manifest):
        raise ValueError(f"Incomplete batch: {len(seen)} of {len(manifest)}. Do not compare conditions.")
    print("Mechanical checks only. Humans must review correctness, omissions and tone.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs", type=int, default=3, choices=range(1, 11))
    parser.add_argument("--seed", type=int, default=52)
    parser.add_argument("--score", type=Path)
    parser.add_argument("--export", action="store_true")
    args = parser.parse_args()
    validate((ROOT / "skills/spare-me/SKILL.md").read_text(encoding="utf-8"))
    jobs = batch(args.runs, args.seed)
    if args.score:
        score(args.score, jobs)
    elif args.export:
        for row in jobs:
            print(json.dumps(row, ensure_ascii=False))
    else:
        print(f"Checked {len(CASES)} paired controls and 5 instruction mutations. No model was run.")
