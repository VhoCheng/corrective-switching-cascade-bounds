<h1 align="center">IEEE 57-bus cascade replay</h1>

<p align="center">
  <a href="../README.md"><strong>🏠&nbsp;Overview</strong></a> &emsp;
  <a href="../docs/figures.md"><strong>📊&nbsp;11&nbsp;figures</strong></a> &emsp;
  <a href="../data/README.md"><strong>🗂️&nbsp;Data</strong></a> &emsp;
  <a href="../docs/reproduce.md"><strong>🔬&nbsp;Reproduce</strong></a>
</p>

This example recomputes the seven teal points in [Fig. 4b](../docs/figures.md#fig-4-shared-protection-settings) at one supplied relay configuration. In state `8501`, line 3 is out of service. The alternative retains line 32. The reference opens it. Positive differences mean that retaining line 32 leaves more load unserved.

## Run the replay

From the repository root, run the [paired simulation](replay_ieee57.py) with Python 3 and NumPy. Omit `--trace` for the seven final differences and their mean.

```bash
python3 -m pip install numpy
python3 examples/replay_ieee57.py --trace
```

The expected last line is

```text
Mean at the supplied setting = 48.568907 MW
```

## Read the trace

Each of the seven equally weighted contingencies starts two simulations with the same relay settings. Each round reports the bounds on additional unserved load and the lines that trip under each action. Line numbers start at 1. Outage 0 means there is no further initiating outage.

For the outage of line 15 the final difference is **268.4319 MW**. For line 17 it is **0 MW** at this setting. The [seven archived records](../data/ieee57-line3.csv) also give each contingency's individual maximum, which may occur elsewhere in the relay range.

The script solves 14 cascades, checks nodal power balance and verifies that each intermediate interval contains the terminal loss difference. It compares the seven differences and their mean with the expected values in the input file to within 0.000001 MW.

## Input and scope

[ieee57.json](ieee57.json) contains the study's frozen operating state for seed 8501. It uses the network topology from PYPOWER's IEEE 57-bus test case, the study dispatch and loads, and calibrated branch ratings. Each branch row records its end buses, DC flow coefficient in MW per radian, active-power rating in MW, and relay group. The row number identifies the line. The coefficient incorporates the 100 MVA base, reactance and transformer tap ratio.

The supplied relay setting lies inside a region attaining the archived maximum for this pair under equal weights. The [seven recorded differences](../data/ieee57-line3.csv) link this replay to Fig. 4b. The calculation starts after candidate screening. It evaluates the supplied point only. Establishing the maximum over the full relay domain requires the separate partition analysis. A single point below the allowance cannot establish compliance throughout that domain.

## Test system attribution

The branch topology and coefficients derive from PYPOWER 5.1.19 `case57`, based on the University of Washington IEEE 57-bus test case (`ieee57cdf.txt`). The [upstream license](upstream/PYPOWER/LICENSE) and [credits](upstream/PYPOWER/AUTHORS) accompany the case. The frozen operating point and relay assumptions belong to this study.

<p align="center"><img src="../assets/switch.svg" width="100%" alt=""></p>

<p align="center">
  <a href="../README.md">Study overview</a> &emsp;
  <a href="../README.md#quick-start">Quick start</a> &emsp;
  <a href="../README.md#contact">✉️&nbsp;Contact</a>
</p>
