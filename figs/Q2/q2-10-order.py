"""Q2, Chapter 10, fig:idp-order. Three outer levels from sodium to vanadium in the mean field.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_10m import LEVELS  # noqa: E402

Z = range(11, 24)
E = {k: dict(zip(Z, v)) for k, v in LEVELS.items()}
assert E["3d"][19] > E["4s"][19] and E["3d"][20] < E["4s"][20] and max(E["3d"][z] for z in Z if z < 19) < -1.5
ALT = ("Energies on a logarithmic scale, from minus 1 to minus 60 electronvolts, against the atomic number from 11 to 23. The level "
       "3p falls steadily and steeply. The level 4s falls slowly from minus 2 to minus 7. The level 3d, in red, stays flat "
       "at minus 1.5 up to 18, reaches minus 1.8 at potassium, falls to minus 5.7 at calcium, where it passes 4s, and "
       "to minus 9.8 at 23.")


@figure("q2-10-order", size=(FULL, 2.9), alt=ALT)
def order(c):
    marks = (1, 2, 5, 10, 20, 50)
    g = ph.Frame(c, (11, 23), (-math.log10(60), 0), box=(0, 0, 8.6, 4.2))
    g.axes("Z", "E", "", "eV", xticks=range(11, 24, 2), yticks=[-math.log10(m) for m in marks],
           yticklabels=[f"-{m}" for m in marks], over=(0.2, 0.35))
    for z, s in ((19, "K"), (20, "Ca")):
        c.segment(g(z, -math.log10(60)), g(z, 0), color="muted", width=style.CTRL, dash="dashed")
        c.text(g(z, 0), s, pos="above", gap=2)
    for k, color in (("3p", "muted"), ("4s", "ink"), ("3d", "accent")):
        pts = [(z, -math.log10(-e)) for z, e in E[k].items()]
        c.path([g(*p) for p in pts], color=color, width=style.CURVE)
        for p in pts:
            g.point(*p, color=color, r=2.0)
        c.text(g(*pts[-1]), k, pos="above right" if k == "3p" else "right", color=color, gap=4 if k == "3p" else 6)
