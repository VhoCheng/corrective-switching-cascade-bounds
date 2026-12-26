# Bounding Cascading Failure Risk for Corrective Transmission Switching Under Uncertain Relay Settings

**Weihao Cheng · Haicheng Tu · Yongxiang Xia · Xuetao Yang**  
Hangzhou Dianzi University & China Electric Power Research Institute

[All 11 figures](docs/figures.md) · [Data guide](data/README.md) · [IEEE 57 replay](examples/README.md) · [Reproduction guide](docs/reproduce.md)

Two switching actions can both satisfy operating limits after a line outage and still leave different amounts of load unserved if the outage propagates. This study compares each alternative with a fixed reference action under the **same subsequent outages and relay settings**. The comparison can stop once the bounds on additional unserved load settle the decision.

![Three stages from post-outage feasibility to paired DC cascades and a bound-based screening decision](figures/switching_framework.png)

*Fig. 1. The AC check screens candidate topologies. Paired DC simulations bound the loss difference. A separate AC replay tests sensitivity to the model.*

## Run the line 32 example

On the IEEE 57-bus system, line 3 is out of service. In operating state `8501`, the alternative keeps line 32 in service and the reference opens it. Run these commands from the repository root with Python 3.9 or later. Both use only the standard library.

```bash
python3 review_example.py
python3 scripts/screen.py --state 8501 --allowance 50
```

The [seven contingency records](data/ieee57-line3.csv) give a mean difference of **48.57 MW** at a common maximizing setting. Taking each contingency's maximum separately gives **148.55 MW**. The latter combines different relay configurations and cannot establish a violation of the 50 MW allowance.

To recompute the seven pairs of cascades from the [network input](examples/ieee57.json), install NumPy and run the replay. The trace reports each round of line trips and the corresponding loss bounds.

```bash
python3 -m pip install numpy
python3 examples/replay_ieee57.py --trace
```

## Screening results

### Bounds from incomplete cascades

Once two islands separate, further overload trips cannot restore a transfer path between them. With a fixed budget of 1,024 expansions per comparison, island supply bounds identified 11 violations. Using only completed or equivalent trajectories identified none.

![Interval width versus simulation effort and the reduction in work when a decision is reached](figures/work_and_bounds.png)

*Fig. 3. Island supply constraints and stopping at classification.* [Fixed-effort results](data/factorial_summary.csv) · [Timing by state](data/timing_states.csv)

### A common protection configuration

An alternative clears the screen when its worst contingency-weighted increase in unserved load stays within the allowance. For the 104 IEEE 57 comparisons with equal weights, the number of clearances depended on which contingencies shared a setting.

| Protection settings across contingencies | Clearances at 50 MW |
|---|---:|
| One configuration for all contingencies | 36 |
| One configuration for each of two groups | 7 |
| A separate configuration for each contingency | 0 |

![Clearances under three choices of shared settings and the seven contributions to the line 32 example](figures/shared_settings.png)

*Fig. 4. The highlighted comparison is the line 32 example above.* [Results for all three weighting schemes](data/setting_bounds.csv)

### When early stopping helps

All 31 violations in the confirmation cohort were identified before the corresponding paired calculation finished. The median lead was **1.77 s** relative to completion of that same pair. All 17 clearances required completion.

The fastest method depended on the objective. In the first trial, adaptive sampling found 23 violations in the first second and the paired method found 11. By three seconds, the paired method had identified 30 violations and 12 clearances. In the repeat trial, reusing the full reference response classified all 48 alternatives within three seconds.

![Exclusions and clearances by elapsed time, with paired and full-domain exclusion times for individual alternatives](figures/matched_review_times.png)

*Fig. 9. Decisions under equal computing budgets.* [Deadline counts](data/alternative_summary.csv) · [Confirmation times](data/confirmation_times.csv)

### Sensitivity to AC power flow and island controls

The screening bounds apply to the stated DC overload model. In a separate AC replay with redispatch, the 25 sampled configurations established 12 violations and left 36 comparisons unresolved. Among the 17 DC clearances, 4 exceeded the allowance and 13 remained unresolved. Both the power flow equations and the island controls changed in this check.

![Unresolved supply by outage and AC intervals for all 48 confirmation comparisons](figures/ac_response.png)

*Fig. 11. Sensitivity to island redispatch.* [Comparison records](data/action_crosscheck.csv) · [All 1,200 paired settings](data/paired_settings.csv)

## Reproduce the comparisons

```bash
python3 scripts/check_results.py
python3 -m pip install -r requirements.txt
python3 scripts/plot_results.py
```

The checks read the archived records. The plotting script writes Figs. 3, 4 and 9 as PDF and PNG files under `generated/`. See the [reproduction guide](docs/reproduce.md) for expected results and the [figure gallery](docs/figures.md) for the remaining panels.

This release includes selected benchmark inputs, simulation records, a single-setting cascade replay and analysis scripts. The full relay-domain solver, AC optimization code and complete trajectory archives are outside this release. The test cases use synthetic operating conditions. The 50 MW allowance and relay ranges are study parameters.
