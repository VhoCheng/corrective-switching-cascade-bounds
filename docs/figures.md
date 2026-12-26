<h1 align="center">Figures and supporting records</h1>

<p align="center">
  <a href="../README.md"><strong>🏠&nbsp;Overview</strong></a> &emsp;
  <a href="../data/README.md"><strong>🗂️&nbsp;Data</strong></a> &emsp;
  <a href="../examples/README.md"><strong>⚡&nbsp;IEEE&nbsp;57&nbsp;replay</strong></a> &emsp;
  <a href="reproduce.md"><strong>🔬&nbsp;Reproduce</strong></a>
</p>

## Figure index

[1](#fig-1-corrective-switching-assessment) · [2](#fig-2-identical-surviving-networks) · [3](#fig-3-island-supply-bounds) · [4](#fig-4-shared-protection-settings) · [5](#fig-5-sensitivity-to-the-allowance) · [6](#fig-6-a-change-in-operating-state) · [7](#fig-7-confirmation-on-new-operating-states) · [8](#fig-8-sampling-budget) · [9](#fig-9-equal-computing-budgets) · [10](#fig-10-relay-groups-and-action-selection) · [11](#fig-11-ac-replay-with-redispatch)

Fig. 1 outlines the method. Figs. 2–11 show simulations in manuscript order. Each figure links to the underlying records or related inputs available here. The [plotting script](../scripts/plot_results.py) redraws Figs. 3, 4 and 9 from CSV files.

## Fig. 1. Corrective switching assessment

![Candidate eligibility checks, paired overload propagation and the screening decision](../figures/switching_framework.png)

A DC loading check and an AC power flow check determine candidate eligibility at the current operating point. The DC cascade model supplies the bounds used for screening. Independent AC tests examine model sensitivity.

[Eligibility checks](../data/candidate_limits.csv) · [Actions and references](../data/action_map.csv) &nbsp; · &nbsp; [↑ Index](#figure-index)

## Fig. 2. Identical surviving networks

![Matches with and without later trips and reductions in cascade expansions on IEEE 118](../figures/equal_state_stops.png)

In the memoryless model, identical residual networks under common inputs have identical continuation losses. Panel a counts matches followed by further trips. Panel b shows the reduction in expansions.

[IEEE 118 records](../data/matched-states.csv) &nbsp; · &nbsp; [↑ Index](#figure-index)

## Fig. 3. Island supply bounds

![Median interval width as effort increases and computation saved at classification](../figures/work_and_bounds.png)

Panel a holds the expansion budget fixed to isolate the effect of island supply constraints. Panel b compares stopping at classification with continuing to completion.

[Fixed budgets](../data/factorial_summary.csv) · [Timing by state](../data/timing_states.csv) &nbsp; · &nbsp; [↑ Index](#figure-index)

## Fig. 4. Shared protection settings

![Three upper bounds for 104 alternatives and the seven loss differences in state 8501](../figures/shared_settings.png)

Panel a changes how relay settings are shared across contingencies. Panel b compares the seven loss differences at a common maximizer with the maximum for each contingency individually.

[Setting bounds](../data/setting_bounds.csv) · [Line 32 records](../data/ieee57-line3.csv) · [Run this example](../examples/README.md) &nbsp; · &nbsp; [↑ Index](#figure-index)

## Fig. 5. Sensitivity to the allowance

![Cumulative clearances under equal weights, half weight on continued operation and three upweighted outages](../figures/allowance_sensitivity.png)

The three panels vary contingency weights. Each curve counts alternatives whose corresponding upper bound satisfies the screening criterion.

[Three weighting profiles](../data/setting_bounds.csv) · [Change the allowance](reproduce.md#change-the-allowance) &nbsp; · &nbsp; [↑ Index](#figure-index)

## Fig. 6. A change in operating state

![Decision times, lead times, a change in injections and loss differences by contingency](../figures/decision_window.png)

Panels a and b show the original 56 comparisons. Panel c compares the initial state with a 2% reduction in injections. Panel d uses state 8508, a different operating point from Fig. 4.

[Timing](../data/initial_times.csv) · [Injection changes](../data/initial_changes.csv) · [Contingency example](../data/injection_example.json) &nbsp; · &nbsp; [↑ Index](#figure-index)

## Fig. 7. Confirmation on new operating states

![Cumulative classifications on the confirmation cohort and violations found by Sobol sampling](../figures/confirmation.png)

Panel a compares the timing of three stopping rules. Panel b counts the known violations detected by a particular scrambled Sobol design at three budgets.

[Three repeats per pair](../data/confirmation_times.csv) · [Sampling counts](../data/confirmation_sampling.csv) &nbsp; · &nbsp; [↑ Index](#figure-index)

## Fig. 8. Sampling budget

![Violations found by Sobol, uniform random and midpoint grid sampling with 16 to 1024 settings](../figures/sampling_repeat.png)

Each method searches for a setting that violates the allowance. The dashed line marks the 31 full-domain violations. The randomized designs show medians and ranges.

[Repeated designs](../data/sampling_summary.csv) &nbsp; · &nbsp; [↑ Index](#figure-index)

## Fig. 9. Equal computing budgets

![Counts of exclusions and clearances over time and per-alternative comparison in the repeat trial](../figures/matched_review_times.png)

Panels a and b compare exclusions and clearances in the first trial. Panel c compares the time to exclude each adverse alternative in the repeat trial.

[First trial](../data/receipt_times.csv) · [Repeat trial](../data/arrival_medians.csv) · [Deadline totals](../data/alternative_summary.csv) &nbsp; · &nbsp; [↑ Index](#figure-index)

## Fig. 10. Relay groups and action selection

![Effect of the setting range, an expanded four-group search and regret after grid-based selection](../figures/scope_controls.png)

Panel a varies the two-group pickup range. Panel b contrasts full-domain two-group results with observed four-group values. The four-group search establishes lower bounds on the maximum. Panel c evaluates grid-selected actions over the full two-group domain.

[Relay groups](../data/relay_groups.csv) · [Local checks](../data/neighbors.csv) · [Regret](../data/rankings.csv) &nbsp; · &nbsp; [↑ Index](#figure-index)

## Fig. 11. AC replay with redispatch

![Share of unresolved supply by outage and bounds on the grid maximum for 48 alternatives](../figures/ac_response.png)

Panel a shows the effect of redispatch on unresolved supply. Panel b reports the interval for each comparison on the tested grid. A violation at a tested setting establishes a violation under the revised model. Clearance over the full setting range requires additional evidence.

[Supply by outage](../data/ac_outages.csv) · [48 comparisons × 25 settings](../data/paired_settings.csv) · [Cross-check](../data/action_crosscheck.csv) &nbsp; · &nbsp; [↑ Index](#figure-index)

<p align="center"><img src="../assets/switch.svg" width="100%" alt=""></p>

<p align="center">
  <a href="../README.md">Study overview</a> &emsp;
  <a href="../README.md#quick-start">Quick start</a> &emsp;
  <a href="../README.md#contact">✉️&nbsp;Contact</a>
</p>
