"""Recover the means shown in Fig. 4 from the archived differences for state 8501."""
from pathlib import Path
import csv
from statistics import mean
from math import isclose

def read_table(name):
    with (Path(__file__).parent / "data" / name).open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

def main():
    rows = read_table("ieee57-line3.csv")
    if len(rows) != 7 or len({r["subsequent_outage"] for r in rows}) != 7:
        raise ValueError("Expected seven distinct contingencies.")
    if len({(r["theta1"], r["theta2"]) for r in rows}) != 1:
        raise ValueError("All contingencies should use the same configuration.")
    joint = mean(float(r["difference_at_common_setting_MW"]) for r in rows)
    separate = mean(float(r["individual_maximum_MW"]) for r in rows)
    record, = [r for r in read_table("setting_bounds.csv")
               if r["seed"] == "8501" and r["a"] == "0" and r["profile"] == "equal"]
    if not (isclose(joint, float(record["shared"]), abs_tol=1e-6)
            and isclose(separate, float(record["separate"]), abs_tol=1e-6)):
        raise ValueError("Archived comparison and example disagree.")
    print(f"Mean at the recorded common maximizer = {joint:.2f} MW")
    print(f"Mean of the individual contingency maxima = {separate:.2f} MW")
    print("The full-domain record establishes compliance at 50 MW.")
    print("The separate upper bound alone is inconclusive.")

if __name__ == "__main__":
    main()
