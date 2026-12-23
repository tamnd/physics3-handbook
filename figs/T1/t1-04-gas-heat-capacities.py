"""T1, Chapter 4, fig:cal-gas-heat-capacities. The two molar heat capacities of three gases, and their ratio, from 250 K
to 1000 K at 1 atm.

The data are the isobars of the NIST WebBook (data/T1/nist-webbook-fluids/extract/gases.csv, Lemmon et al.): helium,
nitrogen and carbon dioxide, each 16 temperatures. (a) C_p/R (solid) and C_V/R (dashed), with R = 8.314 J/(mol K).
(b) gamma = C_p/C_V. Asserted: helium 12.473 and 20.786 J/(mol K) at 300 K, so gamma = 1.67; nitrogen 20.819 and
29.172 at 300 K, gamma = 1.401, and 24.386 and 32.703 at 1000 K; carbon dioxide 26.769 and 35.436 at 250 K, 29.018
and 37.524 at 300 K, gamma = 1.293, and 46.000 and 54.322 at 1000 K. In every row C_p - C_V lies within 5 % of R.
"""

import csv
import os

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

HERE = os.path.dirname(os.path.abspath(__file__))
R = 8.314
with open(os.path.join(HERE, "..", "..", "data", "T1", "nist-webbook-fluids", "extract", "gases.csv"),
          newline="") as fh:
    ROWS = list(csv.DictReader(line for line in fh if not line.startswith("#")))
GAS = {}
for r in ROWS:
    GAS.setdefault(r["formula"], []).append((float(r["T_K"]), float(r["Cv_J_molK"]), float(r["Cp_J_molK"])))
AT = {(g, t): (cv, cp) for g, rows in GAS.items() for t, cv, cp in rows}

assert sorted(GAS) == ["CO2", "He", "N2"] and all(len(v) == 16 for v in GAS.values())
assert AT["He", 300] == (12.473, 20.786) and round(20.786 / 12.473, 2) == 1.67
assert AT["N2", 300] == (20.819, 29.172) and round(29.172 / 20.819, 3) == 1.401
assert AT["N2", 1000] == (24.386, 32.703)
assert AT["CO2", 250] == (26.769, 35.436) and AT["CO2", 300] == (29.018, 37.524) and AT["CO2", 1000] == (46.0, 54.322)
assert round(37.524 / 29.018, 3) == 1.293
assert all(abs(cp - cv - R) < 0.05 * R for rows in GAS.values() for _, cv, cp in rows)

COLOUR = {"He": "series1", "N2": "series2", "CO2": "series3"}
NAME = {"He": r"\mathrm{He}", "N2": r"\mathrm{N_2}", "CO2": r"\mathrm{CO_2}"}

ALT = ("Two graphs against the temperature from 250 to 1000 kelvin, from NIST data at one atmosphere. (a) The molar "
       "heat capacities in units of R. Helium has flat lines at 1.5 for C V and 2.5 for C p. Nitrogen starts at 2.5 "
       "and 3.5 near room temperature and rises to 2.9 and 3.9 at 1000 kelvin. Carbon dioxide starts at 3.2 and "
       "4.3 at 250 kelvin and rises to 5.5 and 6.5. For each gas the two lines stay about 1 apart. (b) The ratio "
       "gamma. Helium stays at 1.67. Nitrogen is 1.40 near room temperature and falls to 1.34. Carbon dioxide falls "
       "from 1.32 to 1.18.")


@figure("t1-04-gas-heat-capacities", size=(FULL, 2.4), panels=2, alt=ALT)
def gas_heat_capacities(a, b):
    f = ph.Frame(a, (250, 1000), (1, 7), box=(0, 0, 2.0, 1.8))
    f.axes("T", "C_\\mathrm{m}/R", "K", "", xticks=[250, 500, 750, 1000], yticks=[1, 2, 3, 4, 5, 6, 7], grid=True,
           over=0.12)
    for g, rows in GAS.items():
        ts = [t for t, _, _ in rows]
        f.curve((ts, [cp / R for _, _, cp in rows]), color=COLOUR[g], width=style.CURVE)
        f.curve((ts, [cv / R for _, cv, _ in rows]), color=COLOUR[g], width=style.CURVE, dash="dashed")
        a.label(f(1000, rows[-1][2] / R), NAME[g], pos="right", color=COLOUR[g], size="footnotesize")
    for y, sym, dash in ((6.6, "C_p", "solid"), (6.0, "C_V", "dashed")):
        a.segment(f(290, y), f(370, y), color="ink", width=style.CURVE, dash=dash)
        a.label(f(380, y), sym, pos="right", size="footnotesize")
    a.caption = "heat capacities"
    h = ph.Frame(b, (250, 1000), (1.1, 1.75), box=(0, 0, 2.0, 1.8))
    h.axes("T", "\\gamma", "K", "", xticks=[250, 500, 750, 1000], yticks=[1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7],
           grid=True, over=0.12)
    for g, rows in GAS.items():
        h.curve(([t for t, _, _ in rows], [cp / cv for _, cv, cp in rows]), color=COLOUR[g], width=style.CURVE)
        b.label(h(1000, rows[-1][2] / rows[-1][1]), NAME[g], pos="right", color=COLOUR[g], size="footnotesize")
    b.caption = "their ratio"
