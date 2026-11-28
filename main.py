import json, os, pathlib

LIMIT = 24

def load(src):
    return src.read_bytes().decode("utf-8").strip()

def ship(text, outdir):
    outdir.mkdir(parents=True, exist_ok=True)
    target = outdir / "entry.txt"
    target.write_bytes(text.encode("utf-8"))
    return target

def audit(text):
    checks = {"nonempty": bool(text), "within": len(text) <= LIMIT, "plain": text.isprintable()}
    return all(checks.values()), checks

if __name__ == "__main__":
    line = load(pathlib.Path(__file__).resolve().parent / "entry.txt")
    ok, detail = audit(line)
    if ok:
        ship(line, pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"))
    print(json.dumps({"word": line, "audit": detail, "ok": ok}))
