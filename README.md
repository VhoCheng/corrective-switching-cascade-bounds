# Bounding Cascading Failure Risk for Corrective Transmission Switching Under Uncertain Relay Settings

Weihao Cheng, Haicheng Tu (corresponding author), Yongxiang Xia and Xuetao Yang

Hangzhou Dianzi University · China Electric Power Research Institute

This repository contains selected figures, benchmark results and a small calculation from the manuscript. The files support inspection of the reported contrasts. Full simulation code and trajectory records are outside this collection.

## What can be decided during a cascade?

An island that has lost a transfer path cannot regain it through further line trips. In the DC model, island demand and generation bound the loss under each action. The bounds can establish a violation before the worst-case loss is known. Compliance requires coverage of the full range of relay settings.

![Island bounds and stopping at classification](figures/work_and_bounds.png)

## One protection configuration across contingencies

The comparison uses alternative minus reference in MW. At each setting, average the differences across contingencies, then maximize over admissible settings. Averaging the separate maxima gives an upper bound that can withhold clearance. On the IEEE 57-bus benchmark, 36 of 104 alternatives met the 50 MW limit under equal weights and common settings.

![Effect of common settings](figures/shared_settings.png)

Run **python3 review_example.py** from the repository root to recover the two means in Fig. 4 for operating state 8501. The reference opens line 32 after the observed outage of line 3. The candidate retains the post-outage topology. The recorded common maximizer gives 48.57 MW, while the separate upper bound is 148.55 MW. The script checks the averages against the full-domain records. The script uses the Python standard library. A single setting cannot establish compliance across the entire range.

## Timing and scope

Adaptive sampling detected more violations during the first second. Reusing the reference response was effective for classifying the entire set. The paired bounds identify when an individual comparison can stop.

![Timing of screening decisions](figures/matched_review_times.png)

The DC conclusions depend on proportional balancing and simultaneous overload trips. On a finite grid, independent AC simulations with corrective redispatch found violations for four of the 17 DC clearances. Thirteen remained unresolved.

## Files

- [Island bounds](data/factorial_summary.csv) gives the fixed-effort comparison for Fig. 3a.
- [Relay settings](data/setting_bounds.csv) contains results under three weighting schemes for Fig. 4 and Table 3. Columns shared, two and separate give MW.
- [Recorded example](data/ieee57-line3.csv) gives each contingency’s difference at a common maximizer alongside its own maximum. Zero in the outage column means no further outage.
- [Timing](data/alternative_summary.csv) contains counts for Table 6. The original and replication batches both use the 48 confirmation comparisons. The rule local denotes adaptive search. The rule separate reuses full-domain responses.
- [AC replay](data/action_crosscheck.csv) compares DC outcomes with AC grid intervals for Table 8. Unknown supply remains unresolved.
- [Identical networks](data/matched-states.csv) summarizes the IEEE 118-bus check.

The experiments use synthetic stress conditions. The thresholds do not describe a utility protection policy.
