"""Check archived results against the paper using the Python standard library."""
from collections import Counter, defaultdict
from itertools import product
import json
from math import isclose
from statistics import median

from screen import DATA, EPS, COLUMNS, classify, rows, summary


def close(a, b):
    return isclose(float(a), float(b), rel_tol=0, abs_tol=EPS)


def key(r):
    return r["state"], r["alternative"]


def check_mapping():
    mapping = {(r["state"], r["index"]): r for r in rows("action_map")}
    assert len(mapping) == len(rows("action_map")) == 150
    states = rows("scenario_overlap")
    assert len(states) == 46 and all(int(s["overlap_count"]) == 0 for s in states)
    counts = rows("candidate_limits")
    for cohort in ("original", "confirmation", "all"):
        records = [r for r in counts if r["seed"] != "pooled"
                   and (cohort == "all" or r["cohort"] == cohort)]
        total, = [r for r in counts if r["seed"] == "pooled" and r["cohort"] == cohort]
        for k in ("tested", "admitted", "voltage_or_Q_only", "active_pickup_only", "both"):
            assert sum(int(r[k]) for r in records) == int(total[k])
    assert (int(total["tested"]), int(total["admitted"])) == (375, 104)
    for r in rows("setting_bounds"):
        a = mapping[r["seed"], r["a"]]
        assert a["action"] == r["alternative"] and a["observed_branch"] == r["observed"]
        assert mapping[r["seed"], a["reference_index"]]["action"] == r["proposal"]
    print("IEEE 57   46 states, 104 comparisons, 150 state-action records")
    return mapping


def check_bounds():
    matches = rows("matched-states")
    assert len(matches) == 100 and len({r["state"] for r in matches}) == 4
    assert max(float(r["max_error_MW"]) for r in matches) < EPS
    assert sum(int(r["later"]) for r in matches) > sum(int(r["stops"]) for r in matches) / 2
    effort = {r["physical"]: int(r["decisions"]) for r in rows("factorial_summary")
              if r["setting"] == "joint" and r["cap"] == "1024"}
    assert effort == {"True": 11, "False": 0}
    print("Figs. 2–3   100 IEEE 118 settings checked | 11 vs 0 decisions at 1,024 expansions")
    assert len(rows("setting_bounds")) == 312
    expected = {"equal": [36, 7, 0], "quiet": [91, 63, 3], "front_loaded": [57, 11, 0]}
    for profile, counts in expected.items():
        records = [r for r in rows("setting_bounds") if r["profile"] == profile]
        assert len(records) == len({(r["seed"], r["a"]) for r in records}) == 104
        for r in records:
            shared, grouped, separate = (float(r[k]) for k in COLUMNS)
            assert shared <= grouped + EPS and grouped <= separate + EPS
        _, actual = summary(records, 50)
        assert actual == counts
        print(f"Table 3   {profile:<13} shared, two groups, separate   {actual}")


def check_injections(mapping):
    perturbations = rows("perturbation_pairs")
    assert len(perturbations) == 224
    for r in perturbations:
        assert (r["retained"] == "True") == (r["pass_DC"] == r["pass_AC"] == "True")
        assert r["h"] == mapping[r["state"], r["a"]]["reference_index"]
    one = [r for r in perturbations if float(r["percent_change"]) == 1]
    assert [sum(r[k] == "True" for r in one) for k in ("pass_DC", "pass_AC", "retained")] == [48, 10, 6]
    changes = rows("initial_changes")
    assert len(changes) == 56 and sum(r["old_within"] != r["new_within"] for r in changes) == 4
    replay = json.loads((DATA / "injection_example.json").read_text(encoding="utf-8"))
    diffs = [float(r["diff"]) for r in replay["records"][1]["scenarios"]]
    assert len(diffs) == 7 and close(sum(diffs) / 7, replay["H"])
    print("Fig. 6   four changes of classification after a 2% reduction in injections")


