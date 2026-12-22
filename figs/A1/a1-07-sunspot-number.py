"""A1, Chapter 7, fig:str-sunspot-number. The sunspot number since 1749: the monthly mean (thin, grey) and the
13-month smoothed mean (accent), with the number of each cycle at its maximum. Data: WDC-SILSO, Royal Observatory of
Belgium, Brussels (data/A1/silso-sunspots: sn-monthly.csv, sn-smoothed.csv, sn-cycles.csv; the sunspot number V2.0,
clette2016).

The program checks what the caption and the text say: 25 cycles have their maximum since 1755; the cycles last from
9 to about 12 and a half years, 11.0 on average; the highest smoothed maximum is that of cycle 19 in 1958, near 285;
cycle 24 was the weakest of the last hundred years, and cycle 25 peaked in October 2024 near 161.
"""

import os

import numpy as np

from phb.figlib import FULL, figure, style

from _a1_07 import SILSO, rows
from phb.figlib.physics import Frame

MON = rows(os.path.join(SILSO, "sn-monthly.csv"))
SMO = rows(os.path.join(SILSO, "sn-smoothed.csv"))
CYC = rows(os.path.join(SILSO, "sn-cycles.csv"))

assert len(CYC) == 25 and CYC[0]["cycle"] == 1 and CYC[-1]["cycle"] == 25
LENGTHS = [r["length_years"] for r in CYC if r["length_years"] != ""]
assert len(LENGTHS) == 24 and min(LENGTHS) >= 9.0 and max(LENGTHS) <= 13.7
assert abs(np.mean(LENGTHS) - 11.0) < 0.1, np.mean(LENGTHS)
TOP = max(CYC, key=lambda r: r["max_sn_smoothed"])
assert TOP["cycle"] == 19 and TOP["max_year"] == 1958 and 280 < TOP["max_sn_smoothed"] < 290
C24, C25 = CYC[23], CYC[24]
assert all(C24["max_sn_smoothed"] < r["max_sn_smoothed"] for r in CYC[14:23])
assert C25["max_year"] == 2024 and C25["max_month"] == 10 and 155 < C25["max_sn_smoothed"] < 165
assert max(r["sn"] for r in MON) < 400

ALT = ("A graph of the sunspot number from 1749 to 2026. A thin grey line of monthly values rises and falls in about "
       "25 humps, and a smooth red line follows its middle. The humps come about every 11 years and differ in height: "
       "low ones around 1800 to 1820, a high one near 1958 with a smoothed peak near 285, a low one in 2014 and a "
       "moderate one in 2024. Each hump is numbered from 1, in 1761, to 25, in 2024.")


@figure("a1-07-sunspot-number", size=(FULL, 1.85), alt=ALT, aspect="auto")
def sunspot_number(c):
    f = Frame(c, (1745, 2030), (0, 480), box=(0, 0, 5.0, 1.45))
    f.axes("", "", xticks=range(1750, 2030, 25), yticks=(0, 100, 200, 300, 400), grid=False,
           over=(0.08, 0.08))
    c.text(f(1745, 480) + (0.08, 0.06), "sunspot number", pos="right", gap=4)
    f.curve(([r["decimal_year"] for r in MON], [r["sn"] for r in MON]), color="muted", width=style.CONSTR)
    f.curve(([r["decimal_year"] for r in SMO], [r["sn_smoothed"] for r in SMO]), color="accent", width=style.VECTOR)
    for r in CYC:
        x = r["max_year"] + (r["max_month"] - 0.5) / 12
        top = max(m["sn"] for m in MON if abs(m["decimal_year"] - x) < 1.5)
        c.label(f(x, min(top, 395)), f"{int(r['cycle'])}", pos="above", gap=1.5, math=False)
