"""Run the three validation cases and fill output/validation-results.csv."""
import csv, subprocess, sys
base = open("input/practice-data.csv", encoding="utf-8").read().rstrip("\n")
extra = {"T03": "EVENT-9003,LAB-01,Repair,critical,login,allow"}
open("tests/T02_synthetic_missing_asset.csv", "w").write(base + "\nEVENT-9002,,Repair,low,login,allow\n")
open("tests/T03_synthetic_bad_severity.csv", "w").write(base + "\n" + extra["T03"] + "\n")
cases = [
 ("T01", "Normal input", "input/practice-data.csv", "24 accepted, 0 rejected, 3 assets", ["accepted=24 rejected=0 assets=3"]),
 ("T02", "Missing or empty input", "tests/T02_synthetic_missing_asset.csv", "Synthetic row with blank asset is rejected and not filled in", ["rejected=1", "missing asset"]),
 ("T03", "Constraint violation", "tests/T03_synthetic_bad_severity.csv", "Synthetic row with severity 'critical' is rejected", ["rejected=1", "invalid severity 'critical'"])]
results = []
for tid, name, src, expected, must in cases:
    out = "output/asset_register.csv" if tid == "T01" else f"tests/{tid}_register.csv"
    p = subprocess.run([sys.executable, "build_register.py", src, out], capture_output=True, text=True)
    log = p.stdout + p.stderr
    open(f"evidence/{tid}.log", "w").write(log)
    observed = " | ".join(log.strip().splitlines()[1:])
    ok = p.returncode == 0 and all(m in log for m in must)
    results.append([tid, name, expected, observed, "PASS" if ok else "FAIL", f"evidence/{tid}.log"])
with open("output/validation-results.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["test_id","test_case","expected","observed","pass_fail","evidence"]); w.writerows(results)
for r in results: print(r[0], r[4], r[3])
