import json
import os
from pathlib import Path

FLOOR, CEIL = 1, 160
STAMP = "r422mex"


def carry():
    source = Path(__file__).resolve().parent / "entry.txt"
    raw = source.read_text(encoding="utf-8")
    body = raw.strip()
    yard = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    yard.mkdir(parents=True, exist_ok=True)
    (yard / "entry.txt").write_text(body, encoding="utf-8")
    return body


verdict = {"ok": False, "why": "unset"}
try:
    body = carry()
    verdict = {"ok": FLOOR <= len(body) <= CEIL, "why": "carried", "chars": len(body), "stamp": STAMP}
except Exception as problem:
    verdict = {"ok": False, "why": str(problem)[:80]}
print(json.dumps(verdict))
