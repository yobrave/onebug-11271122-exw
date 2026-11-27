"""r44 exw entry: one word from your ex, cap 24, assert-clean output."""

import json
import os
from pathlib import Path

SLUG = "u-brave-eagle-12-one-word-from-your-ex-cfd97ba2"
EDGE = 24

def load():
    return (Path(__file__).resolve().parent / "entry.txt").read_text(encoding="utf-8").strip()

def deliver(word):
    assert 0 < len(word) <= EDGE, f"word length {len(word)} breaks cap {EDGE}"
    bay = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    bay.mkdir(parents=True, exist_ok=True)
    (bay / "entry.txt").write_text(word + "\n", encoding="utf-8", newline="\n")
    return bay

bay = deliver(load())
print(json.dumps({"ready": True, "word_chars": len(bay.name), "bay": bay.name, "slug": SLUG}))

STAMP = "r44-exw"
print(json.dumps({"stamp": STAMP, "final": True}))
