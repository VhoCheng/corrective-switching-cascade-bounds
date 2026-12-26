<h1 align="center">Bounding Cascading Failure Risk for Corrective Transmission Switching Under Uncertain Relay Settings</h1>

<p align="center">
  <strong>Weihao Cheng · Haicheng Tu · Yongxiang Xia · Xuetao Yang</strong><br>
  Hangzhou Dianzi University &amp; China Electric Power Research Institute
</p>

<p align="center">
  <a href="docs/figures.md"><strong>📊&nbsp;11&nbsp;figures</strong></a> &emsp;
  <a href="data/README.md"><strong>🗂️&nbsp;Data&nbsp;guide</strong></a> &emsp;
  <a href="examples/README.md"><strong>⚡&nbsp;IEEE&nbsp;57&nbsp;replay</strong></a> &emsp;
  <a href="docs/reproduce.md"><strong>🔬&nbsp;Reproduce</strong></a>
</p>

Two switching actions can satisfy the same operating limits after a line outage yet leave different amounts of load unserved as a cascade develops. We compare each alternative with a reference action under the **same contingencies and relay settings**. Bounds on additional unserved load can determine whether the alternative meets the risk allowance before all simulated cascades finish.

![A loading and feasibility check admits switching actions. Paired cascades bound additional unserved load and classify each alternative as excluded, cleared or pending.](figures/switching_framework.png)

*Fig. 1. Screening workflow.* A DC loading check and an AC power flow check determine eligibility. The DC overload model supplies the screening bounds. A separate AC replay tests model sensitivity.

## Quick start

Run these commands from the repository root with Python 3.9 or later. Both use only the standard library.

```bash
python3 review_example.py
python3 scripts/check_results.py
```

The [first script](review_example.py) averages the seven contingency values in [Fig. 4b](docs/figures.md#fig-4-shared-protection-settings). It returns **48.57 MW** at the shared setting and **148.55 MW** for the mean of the separate maxima. The [second](scripts/check_results.py) checks the archived bounds, timings and AC grid summaries. Its last line should read `All listed checks passed.`

| To explore | Start here |
|---|---|
| Change the 50 MW allowance | [Screen archived alternatives](docs/reproduce.md#change-the-allowance) |
| Follow line trips and bounds round by round | [Replay seven pairs of IEEE 57 cascades](examples/README.md) |
| Generate Figs. 3, 4 and 9 from CSV files | [Redraw the figures](docs/reproduce.md#redraw-the-figures) |

## Screening results

### Island supply bounds

Further line trips cannot reconnect separated islands. The generation and demand remaining in each island therefore constrain the final loss even while the cascade is incomplete. At 1,024 expansions per comparison, these constraints identified **11 violations among 104 alternatives**. Using only resolved regions identified none.

![Interval widths at different simulation budgets and reductions in time and expansions when stopping at classification](figures/work_and_bounds.png)

*Fig. 3. Bounds and stopping effort.* [Fixed budgets](data/factorial_summary.csv) · [Timing by state](data/timing_states.csv)

### Shared relay settings

For the IEEE 57-bus example in Fig. 4b, line 3 is out of service. The alternative retains line 32 and the reference opens it. A positive difference means that retaining the line leaves more load unserved.

The [seven contingency records](data/ieee57-line3.csv) show why the order of calculation matters. For the outage of line 17, the difference is **0 MW** at the setting that maximizes the weighted mean, but it reaches **311.37 MW** when that outage is considered alone. Separate maxima can combine incompatible settings.

| Relay settings across contingencies | Upper bound for line 32 | Alternatives cleared at 50 MW |
|---|---:|---:|
| One shared configuration | 48.57 MW | 36 of 104 |
| Two groups, one setting per group | 72.11 MW | 7 of 104 |
| One configuration per contingency | 148.55 MW | 0 of 104 |

All contingencies have equal weight here. Only the shared calculation establishes that retaining line 32 meets the allowance. The two larger upper bounds leave that comparison unresolved.

![Clearances for three ways of sharing relay settings and the seven contingency differences for line 32](figures/shared_settings.png)

*Fig. 4. Common and separate relay settings.* [All weighting profiles](data/setting_bounds.csv) · [Replay Fig. 4b](examples/README.md)

### Early exclusion and elapsed time

In the [48 confirmation comparisons](data/confirmation_times.csv), the bounds identified all 31 violations before the corresponding paired simulation finished. The median lead of **1.77 s** measures time relative to completion of that same pair. All 17 clearances required completion.

Adaptive sampling found more violations in the first second of both trials. At three seconds the counts favored paired simulation in both trials, with 30 violations detected by pairing and 27 by adaptive sampling. In the repeat trial, computing the full response once for each reference and reusing it across alternatives classified all 48 within three seconds.

![Cumulative exclusions and clearances in the first trial and exclusion times for individual alternatives in the repeat trial](figures/matched_review_times.png)

*Fig. 9. Screening under equal time budgets.* [Deadline counts](data/alternative_summary.csv) · [Repeat trial](data/arrival_medians.csv)

### Sensitivity to the cascade model

The AC replay with redispatch changed both the power flow equations and the controls within each island. Across 25 sampled relay configurations, it established 12 violations and left 36 comparisons unresolved. Of the 17 alternatives cleared under the DC model, four exceeded the allowance in the AC replay and 13 remained unresolved.

![Unresolved island supply by initiating outage and AC bounds for the 48 confirmation comparisons](figures/ac_response.png)

*Fig. 11. AC replay with redispatch.* [48 comparisons](data/action_crosscheck.csv) · [48 comparisons × 25 settings](data/paired_settings.csv)

## Scope of the release

This repository provides selected benchmark inputs, archived simulation results, a single-setting cascade replay and analysis scripts. The full relay-domain solver, AC optimization code and complete trajectory archives are outside this release. The operating states are synthetic. The 50 MW allowance and relay ranges are study parameters.

[Browse all 11 figures and their source records](docs/figures.md) · [Check the results locally](docs/reproduce.md)
