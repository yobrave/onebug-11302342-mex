import json
import os
import sys

CEILING = 160


def validate(content: str):
    stripped = content.strip()
    if not stripped:
        return None, "blank entry"
    if len(stripped) > CEILING:
        return None, f"over ceiling: {len(stripped)}"
    return stripped, "ok"


def emit(content: str) -> str:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(base, exist_ok=True)
    where = os.path.join(base, "entry.txt")
    with open(where, "w", encoding="utf-8", newline="\n") as out:
        out.write(content + "\n")
    return where


if __name__ == "__main__":
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    with open(src, encoding="utf-8") as fh:
        content = fh.read()
    cleaned, verdict = validate(content)
    if cleaned is None:
        print(json.dumps({"accepted": False, "why": verdict}))
        sys.exit(1)
    where = emit(cleaned)
    print(json.dumps({"accepted": True, "chars": len(cleaned), "wrote": where}))
