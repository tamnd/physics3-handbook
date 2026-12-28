"""Q2, Chapter 7, exr:agm-mixed-lines. The lines of CO, HCN and CS between 40 and 360 GHz.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_07 import CO, OTHERS  # noqa: E402

LINES = sorted(f"{f / 1000:.2f}" for fam in (CO, OTHERS["HCN"], OTHERS["CS"]) for _, f in fam if f < 360000)
LINES = sorted(LINES, key=float)
assert len(LINES) == 14
HIGH, SIDE = ("115.27", "195.95", "244.94", "345.80"), {"88.63": "above left", "97.98": "above", "342.88": "left", "354.51": "right"}
ALT = ("A line with the frequency from 40 to 360 gigahertz. Fourteen red lines stand at 48.99, 88.63, 97.98, 115.27, 146.97, "
       "177.26, 195.95, 230.54, 244.94, 265.89, 293.91, 342.88, 345.80 and 354.51.")


@figure("q2-07-ex-lines", size=(FULL, 1.6), alt=ALT)
def lines(c):
    k = 9.2 / 320

    def at(f):
        return k * (f - 40)

    c.arrow((0, 0), (9.8, 0), color="ink", width=style.AXIS)
    for f in range(50, 351, 50):
        c.tick((at(f), 0), (0, 1))
        c.label((at(f), 0), str(f), pos="below", size="footnotesize", gap=3, tick=True)
    c.label((9.8, 0), r"\nu\ (\mathrm{GHz})", pos="below", size="footnotesize", gap=3)
    for s in LINES:
        x, y = at(float(s)), 1.75 if s in HIGH else 1.15
        c.segment((x, 0), (x, y), color="accent", width=style.VECTOR)
        c.label((x, y), s, pos=SIDE.get(s, "above"), size="footnotesize", gap=2)
