# Reproducing the screening comparisons

[Study overview](../README.md) · [Figure gallery](figures.md) · [Data guide](../data/README.md)

Start in the repository root. The first three commands use Python 3.9+ and the standard library. The replay and plotting examples were tested with Python 3.12.

## 1. Check the archived results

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

The [check script](../scripts/check_results.py) checks action identifiers, benchmark counts, bounds and timing summaries against the records. It also reconstructs the AC grid maxima from 25 points for each of 48 comparisons. Run without Python's `-O` flag so assertions stay active.

## 2. Change a decision threshold

```bash
python3 scripts/screen.py --state 8501 --allowance 50
python3 scripts/screen.py --profile quiet --allowance 50
python3 scripts/screen.py --profile front_loaded --allowance 75
```

The [screening script](../scripts/screen.py) reclassifies the archived maxima for a new allowance in MW. The common-setting column is the full-domain reference for the stored case. The other columns are upper bounds. They can establish compliance, but exceeding the allowance in those columns alone leaves the decision open.

For any interval, exclusion requires its lower endpoint to exceed the allowance by more than 0.000001 MW. Clearance requires the upper endpoint to fall below it by more than the same margin. Other comparisons stay pending.

## 3. Replay a paired cascade

```bash
python3 -m pip install -r requirements.txt
python3 examples/replay_ieee57.py --trace
```

The [example](../examples/README.md) solves DC flows using a frozen network input. It follows both actions to termination for each contingency and checks the intermediate bounds against the final loss difference. The mean should be **48.568907 MW**. The trace is optional.

This replay checks one common setting. The full-domain conclusion comes from the archived maximum in [setting_bounds.csv](../data/setting_bounds.csv). The example does not search for that maximum.

## 4. Redraw three figures

```bash
python3 scripts/plot_results.py
```

The [plotting script](../scripts/plot_results.py) uses seven public CSV files. It writes PDF and PNG versions of `work_and_bounds`, `shared_settings` and `matched_review_times` in `generated/`. Use `--output my_plots` to select another folder. The script checks legend placement before saving. Font metrics and file encodings can vary across Matplotlib versions.

The plots use archived timings. The time to run these scripts has no bearing on the original comparison of simulation methods.
