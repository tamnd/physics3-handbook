"""Q2, Chapter 10, fig:idp-falling. The pairs of falling helium atoms, from data/Q2/jeltes2007, with the curves of the paper.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_10 import np, rows  # noqa: E402

PAIRS = rows("Q2/jeltes2007/extract/pairs.csv")
FITS = {"4He": (0.031, 0.55, "accent"), "3He": (-0.059, 0.74, "ink")}  # contrast and width in mm
ALT = ("The ratio against the distance from 0 to 3 millimetres. The red dots of helium 4 lie near 1.03 at small distances and "
       "come down to 1 at about 1 millimetre. The black dots of helium 3 lie near 0.95 at small distances and "
       "come up to 1 at about 1.3 millimetres. A curve goes through each set.")


@figure("q2-10-falling", size=(FULL, 2.7), alt=ALT)
def falling(c):
    top = 3.0
    g = ph.Frame(c, (0, top), (0.92, 1.05), box=(0, 0, 8.4, 3.6))
    g.axes("d", r"\text{pairs}/\text{pairs by chance}", "mm", "", xticks=(0, 0.5, 1, 1.5, 2, 2.5, 3),
           yticks=(0.92, 0.94, 0.96, 0.98, 1, 1.02, 1.04), over=(0.15, 0.3))
    c.segment(g(0, 1), g(top, 1), color="muted", width=style.AXIS)
    for name, (eta, width, color) in FITS.items():
        mine = [(float(r["distance_mm"]), float(r["ratio"])) for r in PAIRS if r["isotope"] == name]
        mine = [r for r in mine if r[0] <= top]
        off = [y - 1 - eta * np.exp(-(x / width) ** 2) for x, y in mine]
        assert len(mine) > 20 and abs(sum(off) / len(off)) < 0.004 and max(map(abs, off)) < 0.025, (name, max(map(abs, off)))
        g.curve(lambda x, e=eta, w=width: 1 + e * np.exp(-(x / w) ** 2), color=color, width=style.CURVE)
        for x, y in mine:
            g.point(x, y, color=color, r=1.9)
    c.text(g(0.95, 1.025), "helium 4", pos="right", size="footnotesize", gap=6, color="accent")
    c.text(g(0.95, 0.965), "helium 3", pos="right", size="footnotesize", gap=6)
