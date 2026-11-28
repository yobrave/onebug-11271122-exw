import json
import os
import pathlib

CAP = 24


def build():
    home = pathlib.Path(__file__).resolve().parent
    raw = (home / "entry.txt").read_bytes()
    word = raw.decode("utf-8").strip()
    return {
        "word_from_your_ex": word,
        "characters": len(word),
        "passes_gate": 1 <= len(word) <= CAP,
        "single_word": len(word.split()) == 1,
        "bytes": len(raw),
    }


def publish(report):
    if not report["passes_gate"]:
        return None
    target = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(report["word_from_your_ex"], encoding="utf-8")
    return str(target / "entry.txt")


report = build()
report["published_to"] = publish(report)
print(json.dumps(report, ensure_ascii=False))
