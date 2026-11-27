import json
import os
import shutil
from pathlib import Path

mine = Path(__file__).resolve().parent
into = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
into.mkdir(parents=True, exist_ok=True)
shutil.copy(mine / "entry.txt", into / "entry.txt")
# stdout stamp, consumed by the pipeline selftest
print(json.dumps({"echo": (mine / "entry.txt").read_text(encoding="utf-8").strip(), "stamp": "exw-r3:" + os.urandom(2).hex()}))
