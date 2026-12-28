"""F6, Chapter 1, fig:prb-lab-spectrum. The spectrum of the lab: the mass of four leptons rebuilt from their energies
and momenta, with the window and the sidebands of the text, and the still picture of the moving figure prb-sidebands.

All 278 events of data/F6/cms-higgs4l; the mass is rebuilt from the four energies and momenta, as Mass in
examples/F6/fourlep, and agrees with the column M to 0.01 GeV. The bins of 3 GeV from 64 to 187 GeV, the range of
the moving figure interactive/prb-sidebands, hold 112 events. The window 121 to 130 GeV holds 12, and the sidebands
103 to 118 and 133 to 148 GeV hold 14, so b = 4.2 and P(12 or more | 4.2) = 0.00137.
"""
import csv
import math
import os

from _f6_01 import SIDES, WIN, hbar, tail

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

HERE = os.path.dirname(os.path.abspath(__file__))
EVENTS = os.path.join(HERE, "..", "..", "data", "F6", "cms-higgs4l", "extract", "events.csv")


def mass(r):
    e, px, py, pz = (sum(float(r[f"{q}{i}"]) for i in range(1, 5)) for q in ("E", "px", "py", "pz"))
    return math.sqrt(e * e - px * px - py * py - pz * pz)


with open(EVENTS, encoding="utf-8") as fh:
    ROWS = list(csv.DictReader(fh))
M = [mass(r) for r in ROWS]
assert len(M) == 278 and max(abs(m - float(r["M"])) for m, r in zip(M, ROWS)) < 0.01


def count(lo, hi):
    return sum(1 for m in M if lo <= m < hi)


BINS = [(64 + 3 * i, count(64 + 3 * i, 67 + 3 * i)) for i in range(41)]
NSB = count(*SIDES[0]) + count(*SIDES[1])
B = NSB * 9 / 30
assert sum(n for _, n in BINS) == 112 and count(124, 127) == 7 and count(*WIN) == 12 and NSB == 14
assert round(tail(12, B), 5) == 0.00137 and max(n for _, n in BINS) == 16

ALT = ("A histogram of events in bins of 3 GeV against the mass of four leptons rebuilt from their energies and "
       "momenta, from 64 to 187 GeV. A tall peak near 91 GeV reaches 16 events; above 100 GeV the bars hold "
       "0 to 4 events, except the bin from 124 to 127 GeV with 7 and the last bin with 6. The window from 121 to "
       "130 GeV and the two sidebands, from 103 to 118 GeV and from 133 to 148 GeV, are shaded. "
       "A note at the top right reads: window 12, sidebands 14, background 4.2, tail 0.00137.")


@figure("f6-01-lab-spectrum", size=(FULL, 2.4), aspect="auto", alt=ALT)
def labspec(c):
    f = ph.Frame(c, (64, 187), (0, 18), box=(0, 0, 5.0, 1.9))
    f.axes("m_{4\\ell}", "\\text{events per 3 GeV}", "GeV", "", xticks=[70, 90, 110, 130, 150, 170],
           yticks=[0, 5, 10, 15], grid=False, over=0.1)
    for lo, hi in SIDES:
        c.region([f(lo, 0), f(hi, 0), f(hi, 18), f(lo, 18)], color="ink", k=0.92)
    c.region([f(WIN[0], 0), f(WIN[1], 0), f(WIN[1], 18), f(WIN[0], 18)], color="accent", k=0.88)
    for x, n in BINS:
        hbar(c, f, x, x + 3, n, color="accent" if WIN[0] <= x < WIN[1] else "ink", k=0.55)
    c.text(f(150, 16.5), "window 12, sidebands 14", pos="right")
    c.text(f(150, 13.5), "background 4.2, tail 0.00137", pos="right")
