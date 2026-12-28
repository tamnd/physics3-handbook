"""Q2, Chapter 3, fig:tnl-step-energy. R at a step up (solid) and at a step down (dashed) of the height U_0, against the
energy E of the incoming particle, counted from the potential on its own side. The dots are the numbers of the text:
1.5 eV at a step up of 1.0 eV, and 1.0 eV and 0.1 eV at a drop of 10 eV.
"""

import os
import sys

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_03 import Walls  # noqa: E402

ALT = ("The reflection probability R from 0 to 1 against E over U 0 from 0 to 3. The solid curve, for a step up, "
       "is 1 up to E over U 0 = 1. Then it falls steeply, to 0.07 at 1.5 and to 0.01 at 3. The dashed curve, for a "
       "step down, starts at 1 at zero energy and falls in the same way, one unit farther to the left.")


@figure("q2-03-step-energy", size=(WIDE, 2.4), alt=ALT)
def step_energy(c):
    g = ph.Frame(c, (0, 3), (0, 1.08), box=(0, 0, 8.0, 3.7))
    g.axes("E/U_0", "R", "", "", xticks=[0, 0.5, 1, 1.5, 2, 2.5, 3], yticks=[0, 0.2, 0.4, 0.6, 0.8, 1],
           over=(0.12, 0.05))
    xs = [3 * (i / 600) ** 2 or 1e-9 for i in range(601)]
    g.curve((xs, [Walls(x, right=-1).r for x in xs]), color="ink", dash="dashed")
    up = [1 + 2 * (i / 400) ** 2 for i in range(1, 401)]
    g.curve(([0, 1, *up], [1, 1] + [Walls(x, right=1).r for x in up]), color="accent")
    c.point(g(1.5, Walls(1.5, right=1).r), color="accent", r=2.6)
    for x in (0.01, 0.1):
        c.point(g(x, Walls(x, right=-1).r), color="ink", r=2.6)
