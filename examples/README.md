# Replaying the IEEE 57-bus comparison in Fig. 4b

Line 3 is out of service. The alternative retains line 32 and the reference opens it. The model applies the same subsequent outage and the same two relay pickup multipliers to both network configurations. A positive loss difference means that retaining line 32 leaves more demand unserved.

From the repository root, run the example with Python 3 and NumPy.

```bash
python -m pip install numpy
python examples/replay_ieee57.py
python examples/replay_ieee57.py --trace
```

The script solves 14 cascades, one pair for each of seven equally weighted contingencies. It checks bus power balance, verifies that every intermediate interval contains the terminal loss difference, and compares all seven differences and their mean with the archived results to within 0.000001 MW.

For the subsequent outage of line 15, the difference is **268.4319 MW**. Across all seven cases, the mean is **48.568907 MW**. With `--trace`, each round shows the paired interval in MW and the lines that trip under the two actions. Line numbers start at 1. Outage 0 means no further initiating outage.

## Input and scope

[ieee57.json](ieee57.json) contains the study's frozen operating state for seed 8501. It uses the network topology from PYPOWER's IEEE 57-bus test case, the study dispatch and loads, and calibrated branch ratings. Each branch row records its end buses, DC flow coefficient in MW per radian, active-power rating in MW, and relay group. The row number identifies the line. The coefficient incorporates the 100 MVA base, reactance and transformer tap ratio.

The supplied relay setting lies inside a region attaining the archived maximum for this pair under equal weights. The [seven recorded differences](../data/ieee57-line3.csv) link this replay to Fig. 4b. The calculation starts after candidate screening. It evaluates the supplied point only. Establishing the maximum over the full relay domain requires the separate partition analysis. A single point below the allowance cannot establish compliance throughout that domain.

## Test system attribution

The branch topology and coefficients derive from PYPOWER 5.1.19 `case57`, based on the University of Washington IEEE 57-bus test case (`ieee57cdf.txt`). The [upstream license](upstream/PYPOWER/LICENSE) and [credits](upstream/PYPOWER/AUTHORS) accompany the case. The frozen operating point and relay assumptions belong to this study.

[Back to the study](../README.md) · [Reproduction guide](../docs/reproduce.md)