def check_times(mapping):
    groups = defaultdict(list)
    high = set()
    for r in rows("confirmation_times"):
        if r["method"] != "partial" or float(r["eta"]) != 50:
            continue
        k = r["seed"], r["a"]
        assert r["h"] == mapping[k]["reference_index"] and r["a"] != r["h"]
        assert close(float(r["end"]) - float(r["time"]), r["lead"])
        assert (float(r["H"]) > 50 + EPS) == bool(int(r["above"]))
        groups[k].append(float(r["lead"]))
        if int(r["above"]):
            high.add(k)
    assert len(groups) == 48 and all(len(v) == 3 for v in groups.values())
    leads = {k: median(times) for k, times in groups.items()}
    assert len(high) == 31 and high == {k for k, v in leads.items() if v > 1e-8}
    lead = median(leads[k] for k in high)
    assert round(lead, 2) == 1.77
    assert [int(r["sampled_above"]) for r in rows("confirmation_sampling")
            if r["eta"] == "50"] == [0, 4, 14]
    print(f"Fig. 7   31 early exclusions | median lead over pair completion {lead:.2f} s")
    return high


def check_deadlines(high):
    orig, repeat = rows("receipt_times"), rows("arrival_medians")
    assert all((r["reference"] == "exclude") == (key(r) in high) for r in orig)
    for batch, limit in product(("original", "replication"), (1, 3)):
        exclusions = {}
        for method in ("paired", "local"):
            if batch == "original":
                found = {key(r) for r in orig if r["method"] == method and
                         r["reference"] == "exclude" and float(r["median_seconds"] or "inf") <= limit}
            else:
                found = {(r["state"], r["action"]) for r in repeat
                         if float(r["reference_MW"]) > 50 + EPS and float(r[method + "_s"]) <= limit}
            assert found <= high
            expected, = [int(r["excluded"]) for r in rows("alternative_summary")
                         if r["batch"] == batch and int(r["deadline"]) == limit and r["rule"] == method]
            assert expected == len(found)
            exclusions[method] = found
        extra = exclusions["paired"] - exclusions["local"]
        assert extra == (set() if limit == 1 else {("91013", "1"), ("91020", "0"), ("91020", "1")})
        print(f"Table 6   {batch:<12} {limit} s   paired {len(exclusions['paired'])}"
              f"   adaptive {len(exclusions['local'])}")


def check_ac(mapping):
    pairs = {key(r): r for r in rows("action_crosscheck")}
    assert len(pairs) == len(rows("action_crosscheck")) == 48
    for r in rows("arrival_medians"):
        a = mapping[r["state"], r["action"]]
        pair = pairs[r["state"], a["action"]]
        assert pair["reference"] == mapping[r["state"], a["reference_index"]]["action"]
        assert close(pair["DC_full_MW"], r["reference_MW"])
    records = defaultdict(dict)
    for r in rows("paired_settings"):
        point = float(r["theta_odd"]), float(r["theta_even"])
        group = records[key(r)]
        assert point not in group and float(r["AC_lower_MW"]) <= float(r["AC_upper_MW"]) + EPS
        group[point] = r
    assert records.keys() == pairs.keys()
    grid = set(product((0.84, 1.0, 1.07, 1.185, 1.30), repeat=2))
    cross = Counter()
    for k, r in pairs.items():
        assert set(records[k]) == grid
        for point_col, max_col in [("DC_point_MW", "DC_grid_MW"),
                                   ("AC_lower_MW", "AC_max_lower_MW"),
                                   ("AC_upper_MW", "AC_max_upper_MW")]:
            assert close(max(float(x[point_col]) for x in records[k].values()), r[max_col])
        assert float(r["DC_grid_MW"]) <= float(r["DC_full_MW"]) + EPS
        dc = ("on_grid" if float(r["DC_grid_MW"]) > 50 + EPS else
              "off_grid" if float(r["DC_full_MW"]) > 50 + EPS else "within")
        ac = classify(float(r["AC_max_lower_MW"]), float(r["AC_max_upper_MW"]), 50)
        cross[dc, ac] += 1
    result = [[cross[d, a] for a in ("exclude", "pending")] for d in ("on_grid", "off_grid", "within")]
    assert result == [[4, 5], [4, 18], [4, 13]]
    print(f"Table 8   AC violations and unresolved cases by DC group   {result}")


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so that the checks are enabled.")
    mapping = check_mapping()
    check_bounds()
    check_injections(mapping)
    check_deadlines(check_times(mapping))
    check_ac(mapping)
    print("All listed checks passed.")


if __name__ == "__main__":
    main()
