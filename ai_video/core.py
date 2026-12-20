"""Core helpers for ai-video."""
import csv, pathlib
DATA = pathlib.Path(__file__).resolve().parent.parent / "data" / "ai-video.csv"
def load(path=None):
    p = pathlib.Path(path) if path else DATA
    with open(p, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))
def scan(rows=None):
    rows = rows if rows is not None else load()
    return sorted(({"name": r["name"], "stars": int(r["stars"]), "tag": r.get("tag", "")} for r in rows), key=lambda x: -x["stars"])
