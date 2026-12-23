"""T1, Chapter 5, fig:htr-exr-oil. Three mugs that cool from 70 degrees C: open, with a lid, with a film of oil.

The model of _t1_05_lab: the open mug evaporates, the other two do not, and the oil lets through a little more heat than
the lid (h A = 0.285 against 0.28 W/K). They reach 50 degrees C after 25.1, 39.7 and 39.0 minutes (asserted). Dots every
three minutes with noise of 0.1 K from a fixed seed.
"""

import random

from _t1_05_lab import cool

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

RUNS = [("open", cool(70, 60, True)[0], "series2"), ("lid", cool(70, 60, False)[0], "series1"),
        ("oil", cool(70, 60, False, 0.285)[0], "series3")]


def reach(ts, goal: float = 50.0) -> float:
    i = next(i for i, t in enumerate(ts) if t < goal)
    return i - 1 + (ts[i - 1] - goal) / (ts[i - 1] - ts[i])


assert [round(reach(ts)) for _, ts, _ in RUNS] == [25, 40, 39]
ALT = ("Simulated readings of three mugs that start at 70 degrees Celsius, against the time from 0 to 60 "
       "minutes. The open mug falls fastest and passes 50 degrees after 25 minutes. The mug with the lid passes "
       "50 degrees after 40 minutes. The dots of the mug with the oil lie almost on those of the lid and pass 50 "
       "degrees after 39 minutes.")


@figure("t1-05-exr-oil", size=(WIDE, 2.5), alt=ALT)
def oil(c):
    f = ph.Frame(c, (0, 60), (30, 70), box=(0, 0, 3.2, 1.9))
    f.axes("t", "T", "min", r"^\circ\mathrm{C}", xticks=range(0, 61, 10), yticks=range(30, 71, 10), over=0.15)
    rng = random.Random(5)
    for name, ts, col in RUNS:
        for t in range(0 if name != "oil" else 1, 61, 3):
            f.point(t, ts[t] + rng.gauss(0, 0.1), color=col, r=1.8)
    for y, words, col in ((68.2, "with the lid", "series1"), (64.4, "with a film of oil", "series3"), (60.6, "open", "series2")):
        f.point(35, y, color=col, r=1.8)
        c.text(f(35, y), words, pos="right", gap=6, color=col)
