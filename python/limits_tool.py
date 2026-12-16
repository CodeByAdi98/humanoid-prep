import csv
import math
import sys

from pathlib import Path
THRESHOLD = 130

HERE = Path(__file__).parent

try:
    open(HERE / "joint_limits.csv").close()
except FileNotFoundError:
    sys.exit("Error: joint_limits.csv not found next to limits_tool.py")

# --- Block 1: read and convert ---
results = []
with open(HERE / "joint_limits.csv", newline="") as f:
    for row in csv.DictReader(f):
        try:
            lo = float(row["min_deg"])
            hi = float(row["max_deg"])
        except ValueError:
            print(f"{row['joint']}: bad number, skipped")
            continue

        span = hi - lo
        results.append({
            "joint": row["joint"],
            "min_rad": round(math.radians(lo), 3),
            "max_rad": round(math.radians(hi), 3),
            "range_deg": round(span, 1),
            "narrow": "yes" if span < THRESHOLD else "",
        })

# --- Block 2: write ---
with open(HERE / "joint_limits_rad.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["joint", "min_rad", "max_rad", "range_deg", "narrow"])
    writer.writeheader()
    for r in results:
        writer.writerow(r)

print(f"Wrote {len(results)} joints to joint_limits_rad.csv")

narrow = {r["joint"] for r in results if r["narrow"] == "yes"}
print(f"Narrow joints (range < {THRESHOLD}°): {', '.join(sorted(narrow))}")

