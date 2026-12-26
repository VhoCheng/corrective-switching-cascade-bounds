# Data guide

[Study overview](../README.md) · [Figures](../docs/figures.md) · [Reproduction guide](../docs/reproduce.md)

These are selected records from synthetic operating states on standard test systems. Most tables cover IEEE 57. The IEEE 118 results are in `matched-states.csv`. The network input for the [single-setting IEEE 57 replay](../examples/ieee57.json) is stored separately.

## Units and identifiers

- The original cohort has 56 comparisons in 24 operating states. The confirmation cohort has 48 in 22 states. Repeated runs of one comparison share the same inputs.
- `seed` and `state` identify the operating point within a test system. In IEEE 57, join them with a local action index using [action_map.csv](action_map.csv). Index 0 retains the observed topology. An action such as `open_32` refers directly to a one-based branch number.
- `a` denotes the alternative and `h` the fixed reference. Some timing files use `action` or `alternative` for a local index. In the AC tables those columns use action names. The opening lists in [scenario_overlap.csv](scenario_overlap.csv) are sorted by branch number, independently of local action indices. Contingency 0 means no further outage.
- Loss is measured in MW. Each difference is the alternative's terminal unserved load minus the reference's. Positive values favor the reference. `H` is the maximum weighted difference over common relay configurations. `eta` is the allowance in MW. Relay multipliers are dimensionless. Timings are elapsed seconds unless a field specifies CPU time, counts or percentages.
- For the main test, all seven contingencies have equal weight. The two relay multipliers range from 0.84 to 1.30. Each applies to one group of odd- or even-indexed branches. The allowance is 50 MW.

## Operating states and bounds

| File | Contents |
|---|---|
| [action_map.csv](action_map.csv) | State, observed outage, action name, action index and reference index. |
| [candidate_limits.csv](candidate_limits.csv) | Candidate screening and rejection counts. Exclude `pooled` rows before summing individual states. |
| [scenario_overlap.csv](scenario_overlap.csv) | Retained openings and subsequent contingencies for each state. |
| [matched-states.csv](matched-states.csv) | Four IEEE 118 states at 25 settings each. `later` counts matches with later trips. `off` and `on` count expansions without and with matching. |
| [factorial_summary.csv](factorial_summary.csv) | Expansion cap, island bounds flag, setting rule, number classified and median interval width. |
| [timing_states.csv](timing_states.csv) | Time and expansions when stopping at classification or continuing to completion, by confirmation state. |
| [setting_bounds.csv](setting_bounds.csv) | 104 comparisons under each of three weight profiles. `shared`, `two` and `separate` are in MW. |
| [ieee57-line3.csv](ieee57-line3.csv) | State 8501, retaining vs opening line 32. Each row gives one difference at a common maximizer and its independent maximum. |

In `setting_bounds.csv`, `quiet` assigns half of the total weight to continued operation. `front_loaded` doubles the weight of the three highest-ranked outages before normalization. The `two` column groups continued operation with those three outages and allows a second configuration for the remaining three.

## Operating point and timing tests

| File | Contents |
|---|---|
| [initial_times.csv](initial_times.csv) | Fig. 6a–b. Medians for the original 56 comparisons, eight workers, 50 MW. `physical` uses all bounds, `terminal` uses resolved regions, `full` waits for completion. |
| [initial_changes.csv](initial_changes.csv) | Fig. 6c. Initial and revised differences for a 2% reduction in injections. |
| [injection_example.json](injection_example.json) | Fig. 6d. Per-contingency losses at a common setting for state 8508 and its scaled variant. |
| [perturbation_pairs.csv](perturbation_pairs.csv) | Eligibility after scaling injections. Both checks must pass for a pair to be retained. |
| [confirmation_times.csv](confirmation_times.csv) | Three repeats, four allowances and three reporting methods per confirmation pair. `partial` uses all bounds, `settled` uses resolved regions and `complete` waits for completion. |
| [confirmation_sampling.csv](confirmation_sampling.csv) | Fig. 7b. Violations found at 4, 16 and 64 sampled settings. Select `eta = 50`. |
| [sampling_summary.csv](sampling_summary.csv) | Fig. 8. Distribution of detection counts under repeated sampling and the midpoint grid. |
| [receipt_times.csv](receipt_times.csv) | First equal-time trial. `reference` is the full-range classification and `alternative` is a local index. |
| [arrival_medians.csv](arrival_medians.csv) | Repeat trial. `reference_MW` is the full-domain difference and `action` is a local index. |
| [alternative_summary.csv](alternative_summary.csv) | Classified and pending alternatives by deadline and method in the two trials. |
| [state_counts.csv](state_counts.csv) | Counts of operating states meeting a decision target. The `3of3` columns require success in all three repeats. |
| [timing_bootstrap.csv](timing_bootstrap.csv) | State-level resampling intervals for gains in detection rate, in percentage points. |

In the two equal-time trials, `original` and `replication` use the **same 48 confirmation comparisons**. The methods are `paired` for island bounds, `local` for adaptive sampling, `sobol` for scrambled Sobol sampling, `resolved` for resolved regions, `wait` for pair completion and `separate` for full-domain calculations with reference reuse. A blank or infinite time indicates an unobserved decision.

For each confirmation pair at 50 MW, compute the median of `end - time` across repeats under `partial`. The reported median lead then uses the 31 above-allowance pairs.

## Model sensitivity

| File | Contents |
|---|---|
| [relay_groups.csv](relay_groups.csv) | Two-group range tests and observed values from four-group searches. |
| [neighbors.csv](neighbors.csv) | Local perturbations around four-group settings where a violation was observed. |
| [rankings.csv](rankings.csv) | Full-domain regret and excess regret for actions selected on finite grids. |
| [first_round.json](first_round.json) | Initial overload comparison. The count of 395 excludes 25 islanded cases from the set comparison. |
| [ac_outages.csv](ac_outages.csv) | Fig. 11a. Unresolved fractions are `open_supply / n` for each outage in the original (`base`) and redispatch (`opf`) models. |
| [paired_settings.csv](paired_settings.csv) | 48 comparisons × 25 common settings. Pointwise DC differences and AC intervals, including independent bounds before matching. |
| [action_crosscheck.csv](action_crosscheck.csv) | DC full-domain and grid maxima with bounds on the AC grid maximum. The final fields refer to a setting attaining the largest AC lower bound. |

The AC experiment changes both the flow equations and the controls within each island. An unresolved interval cannot establish compliance. The grid comparison covers the sampled settings only.
