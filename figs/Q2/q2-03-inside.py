"""Q2, Chapter 3, fig:tnl-inside. The density of the electron of fig:tnl-double at the energy of the peak and at
0.050 eV, with |A|^2 = 1. In panel b the density between the barriers is far below that of the beam.
"""

import os
import sys

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_03 import Walls  # noqa: E402

PAIR = [(0.3, 3.0), (0.0, 5.0), (0.3, 3.0)]
ON, OFF = (Walls(e, PAIR, mass=0.067) for e in (0.0885987, 0.05))
TOP, SIDE = max(ON.density(3 + 0.05 * i) for i in range(101)), max(OFF.density(3 + 0.05 * i) for i in range(101))
assert f"{TOP:.0f} {SIDE:.2f}" == "46 0.08"
ALT = ("Two panels over x from minus 10 to 21 nanometres, each with two grey strips, the barriers. Panel a, on a "
       "scale up to 50: a high hump of 46 fills the gap between the barriers, and outside them the density is a low "
       "level line at 1. Panel b, on a scale up to 4: on the left the density swings between 0 and 4. Inside the "
       "first barrier it falls to almost nothing, and it stays there.")


@figure("q2-03-inside", size=(FULL, 2.3), panels=2, alt=ALT)
def inside(a, b):
    for c, w, top, ticks in ((a, ON, 50, [0, 10, 20, 30, 40, 50]), (b, OFF, 4.2, [0, 1, 2, 3, 4])):
        g = ph.Frame(c, (-10, 21), (0, top), box=(0, 0, 4.7, 3.4))
        for x in (0, 8):
            c.region([g(x, 0), g(x + 3, 0), g(x + 3, top), g(x, top)], color="muted", k=0.7)
        g.axes("x", r"|\psi|^2", "nm", "", xticks=[-10, 0, 10, 20], yticks=ticks, over=(0.12, 0.1))
        g.curve(w.density, n=900, color="accent")
    a.caption, b.caption = r"$0.0886\,\mathrm{eV}$", r"$0.050\,\mathrm{eV}$"
