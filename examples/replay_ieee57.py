"""Recompute the seven paired losses at the shared setting in Fig. 4b."""
import argparse
import json
from pathlib import Path

import numpy as np


def islands(bus_count, edges):
    """Connected components, including single buses left after line trips."""
    neighbors = [[] for _ in range(bus_count)]
    for u, v in edges:
        neighbors[u].append(v)
        neighbors[v].append(u)
    seen = set()
    for root in range(bus_count):
        if root in seen:
            continue
        buses = [root]
        seen.add(root)
        for u in buses:
            for v in neighbors[u]:
                if v not in seen:
                    seen.add(v)
                    buses.append(v)
        yield sorted(buses)


def dispatch(case, active):
    """Balance each island proportionally and solve its lossless DC flow."""
    d, g = np.array(case["load_mw"]), np.array(case["generation_mw"])
    branches = np.asarray(case["branches"])[active]
    endpoints = branches[:, :2].astype(int) - 1
    incidence = np.zeros((len(branches), len(d)))
    rows = np.arange(len(branches))
    incidence[rows, endpoints[:, 0]] = 1.0
    incidence[rows, endpoints[:, 1]] = -1.0
    beta = branches[:, 2]
    laplacian = (incidence.T * beta) @ incidence
    angle = np.zeros_like(d)
    injection = np.zeros_like(d)
    served = 0.0
    for buses in islands(len(d), endpoints):
        demand, supply = d[buses].sum(), g[buses].sum()
        power = min(demand, supply)
        served += power
        if power == 0 or len(buses) == 1:
            continue
        injection[buses] = g[buses] * (power / supply) - d[buses] * (power / demand)
        free = buses[1:]  # One reference angle per island.
        angle[free] = np.linalg.solve(laplacian[np.ix_(free, free)], injection[free])
    flows = beta * (incidence @ angle)
    np.testing.assert_allclose(incidence.T @ flows, injection, atol=1e-7, rtol=0)
    # Further line losses can only split islands. The maximum loss occurs
    # in the relaxation that isolates every bus.
    loss_floor = max(0.0, d.sum() - served)
    loss_ceiling = d.sum() - np.minimum(g, d).sum()
    return flows, loss_floor, loss_ceiling


def cascade(case, outage, opening):
    """Yield the remaining branch mask, loss bounds in MW and new trips."""
    b = np.asarray(case["branches"])
    threshold = np.array(case["setting"])[b[:, 4].astype(int) - 1]
    active = np.ones(len(b), dtype=bool)
    for line in (case["observed_line"], outage, opening):
        if line:  # Zero denotes an empty outage or switching set.
            active[line - 1] = False
    while True:
        flows, lo, hi = dispatch(case, active)
        trips = np.flatnonzero(active)[np.abs(flows) / b[active, 3] > threshold[active]]
        if not len(trips):
            hi = lo
        yield active.copy(), lo, hi, (trips + 1).tolist()
        if not len(trips):
            return
        active[trips] = False


def compare(case, outage, trace):
    """Retain the terminal state of the first trajectory to finish."""
    keep = list(cascade(case, outage, 0))
    opened = list(cascade(case, outage, case["reference_opening"]))
    delta = keep[-1][1] - opened[-1][1]
    for k in range(max(len(keep), len(opened))):
        am, al, au, at = keep[min(k, len(keep) - 1)]
        hm, hl, hu, ht = opened[min(k, len(opened) - 1)]
        lo, hi = al - hu, au - hl
        if np.array_equal(am, hm):
            lo = hi = 0.0  # Same topology, injections, ratings and relay settings.
        if not lo - 1e-7 <= delta <= hi + 1e-7:
            raise AssertionError(f"Loss outside bounds for contingency {outage}, round {k}")
        if trace:
            print(f"  Round {k:2d}  interval [{lo:8.2f}, {hi:8.2f}] MW"
                  f"  trips with line retained {at}, with line open {ht}")
    return delta


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trace", action="store_true", help="Show trip sequences and bounds.")
    args = parser.parse_args()
    case = json.loads(Path(__file__).with_name("ieee57.json").read_text(encoding="utf-8"))
    results = []
    for outage in case["outages"]:
        delta = compare(case, outage, args.trace)
        results.append(delta)
        print(f"Subsequent outage {outage:2d}   additional unserved load {delta:9.4f} MW")
    np.testing.assert_allclose(results, case["expected_delta_mw"], atol=1e-6, rtol=0)
    np.testing.assert_allclose(np.mean(results), case["expected_mean_mw"], atol=1e-6, rtol=0)
    print(f"Mean at the supplied setting = {np.mean(results):.6f} MW")


if __name__ == "__main__":
    main()
