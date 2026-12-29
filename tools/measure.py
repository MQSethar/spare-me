"""Measure four instruction variants on a local Ollama instance. Never execute generated text."""
import json
import sys
from urllib.request import Request, urlopen

from contracts import batch, validate, ROOT


def api(path, body=None):
    url = "http://127.0.0.1:11434/api/" + path
    data = json.dumps(body).encode() if body is not None else None
    with urlopen(Request(url, data, {"Content-Type": "application/json"}), timeout=180) as response:
        return json.load(response)


def measure(model):
    validate((ROOT / "skills/spare-me/SKILL.md").read_text(encoding="utf-8"))
    digest = next(item["digest"] for item in api("tags")["models"] if item["name"] == model)
    options = {"temperature": 0, "num_ctx": 4096, "num_predict": 256, "seed": 52}
    print(json.dumps(dict(model=model, digest=digest, ollama=api("version")["version"],
                          options=options)), file=sys.stderr)
    for row in batch(1, 52):
        # No conversation history, tools or model-authored parameters.
        result = api("chat", dict(model=model, stream=False, options=options,
                                   messages=[dict(role="user", content=row["message"])]))
        if not result.get("done") or result.get("prompt_eval_count", 4096) + options["num_predict"] > 4096:
            raise ValueError("Incomplete response or context overflow")
        print(json.dumps(dict(id=row["id"], case=row["case"], condition=row["condition"],
                              reply=result["message"]["content"], end=result.get("done_reason"),
                              tokens=result.get("eval_count"))), flush=True)


if __name__ == "__main__":
    measure(sys.argv[1])
