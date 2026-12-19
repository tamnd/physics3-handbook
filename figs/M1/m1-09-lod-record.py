"""M1, Chapter 9, fig:lod-record. The excess of the length of the day over 86 400 s from 1962 to 2026, from the IERS
series EOP 20 C04 (refs/iers-eop20c04.yaml, data/M1/iers-lod): every fifth daily value (thin grey line), the 12-month
running mean of the monthly means (accent), and the least-squares line through all days (dashed). The numbers come
from data/M1/iers-lod/extract/fit.json, which fetch.py writes."""

import csv
import json
import os

from phb.figlib import FULL, figure, style

from _m1_06 import Frame

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "M1", "iers-lod", "extract")
with open(os.path.join(DATA, "lod_5day.csv")) as f:
    DAYS = [(float(r["year"]), float(r["lod_ms"])) for r in csv.DictReader(f)]
with open(os.path.join(DATA, "lod_monthly.csv")) as f:
    MONTHS = [(float(r["mid_year"]), float(r["lod_ms"])) for r in csv.DictReader(f)]
FIT = json.load(open(os.path.join(DATA, "fit.json")))
MEAN12 = [(MONTHS[i][0], sum(m[1] for m in MONTHS[i - 6:i + 6]) / 12) for i in range(6, len(MONTHS) - 6)]
TOP = max(MEAN12, key=lambda m: m[1])
LOW = min(MEAN12, key=lambda m: m[1])
assert round(TOP[1], 1) == 3.1 and int(TOP[0]) == 1972 and round(LOW[1], 1) == -0.3 and int(LOW[0]) == 2022
assert round(FIT["trend_ms_per_century"], 1) == -4.2

ALT = ("A graph of the length of the day less 86 400 seconds, in milliseconds, against the year from 1962 to 2026. "
       "A thin grey line of daily values wiggles up and down by about one millisecond each year. A thick line, the "
       "mean over 12 months, rises from about 1.3 ms in 1962 to a peak of 3.1 ms in 1972, falls to about 0.7 ms "
       "near 2000, stays there to about 2010, and falls to -0.3 ms in 2022. A dashed straight line through all the "
       "days falls by 4.2 ms per century.")


@figure("m1-09-lod-record", size=(FULL, 2.5), alt=ALT)
def record(c):
    f = Frame(c, (1960, 2028), (-1.5, 4.5), (0, 0, 8.4, 3.5))
    f.axes(xlabel="", ylabel=r"\mathrm{LOD} - 86\,400\ \mathrm{s}\ \ (\mathrm{ms})",
           xticks=[1970, 1980, 1990, 2000, 2010, 2020], yticks=[-1, 1, 2, 3, 4], xat=0, yat=1960)
    c.curve([f(t, v) for t, v in DAYS], color="muted", width=style.CONSTR)
    c.curve([f(t, v) for t, v in MEAN12], color="accent", width=style.CURVE)
    a, b = FIT["trend_ms_at_1962"], FIT["trend_ms_at_2026"]
    c.path([f(1962, a), f(2026, b)], color="ink", width=style.VECTOR, dash="dashed")
    c.point(f(*TOP), color="accent")
    c.path([f(*TOP), f(1984, 3.9)], color="ink", width=style.CONSTR)
    c.label(f(1984, 3.9), r"3.1\ \mathrm{ms}", pos="right", size="footnotesize")
    c.point(f(*LOW), color="accent")
    c.path([f(*LOW), f(2012, -0.95)], color="ink", width=style.CONSTR)
    c.label(f(2012, -0.95), r"-0.3\ \mathrm{ms}", pos="left", size="footnotesize")
    c.label(f(2003, 2.05), r"-4.2\ \mathrm{ms}\ \text{per century}", pos="right", size="footnotesize")
    c.path([f(2003, 2.05), f(1993, FIT["trend_ms_at_1962"] + (FIT["trend_ms_at_2026"] - a) * 31 / 64 + 0.05)],
           color="ink", width=style.CONSTR)
