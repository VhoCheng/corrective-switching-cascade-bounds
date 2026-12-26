<h1 align="center">Reproduction guide</h1>

<p align="center">
  <a href="../README.md"><strong>🏠&nbsp;Overview</strong></a> &emsp;
  <a href="figures.md"><strong>📊&nbsp;11&nbsp;figures</strong></a> &emsp;
  <a href="../data/README.md"><strong>🗂️&nbsp;Data</strong></a> &emsp;
  <a href="../examples/README.md"><strong>⚡&nbsp;IEEE&nbsp;57&nbsp;replay</strong></a>
</p>

Run the commands from the repository root. The archive checks and threshold changes use only the Python 3.9+ standard library. The simulation and plotting examples were tested with Python 3.12.

| Task | Computation | Resources |
|---|---|---|
| [Check results](#check-the-archived-results) | Recalculate summaries from archived records | [Data tables](../data/README.md) |
| [Change the allowance](#change-the-allowance) | Apply another threshold to stored bounds | [Setting bounds](../data/setting_bounds.csv) |
| [Replay cascades](#replay-a-paired-cascade) | Solve seven pairs at one common setting | [IEEE 57 network](../examples/ieee57.json) |
| [Redraw figures](#redraw-the-figures) | Recreate Figs. 3, 4 and 9 | [Plotting script](../scripts/plot_results.py) |

The public scripts do not rerun the full relay-domain search or the AC optimization.

## Check the archived results

```bash
python3 review_example.py
python3 scripts/screen.py --profile equal --allowance 50
python3 scripts/check_results.py
```

| Check | Expected result |
|---|---|
| Fig. 4b, seven archived contingency values | 48.57 MW with a common configuration and 148.55 MW for the mean of separate maxima |
| Table 3, equal weights | 36, 7 and 0 clearances with shared, grouped and separate settings |
| Table 3, half the weight on continued operation | 91, 63 and 3 clearances |
| Table 3, three highest-ranked outages upweighted | 57, 11 and 0 clearances |
| Fig. 7, 48 confirmation comparisons | 31 early exclusions, median lead 1.77 s |
| Table 6, first trial at 1 s and 3 s | 11 and 30 exclusions for pairing, 23 and 27 for adaptive sampling |
| Table 8, AC grid with redispatch | 12 violations and 36 unresolved comparisons |

The [check script](../scripts/check_results.py) checks action identifiers, benchmark counts, bounds and timing summaries against the records. It also reconstructs the lower and upper bounds on the AC grid maximum for each of the 48 comparisons using 25 sampled settings. Run without Python's `-O` flag so assertions stay active.

## Change the allowance

```bash
python3 scripts/screen.py --state 8501 --allowance 50
python3 scripts/screen.py --profile quiet --allowance 50
python3 scripts/screen.py --profile front_loaded --allowance 75
```

The first command prints two alternatives. For Fig. 4b, read the `no_switch` row against `open_32`. The shared, grouped and separate columns should read 48.569, 72.113 and 148.547 MW. The other row tests opening line 31.

The [screening script](../scripts/screen.py) reclassifies the archived maxima for a new allowance in MW. The common-setting column is the full-domain reference for the stored case. The other columns are upper bounds. They can establish compliance, but exceeding the allowance in those columns alone leaves the decision open.

For any interval, exclusion requires its lower endpoint to exceed the allowance by more than 0.000001 MW. Clearance requires the upper endpoint to fall below it by more than the same margin. Other comparisons stay pending.

## Replay a paired cascade

```bash
python3 -m pip install numpy
python3 examples/replay_ieee57.py --trace
```

The [example](../examples/README.md) solves DC flows using a frozen network input. It follows both actions to termination for each contingency and checks the intermediate bounds against the final loss difference. The mean should be **48.568907 MW**. The trace is optional.

This replay checks one common setting. The full-domain conclusion comes from the archived maximum in [setting_bounds.csv](../data/setting_bounds.csv). The example does not search for that maximum.

## Redraw the figures

Install the [plotting dependencies](../requirements.txt) and run the script from the repository root.

```bash
python3 -m pip install -r requirements.txt
python3 scripts/plot_results.py
```

The [plotting script](../scripts/plot_results.py) reads seven CSV files and writes PDF and PNG versions of `work_and_bounds`, `shared_settings` and `matched_review_times` in `generated/`. Use `--output my_plots` to select another folder. The script checks legend placement before saving. Font metrics and file encodings can vary across Matplotlib versions.

The plots use archived timings. The time to run these scripts has no bearing on the original comparison of simulation methods.

<p align="center"><img src="../assets/switch.svg" width="100%" alt=""></p>

<p align="center">
  <a href="../README.md">Study overview</a> &emsp;
  <a href="../README.md#quick-start">Quick start</a> &emsp;
  <a href="../README.md#contact">✉️&nbsp;Contact</a>
</p>
