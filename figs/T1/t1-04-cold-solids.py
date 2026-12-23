"""T1, Chapter 4, fig:cal-cold-solids. The molar heat capacity C_p of solid copper and lead from 100 K to 600 K.

The data are the NIST-JANAF tables Cu-001 and Pb-001 (Chase 1998) in data/Q1/janaf-heat-capacities/extract/solids.csv
(the copper row at 100 K is in the file twice; the figure keeps one). The dashed line is 3R = 24.94 J/(mol K). The
tables give C_p to better than 1 percent, so the error bars of 1 percent hide under the dots. Asserted: copper 16.010
J/(mol K) at 100 K, which is 0.642 times 3R, 22.631 at 200 K and 24.442 at 298.15 K (0.980 times 3R); lead 24.426 at
100 K (0.979 times 3R) and 26.836 at 298.15 K.
"""

import csv
import os

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "..", "..", "data", "Q1", "janaf-heat-capacities", "extract", "solids.csv"),
          newline="") as fh:
    ROWS = list(csv.DictReader(ln for ln in fh if not ln.startswith("#")))

R3 = 3 * 8.314
DATA = {s: sorted({float(r["T_K"]): float(r["Cp_J_molK"]) for r in ROWS if r["formula"] == s}.items())
        for s in ("Cu", "Pb")}
CU, PB = dict(DATA["Cu"]), dict(DATA["Pb"])
assert (CU[100], CU[200], CU[298.15]) == (16.010, 22.631, 24.442) and (PB[100], PB[298.15]) == (24.426, 26.836)
assert (round(CU[100] / R3, 3), round(CU[298.15] / R3, 3), round(PB[100] / R3, 3)) == (0.642, 0.980, 0.979)

ALT = ("A graph of the molar heat capacity in joules per mole and kelvin, from 0 to 30, against the temperature in "
       "kelvins, from 0 to 650, for solid copper and solid lead. A dashed horizontal line marks 3 R, 24.9. Lead "
       "starts at 24.4 at 100 kelvins, close to the line, and rises slowly to 29.4 at 600 kelvins. Copper starts far "
       "below, at 16.0 at 100 kelvins, rises to 22.6 at 200 kelvins and 24.4 at room temperature, and ends at 26.5 "
       "at 600 kelvins.")


@figure("t1-04-cold-solids", size=(WIDE, 2.4), alt=ALT)
def cold_solids(c):
    f = ph.Frame(c, (0, 650), (0, 32), box=(0, 0, 3.4, 2.0))
    f.axes("T", r"C_{p,\mathrm{m}}", "K", r"J/(mol\,K)", xticks=[0, 100, 200, 300, 400, 500, 600],
           yticks=[0, 10, 20, 30], over=0.15)
    f.curve(lambda t: R3, 0, 650, color="ink", width=style.CTRL, dash="dashed")
    c.label(f(645, R3), "3R", pos="below left", gap=3)
    for s, col, dash in (("Pb", "series2", "dashed"), ("Cu", "series1", "solid")):
        ts, cs = [t for t, _ in DATA[s]], [v for _, v in DATA[s]]
        f.curve((ts, cs), color=col, width=style.VECTOR, dash=dash)
        f.errorbars(ts, cs, yerr=[0.01 * v for v in cs], color=col)
    c.text(f(450, 28.3), "lead", pos="above", gap=5, color="series2")
    c.text(f(160, 19.5), "copper", pos="right", gap=6, color="series1")
