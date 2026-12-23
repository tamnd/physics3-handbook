"""A1, Chapter 7, fig:str-tsi. The total solar irradiance from 1978 to 2025: the daily Community-Consensus TSI
Composite (kopp2025tsi; the method of dudokdewit2017), its level set at 0.350 W/m^2 from the weighted mean of the
instruments, from data/A1/tsi-composite. The thin grey line is the mean of each 27 days (one turn of the Sun), the thick line the
running mean over 365 days. The points with bars are the 27-day means that hold 1 July of every fourth year, with
the mean 1-sigma statistical uncertainty of their days. The open circle is the lowest day of the record. The cycles are
numbered at the maxima of the smoothed sunspot number (data/A1/silso-sunspots, sn-cycles.csv).

The program checks the numbers of the text: the yearly means near the minima of 1986, 1996, 2008 and 2019 lie at
1361.1 to 1361.4 W/m^2 and those near the maxima of 1989, 2001, 2014 and 2024 at 1362.0 to 1362.4, so the cycle
changes the flux by about 0.9 W/m^2, 0.07 percent; the lowest day, 29 October 2003, is 1358.3 W/m^2, 3.5 W/m^2 or 0.26 percent
below the mean of the year around it; the ROB composite (dewitte2016) lies 1.6 W/m^2 above it on the days that both give from 2003 to 2025.
"""

import datetime as dt
import os

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _a1_07 import ROOT, rows

D = os.path.join(ROOT, "data", "A1", "tsi-composite", "extract")


def load():
    t, v, u, days = [], [], [], []
    for name in ("tsi-daily-1978-2001.csv", "tsi-daily-2002-2025.csv"):
        with open(os.path.join(D, name), encoding="utf-8") as fh:
            for line in fh:
                if line.startswith("#") or line.startswith("date"):
                    continue
                d, a, b = line.strip().split(",")
                day = dt.date.fromisoformat(d)
                days.append(day)
                t.append(day.year + (day.timetuple().tm_yday - 0.5) / (366 if day.year % 4 == 0 else 365))
                v.append(float(a))
                u.append(float(b))
    return days, np.array(t), np.array(v), np.array(u)


DAYS, T, V, U = load()
assert len(V) == 16908 and DAYS[0] == dt.date(1978, 11, 16) and DAYS[-1] == dt.date(2025, 3, 1)

# the means of 27 days
N27 = len(V) // 27
T27 = T[: N27 * 27].reshape(N27, 27).mean(axis=1)
V27 = V[: N27 * 27].reshape(N27, 27).mean(axis=1)

# the running mean over 365 days
K = np.ones(365) / 365
VY = np.convolve(V, K, mode="valid")
TY = T[182: 182 + len(VY)]
TY, VY = TY[::15], VY[::15]           # one point every 15 days is enough for the smooth line


def year_mean(a, b):
    sel = [(x >= dt.date.fromisoformat(a)) and (x < dt.date.fromisoformat(b)) for x in DAYS]
    return float(V[np.array(sel)].mean())


MINS = [year_mean(a, b) for a, b in (("1986-01-01", "1987-01-01"), ("1996-01-01", "1997-01-01"),
                                      ("2008-06-01", "2009-06-01"), ("2019-06-01", "2020-06-01"))]
MAXS = [year_mean(a, b) for a, b in (("1989-07-01", "1990-07-01"), ("2001-06-01", "2002-06-01"),
                                      ("2014-01-01", "2015-01-01"), ("2024-03-01", "2025-03-01"))]
assert all(1361.1 <= m <= 1361.4 for m in MINS), MINS
assert all(1362.0 <= m <= 1362.4 for m in MAXS), MAXS
SWING = np.mean(MAXS) - np.mean(MINS)
assert 0.8 <= SWING <= 1.0 and round(100 * SWING / 1361, 2) == 0.07, SWING

