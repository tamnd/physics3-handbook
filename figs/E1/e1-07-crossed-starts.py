"""E1, Chapter 7, fig:mag-crossed-starts. Four paths of a proton in crossed fields, from sims/E1/cyclotron.

E = 1e5 V/m along y (up), B = 1 T along z (out of the page), so E/B = 1e5 m/s. The proton starts at the origin with
the velocity v0 along x, equal to 0, 1/2, 1 and -1 times E/B, and the Boris push follows it for three periods
T = 2 pi m/(qB) = 65.59 ns. Every path drifts at E/B along x; its height is 2 m |v0 - E/B|/(qB): 2.088 mm (the
cycloid), 1.044 mm, 0 (the straight line of the velocity selector) and 4.176 mm (loops). All the paths come back to
y = 0 together after each period, at x = (E/B) T = 6.559 mm. The figure reads sims/E1/cyclotron/out.
"""

import json
import os

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "sims", "E1", "cyclotron", "out")
with open(os.path.join(OUT, "summary.json"), encoding="utf-8") as fh:
    RUN = json.load(fh)
TAB = ph.read_table(os.path.join(OUT, "crossed.csv"))
KEYS = (-1.0, 0.0, 0.5, 1.0)
PATHS = {k: (1e3 * TAB["x"][TAB["v0_over_drift"] == k], 1e3 * TAB["y"][TAB["v0_over_drift"] == k]) for k in KEYS}
HEIGHT = {c["v0_over_drift"]: 1e3 * c["height"] for c in RUN["crossed"]}
STEP = 1e3 * RUN["drift_exact"] * RUN["period_exact"]          # mm, the drift in one period

# the numbers of the text
assert round(HEIGHT[0.0], 3) == 2.088 and round(HEIGHT[0.5], 3) == 1.044 and round(HEIGHT[-1.0], 3) == 4.176
assert HEIGHT[1.0] < 1e-12 and round(STEP, 3) == 6.559
for k in KEYS:
    assert abs(PATHS[k][1].max() - HEIGHT[k]) < 1e-3 * max(HEIGHT[k], 1e-3)

ALT = ("A graph of the height y in millimetres against the distance x in millimetres, from 0 to about 20, with E up "
       "and B out of the page. Four paths start at the origin. A path with loops rises to about 4.2, a cycloid with "
       "sharp points on the axis rises to about 2.1, a path of low smooth arches rises to about 1.0, and a straight "
       "line runs along the axis. All four paths meet on the axis at about 6.6, 13.1 and 19.7 millimetres.")

STYLE = {-1.0: ("accent", style.CURVE, None), 0.0: ("ink", style.CURVE, None),
         0.5: ("muted", style.CURVE, None), 1.0: ("ink", style.VECTOR, "dashed")}
TEXT = {-1.0: (r"$v_0 = -E/B$", 3.0, 4.45), 0.0: (r"$v_0 = 0$", 9.85, 2.35),
        0.5: (r"$v_0 = E/2B$", 16.4, 1.08), 1.0: (r"$v_0 = E/B$", 9.85, 0.05)}


@figure("e1-07-crossed-starts", size=(FULL * 0.9, 2.2), alt=ALT)
def crossed_starts(c):
    f = ph.Frame(c, (-1.0, 21.0), (-0.3, 5.0), box=(0, 0, 4.6, 1.9))
    f.axes("x", "y", xunit="mm", yunit="mm", xticks=[0, 5, 10, 15, 20], yticks=[0, 1, 2, 3, 4], grid=True)
    for k in KEYS:
        color, width, dash = STYLE[k]
        x, y = PATHS[k]
        kw = {"dash": dash} if dash else {}
        c.path(f.pts(x, y), color=color, width=width, **kw)
        label, lx, ly = TEXT[k]
        c.text(f(lx, ly), label, pos="above", size="footnotesize",
               color=color if k != 1.0 else "ink")
    for n in (1, 2, 3):
        c.point(f(n * STEP, 0.0), r=1.8)
    c.point(f(0.0, 0.0), r=1.8)
