"""Rebuild the offline plot from the two checked tables. No packages or network."""
from pathlib import Path
import csv
import json
import math

ROOT = Path(__file__).resolve().parents[1]
CHECKS = ROOT / "project" / "checks" / "R13"
TRACKS = [("pivot_step", "pivot_x", "pivot_y"), ("field_step", "field_x", "field_y"),
          ("label_dx", "label_x", None)]
WINDOWS = [(1055, 1062), (1057, 1066), (1056, 1065)]


def load(name):
    with (CHECKS / name).open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    result = {}
    for i, row in enumerate(rows):
        f = int(row["F"])
        if f != i + 1047 or int(row["P"]) != f - 9 or int(row["pts"]) != (f - 9) * 2000:
            raise ValueError(f"Clock mismatch in {name} at {f}")
        values = []
        for key, x, y in TRACKS:
            speed = abs(float(row[key]))
            if i:
                dx = float(row[x]) - float(rows[i - 1][x])
                dy = float(row[y]) - float(rows[i - 1][y]) if y else 0
                if abs(math.hypot(dx, dy) - speed) > .000003:
                    raise ValueError(f"Check {name} at {f}, {key}")
            values.append(round(speed, 5))
        result[f] = values + [int(row["crimson_count"]), float(row["ink_x"]) if row["ink_x"] else None]
    if sorted(result) != list(range(1047, 1101)):
        raise ValueError("Expected 54 rows.")
    return result


def build():
    final = load("hinge.csv")
    trial = load("fast-entry.csv")
    peaks = []
    for idx, (lo, hi) in enumerate(WINDOWS):
        a, b = (max(data[f][idx] for f in range(lo, hi + 1)) for data in (trial, final))
        peaks.append([lo, hi, a, b, round((b / a - 1) * 100, 2)])
    output = {"final": final, "trial": trial, "peaks": peaks}
    text = "window.IRIS=" + json.dumps(output, allow_nan=False, separators=(",", ":")) + ";\n"
    (ROOT / "docs" / "entry-data.js").write_text(text, encoding="utf-8", newline="\n")
    print("54 frames × 2 tables · 3 trajectories · 3 windows")


if __name__ == "__main__":
    build()
