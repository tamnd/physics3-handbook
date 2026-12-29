"""Q2, Chapter 12, fig:vwk-helium-energy. The mean energy of helium against the charge of the guess.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_12 import HE, helium, near  # noqa: E402

BEST = 27 / 16
assert near(helium(BEST)[0], 77.5, 0.05) and near(helium(BEST)[1], -183.7, 0.05) and near(helium(BEST)[2], 28.7, 0.05)
ALT = ("Picture a: three energies against zeta from 0 to 2.5. The motion rises as a parabola to 170 electronvolts, the repulsion rises as a line to 43, the "
       "attraction falls as a line to minus 272. The red sum has a low point near minus 77. Picture b: the sum between zeta equal "
       "to 1.4 and 2.0. Its lowest point is minus 77.5 at 1.69. At 2 it is minus 74.8. A red line at minus 79.0 lies below it.")


@figure("q2-12-helium-energy", size=(FULL, 2.8), panels=2, share=False, alt=ALT)
def energy(a, b):
    f = ph.Frame(a, (0, 2.5), (-300, 200), box=(0, 0, 3.9, 3.6))
    f.axes(r"\zeta", "E", "", "eV", xticks=(0, 1, 2), yticks=(-300, -200, -100, 0, 100, 200), over=(0.2, 0.2))
    for k, name, at, pos in ((0, "motion", 1.9, "above left"), (1, "attraction", 1.6, "below left"), (2, "repulsion", 2.1, "below")):
        a.path(f.fn(lambda z: helium(z)[k]), color="ink", width=style.VECTOR)  # noqa: B023
        a.text(f(at, helium(at)[k]), name, pos=pos, gap=3)
    a.curve(f.fn(lambda z: sum(helium(z))))
    a.text(f(0.5, sum(helium(0.5))), "sum", pos="below left", color="accent", gap=3)
    g = ph.Frame(b, (1.4, 2.0), (-80, -74), box=(0, 0, 3.9, 3.6))
    g.axes(r"\zeta", r"\langle E\rangle", "", "eV", xticks=(1.4, 1.6, 1.8, 2.0), yticks=range(-80, -73), over=(0.25, 0.2))
    b.segment(g(1.4, HE), g(2.0, HE), color="accent", width=style.CURVE)
    b.segment(g(2, -80), g(2, -74), color="ink", width=style.CTRL, dash="dashed")
    zs = [1.4 + 0.6 * i / 100 for i in range(101)]
    b.path([g(z, sum(helium(z))) for z in zs if sum(helium(z)) < -74], color="ink", width=style.CURVE)
    b.point(g(BEST, sum(helium(BEST))), color="ink")
    b.text(g(1.6, HE), "measured", pos="below", color="accent", gap=4)
    a.caption, b.caption = "three parts", "near the lowest point"
