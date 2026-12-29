"""Q2, Chapter 12, fig:vwk-local. The local energy of the best Gaussian for hydrogen.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_12 import AL, ER, near  # noqa: E402


def local(r):
    return ER * (6 * AL - 4 * AL * AL * r * r - 2 / r)


def shell(r):
    return 4 * math.pi * r * r * (2 * AL / math.pi) ** 1.5 * math.exp(-2 * AL * r * r)


assert near(sum(local(r) * shell(r) for r in (0.005 * (i + 0.5) for i in range(2400))) * 0.005, -11.55, 0.01)
assert all(abs(local(r) + ER) < 9 for r in (0.7, 1, 1.46, 2, 2.5))
ALT = ("The local energy in electronvolts against the distance from 0 to 4 Bohr radii. The black curve comes up steeply from below minus 40 near the "
       "proton, crosses the red line at minus 13.6 near 0.8, has its top at minus 4.8 near 1.5, crosses the line again near 2.4 "
       "and falls below minus 40 before 4. A grey hill at the bottom shows where the electron is found, with its top at 1.3.")


@figure("q2-12-local", size=(FULL, 2.6), alt=ALT)
def energy(c):
    f = ph.Frame(c, (0, 4), (-40, 0), box=(0, 0, 8.4, 4.0))
    c.region([f(0, -40)] + [f(i / 50, -40 + 26 * shell(i / 50)) for i in range(201)] + [f(4, -40)], color="ink", k=0.85)
    f.axes("r/a_0", r"E_\mathrm{loc}", "", "eV", xticks=range(5), yticks=(-40, -30, -20, -10, 0), over=(0.25, 0.2))
    c.segment(f(0, -ER), f(4, -ER), color="accent", width=style.CURVE)
    rs = [0.3 + 0.01 * i for i in range(371)]
    c.path([f(r, local(r)) for r in rs if local(r) > -40], color="ink", width=style.CURVE)
    c.text(f(3.1, -ER), "the true level", pos="above", color="accent", gap=4)
    c.text(f(1.3, -36), "the density", pos="center")