LOW = int(np.argmin(V))
assert DAYS[LOW] == dt.date(2003, 10, 29) and round(V[LOW], 1) == 1358.3
AROUND = V[LOW - 182: LOW + 183].mean()
assert round(AROUND - V[LOW], 1) == 3.5 and round(100 * (AROUND - V[LOW]) / AROUND, 2) == 0.26, (AROUND, V[LOW])

# the sample: the block of 27 days that holds 1 July of every fourth year, with the mean uncertainty of its days
SAMPLE = [DAYS.index(dt.date(y, 7, 1)) // 27 for y in range(1980, 2025, 4)]
U27 = U[: N27 * 27].reshape(N27, 27).mean(axis=1)
assert max(U27[SAMPLE]) < 0.3 and min(U27[SAMPLE]) > 0.03, U27[SAMPLE]

# the maxima of the smoothed sunspot number, cycles 21 to 25 (WDC-SILSO, data/A1/silso-sunspots); the label of cycle
# 21 sits a year after its maximum, off the axis
MAXIMA = {int(r["cycle"]): r["max_year"] + (r["max_month"] - 0.5) / 12
          for r in rows(os.path.join(ROOT, "data", "A1", "silso-sunspots", "extract", "sn-cycles.csv"))}
assert round(MAXIMA[21], 2) == 1979.96 and round(MAXIMA[25], 2) == 2024.79
CYCLES = [(n, MAXIMA[n] + (1.0 if n == 21 else 0.0)) for n in range(21, 26)]

# the ROB composite on the days that both have
ROB = {}
with open(os.path.join(D, "tsi-daily-rob-2003-2026.csv"), encoding="utf-8") as fh:
    for line in fh:
        if line[0].isdigit():
            d, a = line.strip().split(",")[:2]
            ROB[d] = float(a)
DIFF = [ROB[x.isoformat()] - v for x, v in zip(DAYS, V, strict=True) if x.isoformat() in ROB]
assert round(float(np.mean(DIFF)), 1) == 1.6, np.mean(DIFF)

XR, YR = (1978.0, 2026.0), (1358.0, 1364.0)

ALT = ("A plot of the total solar irradiance, from 1358 to 1364 watts per square metre, against the year, from 1978 "
       "to 2026. A thin grey line, the mean of each 27 days, wiggles around a thick smooth line, the yearly mean. "
       "The smooth line rises and falls with the sunspot cycles 21 to 25, near 1362 watts per square metre at each "
       "maximum and near 1361.3 at each minimum, in 1986, 1996, 2008 and 2019. Near the maxima the grey line dips "
       "by up to a watt per square metre. An open circle far below, at 1358.3 on 29 October 2003, marks the lowest "
       "single day. Twelve points on the grey line, one every four years, carry short error bars, a few tenths of a "
       "watt per square metre early on and less than a tenth after 2003.")


@figure("a1-07-tsi", size=(FULL, 2.6), aspect="auto", alt=ALT)
def tsi(c):
    f = ph.Frame(c, XR, YR, box=(0, 0, 6.4, 2.8))
    f.axes(r"\text{year}", "F", "", "W/m^2", xticks=[1980, 1985, 1990, 1995, 2000, 2005, 2010, 2015, 2020, 2025],
           yticks=[1358, 1359, 1360, 1361, 1362, 1363, 1364], grid=False, over=0.2)
    f.curve((T27, V27), color="muted", width=style.CONSTR)
    f.curve((TY, VY), color="accent", width=style.CURVE)
    f.errorbars(T27[SAMPLE], V27[SAMPLE], yerr=U27[SAMPLE], color="ink", r=1.6, cap=2.5)
    for n, y in CYCLES:
        c.text(f(y, 1363.55), f"cycle {n}", pos="center")
    f.point(T[LOW], V[LOW], color="ink", r=1.8, hollow=True)
    c.text(f(T[LOW], V[LOW]), "29 October 2003", pos="right", gap=3)
