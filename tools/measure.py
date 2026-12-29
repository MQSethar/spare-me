"""Measure one instruction variant on a local Ollama instance. Never execute generated text."""
import hashlib
import json
import sys
from urllib.request import Request, urlopen

from contracts import batch, validate, ROOT, CASES, passes


def api(path, body=None):
    url = "http://127.0.0.1:11434/api/" + path
    data = json.dumps(body).encode() if body is not None else None
    with urlopen(Request(url, data, {"Content-Type": "application/json"}), timeout=180) as response:
        return json.load(response)


def measure(model, arm):
    validate((ROOT / "skills/spare-me/SKILL.md").read_text(encoding="utf-8"))
    digest = next(item["digest"] for item in api("tags")["models"] if item["name"] == model)
    options = {"temperature": 0, "num_ctx": 4096, "num_predict": 256, "seed": 52}
    print(json.dumps(dict(model=model, arm=arm, digest=digest, ollama=api("version")["version"],
                          options=options)), file=sys.stderr)
    hits = count = 0
    for row in batch(1, 52):
        role = arm in ("system", "full-system")
        if row["condition"] != {"system": "prompt", "full-system": "full"}.get(arm, arm):
            continue
        case = CASES[row["case"] - 1]
        messages = [dict(role="user", content=row["message"])]
        if role:
            prompt = row["message"].removesuffix("\n\n" + case["question"])
            messages = [dict(role="system", content=prompt), dict(role="user", content=case["question"])]
            row["id"] = hashlib.sha256(json.dumps(messages).encode()).hexdigest()[:16]
        # No conversation history, tools or model-authored parameters.
        result = api("chat", dict(model=model, stream=False, options=options,
                                   messages=messages))
        if not result.get("done") or result.get("prompt_eval_count", 4096) + options["num_predict"] > 4096:
            raise ValueError("Incomplete response or context overflow")
        hits += passes(case, result["message"]["content"])
        count += 1
        print(json.dumps(dict(id=row["id"], case=row["case"], condition=arm,
                              reply=result["message"]["content"], end=result.get("done_reason"),
                              tokens=result.get("eval_count"))), flush=True)


    if count != len(CASES):
        raise ValueError("Incomplete run")
    print(f"{arm}: {hits}/{count} matched, check the raw answers.", file=sys.stderr)


if __name__ == "__main__":
    measure(sys.argv[1], sys.argv[2])
