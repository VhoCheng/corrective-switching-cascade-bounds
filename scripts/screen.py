"""Screen archived IEEE 57 alternatives at a user-specified allowance in MW."""
import argparse
import csv
from collections import Counter
from math import isfinite
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
EPS = 1e-6  # MW, the reporting margin used in the study
PROFILES = ("equal", "quiet", "front_loaded")
COLUMNS = ("shared", "two", "separate")


def rows(name):
    with (DATA / (name + ".csv")).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def classify(lower, upper, allowance):
    """Classify an interval for the worst weighted difference in MW."""
    if lower > upper or not all(map(isfinite, (lower, upper, allowance))):
        raise ValueError("Expected an ordered, finite interval and a finite allowance.")
    if lower > allowance + EPS:
        return "exclude"
    if upper < allowance - EPS:
        return "clear"
    return "pending"


def summary(records, allowance):
    """The shared column contains the full-domain reference for these cases."""
    status = Counter(classify(float(r["shared"]), float(r["shared"]), allowance)
                     for r in records)
    # The other two columns only provide upper bounds for the common setting.
    # An upper bound above the allowance cannot establish a violation.
    passes = [sum(float(r[k]) < allowance - EPS for r in records) for k in COLUMNS]
    return status, passes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", choices=PROFILES, default="equal")
    parser.add_argument("--allowance", type=float, default=50.0, help="MW, default 50")
    parser.add_argument("--state", help="Limit the output to one archived state, e.g. 8501")
    args = parser.parse_args()
    if not isfinite(args.allowance) or args.allowance < 0:
        parser.error("The allowance must be finite and nonnegative.")
    records = [r for r in rows("setting_bounds") if r["profile"] == args.profile
               and (args.state is None or args.state == r["seed"])]
    if not records:
        parser.error("No archived state matched. See data/action_map.csv.")
    status, passes = summary(records, args.allowance)
    print(f"{len(records)} alternatives | profile {args.profile} | allowance {args.allowance:g} MW")
    print("Shared-setting decisions    " + "   ".join(
        f"{key} {status[key]}" for key in ("clear", "exclude", "pending")))
    print("Clearances by upper bound   " + "   ".join(
        f"{key} {count}" for key, count in zip(COLUMNS, passes)))
    if args.state is not None:
        print("Alternative      Reference          Shared MW     Two MW    Separate MW    Decision")
        for row in records:
            shared, two, separate = (float(row[k]) for k in COLUMNS)
            print(f"{row['alternative']:<17}{row['proposal']:<17}{shared:>12.3f}"
                  f"{two:>11.3f}{separate:>15.3f}    {classify(shared, shared, args.allowance)}")


if __name__ == "__main__":
    main()
