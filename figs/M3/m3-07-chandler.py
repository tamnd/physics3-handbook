"""M3, Chapter 7, fig:rgd-chandler. The wobble of the pole from the IERS series EOP 20 C04 (refs/iers-eop20c04.yaml,
data/M3/iers-eop, which fetch.py writes). (a) The path of the pole on the ground from 2008 to 2014, every fifth day,
x toward Greenwich and y toward 90 degrees west, in milliseconds of arc; the size of the loops shrinks from 2008 to
2013 and grows again, the beat of the free and the yearly circles. (b) The size of each circle in the motion from
1962 to 2026 against its period, both ways round (fetch.spectrum): the peaks at 433 days (Chandler) and at a year,
and nothing at the 303.6 days of Euler for a rigid Earth, (1 - H)/H sidereal days with H = 3.273795e-3
(refs/petit2010.yaml). The numbers of the text are asserted."""

import csv
import json
import math
import os

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "M3", "iers-eop", "extract")
with open(os.path.join(DATA, "pole_5day.csv")) as f:
    ROWS = [(float(r["year"]), float(r["x_mas"]), float(r["y_mas"])) for r in csv.DictReader(f)]
FIT = json.load(open(os.path.join(DATA, "fit.json")))
SP = FIT["spectrum"]
PER = np.array(SP["period_d"])
PRO, RET = np.array(SP["prograde_mas"]), np.array(SP["retrograde_mas"])
H = 3.273795e-3
EULER = (1 - H) / H * 86164.0905 / 86400
assert round((1 - H) / H, 1) == 304.5 and round(EULER, 1) == 303.6
assert 432 <= int(PER[np.argmax(PRO)]) <= 434 and 432 <= FIT["whole"]["period_d"] <= 435
for w in FIT["windows"].values():
    assert 432 <= w["period_d"] <= 435
assert int(PER[np.argmax(np.where(PER < 400, PRO, 0))]) == 365
assert PRO[PER == 304][0] < 3 and PRO[PER == 433][0] > 100 and np.max(RET) < 6
assert FIT["windows"]["2015-2026"]["free_mas"] < 0.4 * FIT["windows"]["2000-2014"]["free_mas"]
assert FIT["err_x_mas"]["2000"] < 0.1 and FIT["err_x_mas"]["2020"] < 0.1
assert round(1 / (1 / 365.25 - 1 / 433) / 365.25, 1) == 6.4
PATH = np.array([(x, y) for t, x, y in ROWS if 2008 <= t < 2015])
R = FIT["x_range_mas"]
assert R["2008"] > 400 and R["2013"] < 150
CX, CY = [round(float(v), -1) for v in (PATH[:, 0].mean(), PATH[:, 1].mean())]
assert np.max(np.abs(PATH - (CX, CY))) < 280
ALT = ("(a) The path of the pole on the ground from 2008 to 2014, a curve of nested loops about 400 milliseconds of "
       "arc across at the start, shrinking to about 150 in 2013 and growing again, with x across and y up. (b) A "
       "graph of the size of each circle in the motion of the pole, in milliseconds of arc, against its period from "
       "250 to 500 days. A tall peak of about 120 stands at 433 days and a peak of about 90 at 365 days. A dashed line "
       "at 304 days, Euler's period for a rigid Earth, meets no peak. A thin second line, the circles that go the "
       "other way round, stays near zero.")


@figure("m3-07-chandler", size=(FULL, 2.6), panels=2, share=False, ratios=(0.9, 1.25), alt=ALT)
def chandler(a, b):
    f = ph.Frame(a, (CX - 300, CX + 300), (CY - 300, CY + 300), box=(0, 0, 2.3, 2.3))
    f.axes("x", "y", "mas", "mas", xticks=[CX - 200, CX, CX + 200], yticks=[CY - 200, CY, CY + 200])
    f.curve((PATH[:, 0], PATH[:, 1]), color="accent", width=style.CTRL)
    f.point(*PATH[0], color="ink")
    # the years stand in the free corners above the loops, each joined to its point by a thin line
    a.path([f(*PATH[0]), f(CX - 230, CY + 225)], color="muted", width=style.CONSTR)
    a.label(f(CX - 230, CY + 225), "2008", pos="above", size="small", gap=1)
    f.point(*PATH[-1], color="ink")
    a.path([f(*PATH[-1]), f(CX + 230, CY + 225)], color="muted", width=style.CONSTR)
    a.label(f(CX + 230, CY + 225), "2015", pos="above", size="small", gap=1)
    a.caption = "the path of the pole, 2008 to 2014"

    g = ph.Frame(b, (250, 500), (0, 140), box=(0, 0, 3.4, 2.1))
    g.axes("P", "", "d", "", xticks=[250, 300, 350, 400, 450, 500], yticks=[0, 50, 100])
    b.label(g(250, 140) + (0, 0.25), r"\text{size (mas)}", pos="right", gap=4)
    g.curve((PER, RET), color="muted", width=style.CTRL)
    g.curve((PER, PRO), color="accent", width=style.CURVE)
    b.path([g(EULER, 0), g(EULER, 120)], color="ink", width=style.CTRL, dash="dashed")
    b.label(g(EULER, 120), r"\text{Euler, rigid}", pos="above", size="small", gap=2)
    i = int(np.argmax(PRO))
    b.label(g(PER[i], PRO[i]), r"433\ \mathrm{d}", pos="above right", size="small", gap=2)
    j = int(np.argmax(np.where(PER < 400, PRO, 0)))
    b.label(g(PER[j], PRO[j]), r"365\ \mathrm{d}", pos="above left", size="small", gap=2)
    b.path([g(268, 1), g(268, 13)], color="muted", width=style.CONSTR)
    b.label(g(258, 17), r"\text{the other way}", pos="above right", color="mutedtext", size="small", gap=1)
    b.caption = "the size of each period, 1962 to 2026"
