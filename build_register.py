"""Build an asset register from the event file. Usage: python build_register.py [input.csv] [output.csv]"""
import csv, re, sys

FIELDS = ["event_id", "asset", "service", "severity", "event_type", "decision"]
SEVERITY = ["low", "medium", "high"]
DECISION = {"allow", "deny", "review"}

def build(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != FIELDS:
            raise SystemExit(f"Bad header: {reader.fieldnames}")
        rows = list(reader)
    assets, errors, seen = {}, [], set()
    for line, r in enumerate(rows, start=2):
        problems = [f"missing {k}" for k in FIELDS if not (r[k] or "").strip()]
        if r["event_id"] and not re.fullmatch(r"EVENT-\d{4}", r["event_id"]):
            problems.append("bad event_id format")
        if r["event_id"] in seen:
            problems.append("duplicate event_id")
        seen.add(r["event_id"])
        if r["severity"] and r["severity"] not in SEVERITY:
            problems.append(f"invalid severity '{r['severity']}'")
        if r["decision"] and r["decision"] not in DECISION:
            problems.append(f"invalid decision '{r['decision']}'")
        if problems:
            errors.append(f"line {line} ({r['event_id']}): " + "; ".join(problems))
        else:
            assets.setdefault(r["asset"], []).append(r)
    register = []
    for name in sorted(assets):
        ev = assets[name]
        row = {"asset": name, "owner": "Not supplied",
               "services": "; ".join(sorted({e["service"] for e in ev})),
               "event_count": len(ev),
               "highest_severity": max((e["severity"] for e in ev), key=SEVERITY.index)}
        for s in reversed(SEVERITY):
            row[f"{s}_events"] = sum(e["severity"] == s for e in ev)
        row["source_event_ids"] = "; ".join(e["event_id"] for e in ev)
        register.append(row)
    return len(rows), register, errors

if __name__ == "__main__":
    src = sys.argv[1] if len(sys.argv) > 1 else "input/practice-data.csv"
    out = sys.argv[2] if len(sys.argv) > 2 else "output/asset_register.csv"
    total, register, errors = build(src)
    if register:
        with open(out, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=register[0].keys())
            w.writeheader(); w.writerows(register)
    print(f"input={src}\nrecords_read={total} accepted={sum(r['event_count'] for r in register)} rejected={len(errors)} assets={len(register)}")
    for e in errors: print("REJECTED", e)
