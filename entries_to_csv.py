"""Combine entries/*.json from the private data repo into one CSV.
Usage: python entries_to_csv.py path/to/data-repo [out.csv]
Rating columns hold the label she picked; *_value columns hold 0-4 (half steps = in between).
Journal prompt and text are the last two columns."""
import csv, glob, json, os, sys
folder = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else "checkins.csv"
rows = [json.load(open(p, encoding="utf-8")) for p in sorted(glob.glob(os.path.join(folder, "entries", "*.json")))]
keys = []
for r in rows:
    for k in r["entries"]:
        if k not in keys:
            keys.append(k)
with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["date"] + keys + [k + "_value" for k in keys] + ["journal_prompt", "journal_text"])
    for r in rows:
        e = r["entries"]; j = r.get("journal") or {}
        lab = [", ".join(e[k]) if isinstance(e.get(k), list) else (e[k]["label"] if k in e else "") for k in keys]
        val = ["" if (k not in e or isinstance(e[k], list)) else e[k]["value"] for k in keys]
        w.writerow([r["date"]] + lab + val + [j.get("prompt") or "", j.get("text") or ""])
print("wrote", out, len(rows), "days")
