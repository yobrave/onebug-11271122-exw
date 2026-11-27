# exw ex's-word keeper - u-brave-eagle-12-one-word-from-your-ex-cfd97ba2
# round 1127-1122: stash the single word for the judging tray.
import json, os
from pathlib import Path

LEDGER = {"read": 0, "vetted": 0, "stashed": 0}
NOOK = Path(__file__).resolve().parent


def keeper():
    def read():
        LEDGER["read"] += 1
        return (NOOK / "entry.txt").read_text(encoding="utf-8").strip()

    def vet(t):
        LEDGER["vetted"] += 1
        if not t:
            return "no word given"
        if any(c.isspace() for c in t):
            return "that is more than one word"
        return None

    def stash(t):
        LEDGER["stashed"] += 1
        bin = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
        bin.mkdir(parents=True, exist_ok=True)
        card = bin / "entry.txt"
        card.write_text(t + "\n", encoding="utf-8", newline="\n")
        return card

    return read, vet, stash


def main():
    read, vet, stash = keeper()
    t = read()
    why = vet(t)
    if why:
        print(json.dumps({"ok": False, "why": why, "ledger": LEDGER}))
        return 1
    card = stash(t)
    print(json.dumps({"ok": True, "word": t, "card": str(card),
                      "ledger": LEDGER, "round": "1127-1122",
                      "kind": "one word from the ex",
                      "bounty": "u-brave-eagle-12-one-word-from-your-ex-cfd97ba2"}))
    return 0


raise SystemExit(main())
