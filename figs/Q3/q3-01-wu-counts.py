"""Q3, Chapter 1, fig:sym-wu-counts. The rate of the electrons above the crystal against the time after the cooling, for the two directions
of the field. Data: data/Q3/wu1957.
"""

import os

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "../../data/Q3/wu1957/extract/rates.csv")) as fh:
    ROWS = [r.strip().split(",") for r in fh if not r.startswith(("#", "field"))]
DATA = {s: [(float(t), float(r)) for f, t, r in ROWS if f == s] for s in ("up", "down")}
assert abs((DATA["down"][0][1] - DATA["up"][0][1]) / 2 - 0.183) < 1e-9
assert all(abs(r - 1) < 0.04 for s in DATA for t, r in DATA[s] if t > 7)
ALT = ("Rate of the electrons, from 0.7 to 1.3, against the time from 0 to 18 minutes. Dark squares start at 1.18 and fall to 1 within about seven minutes. Red "
       "circles start at 0.82 and rise to 1 in the same time. After this both rows of points lie near a dashed line at 1.")


@figure("q3-01-wu-counts", size=(0.9 * FULL, 2.7), alt=ALT)
def counts(c):
    f = ph.Frame(c, (0, 18), (0.7, 1.3), box=(0, 0, 8, 4.2))
    f.axes("t", "", "min", "", xticks=range(0, 19, 3), yticks=[0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3], over=(0.25, 0.2))
    c.text(f(0, 1.3), "rate divided by the warm rate", pos="above right", gap=5)
    c.segment(f(0, 1), f(18, 1), color="muted", width=style.CTRL, dash="dashed")
    for t, r in DATA["up"]:
        c.point(f(t, r), color="accent", r=2.4)
    for t, r in DATA["down"]:
        x, y = f(t, r)
        c.region([(x - 0.075, y - 0.075), (x + 0.075, y - 0.075), (x + 0.075, y + 0.075), (x - 0.075, y + 0.075)], color="ink", k=0, edge="ink")
    c.text(f(3.6, 1.2), "spins away from the counter", pos="right", size="footnotesize", gap=2)
    c.text(f(3.6, 0.8), "spins towards the counter", pos="right", color="accent", size="footnotesize", gap=2)
