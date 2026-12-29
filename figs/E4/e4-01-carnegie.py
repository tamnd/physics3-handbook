"""E4, Chapter 1, fig:bnd-carnegie. The daily curve of the fair-weather field over the oceans.

The harmonic fits of the measurements of the Carnegie, Harrison (2020) Table 2, rows "CIW568 Table 2", from
data/E4/carnegie-curve/extract/coefficients.csv: F(t) = A0 + sum_n A_n sin(n t 360/24 + p_n), t in hours UT, the
angles in degrees. Cruises IV to VI (dashed) and cruise VII (accent), with the hourly values of extract/hourly.csv
as dots, which are the same fits at the half hours (asserted to 0.05 V/m). The right scale is the size of the charge
of the Earth, 4 pi eps0 R^2 E with R = 6371 km, in 1e5 C. Asserted: both least between 2 and 4 h and largest between
18 and 20 h UT; cruise VII from 111 to 156 V/m; the means 116 and 132 V/m.
"""

import csv
import math
import os

from _e4_01 import EPS0
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "E4", "carnegie-curve", "extract")
QPER = 4 * math.pi * EPS0 * 6.371e6 ** 2

with open(os.path.join(DATA, "coefficients.csv"), encoding="utf-8") as fh:
    ROWS = {r["cruises"]: r for r in csv.DictReader(fh) if r["source"] == "CIW568 Table 2"}
with open(os.path.join(DATA, "hourly.csv"), encoding="utf-8") as fh:
    HOURLY = list(csv.DictReader(fh))


def fit(name):
    r = ROWS[name]
    a0 = float(r["A0_V_per_m"])
    amp = [float(r[f"A{n}_V_per_m"]) for n in range(1, 5)]
    ph_ = [float(r[f"p{n}_deg"]) for n in range(1, 5)]
    return lambda t: a0 + sum(amp[n - 1] * math.sin(math.radians(n * t * 15 + ph_[n - 1])) for n in range(1, 5))


OLD, NEW = fit("IV-VI"), fit("VII")
TS = [float(r["ut_h"]) for r in HOURLY]
PT_OLD = [float(r["pg_IV_VI_ciw568_V_per_m"]) for r in HOURLY]
PT_NEW = [float(r["pg_VII_ciw568_V_per_m"]) for r in HOURLY]
assert all(abs(OLD(t) - e) < 0.051 for t, e in zip(TS, PT_OLD))
assert all(abs(NEW(t) - e) < 0.051 for t, e in zip(TS, PT_NEW))
GRID = [24 * i / 960 for i in range(961)]
for fn in (OLD, NEW):
    lo, hi = min(GRID, key=fn), max(GRID, key=fn)
    assert 2 < lo < 4 and 18 < hi < 20
assert abs(min(map(NEW, GRID)) - 111) < 1 and abs(max(map(NEW, GRID)) - 156) < 1
assert round(sum(PT_OLD) / 24) == 116 and round(sum(PT_NEW) / 24) == 132

ALT = ("The fair-weather field in volts per metre against universal time from 0 to 24 hours, with a second scale "
       "on the right for the charge of the Earth in units of 10 to the 5 coulombs. Two smooth curves with dots at "
       "each hour have the same shape: a low near 3 hours, a slow rise through the day, a high near 19 hours and a "
       "fall in the evening. The dashed curve for the older cruises runs from about 100 to 136; the accent curve "
       "for cruise VII lies higher, from about 111 to 156, which is a charge from 5 to 7 on the right scale.")


@figure("e4-01-carnegie", size=(FULL * 0.9, 2.3), alt=ALT)
def carnegie(c):
    f = ph.Frame(c, (0.0, 24.0), (90.0, 170.0), box=(0, 0, 5.0, 2.6))
    f.axes("t", "E", "h\\ UT", "V/m", xticks=[0, 3, 6, 9, 12, 15, 18, 21, 24], yticks=[90, 110, 130, 150, 170],
           grid=False)
    c.segment(f(24, 90), f(24, 170), color="ink", width=style.AXIS)
    for q in (5, 6, 7):
        e = q * 1e5 / QPER
        c.tick(f(24, e), (-1, 0))
        c.label(f(24, e), str(q), pos="right", size="footnotesize")
    c.label(f(24, 170), "Q\\ (10^5\\,\\mathrm{C})", pos="above", gap=4)
    f.curve(OLD, color="ink", dash="dashed", n=480)
    f.curve(NEW, color="accent", n=480)
    for t, e in zip(TS, PT_OLD):
        f.point(t, e, color="ink", r=1.2)
    for t, e in zip(TS, PT_NEW):
        f.point(t, e, color="accent", r=1.2)
    c.label(f(12, NEW(12)), "\\mathrm{VII}", pos="above left", color="accent")
    c.label(f(12, OLD(12)), "\\mathrm{IV,\\,V,\\,VI}", pos="below right")
