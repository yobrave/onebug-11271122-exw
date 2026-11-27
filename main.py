# exw r2 — one-word-from-ex gate, namedtuple style
import collections
import json
import os

WORD_ROOM = 24

Verdict = collections.namedtuple("Verdict", "word units ok room")


def fetch_word():
    root = os.path.dirname(os.path.realpath(__file__))
    stream = open(os.path.join(root, "entry.txt"), encoding="utf-8")
    content = stream.read().strip()
    stream.close()
    return content


def judge(content):
    pieces = content.split()
    v = Verdict(content, len(content), len(pieces) == 1 and 0 < len(content) <= WORD_ROOM, WORD_ROOM)
    return v


def offload(word):
    bay = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(bay, exist_ok=True)
    target = open(os.path.join(bay, "entry.txt"), "w", encoding="utf-8")
    target.write(word)
    target.close()


def main():
    w = fetch_word()
    offload(w)
    print(json.dumps(judge(w)._asdict()))


if __name__ == "__main__":
    main()
