# exw one-word pipeline r45 — annotated transfer style
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path


def transfer(src: Path, dst: Path) -> dict[str, str]:
    dst.mkdir(parents=True, exist_ok=True)
    raw = src.read_text(encoding="utf-8")
    (dst / "entry.txt").write_text(raw, encoding="utf-8")
    return {"stamp": "exw-r2:" + hashlib.sha1(raw.encode("utf-8")).hexdigest()[:8], "echo": raw.strip()}


if __name__ == "__main__":
    home = Path(__file__).resolve().parent
    print(json.dumps(transfer(home / "entry.txt", Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"))))
