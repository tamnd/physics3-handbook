"""Q2, Chapter 12, fig:vwk-bouncer. The first four states of a neutron over a mirror.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_12b import E0, Z0, ZEROS, bounce, height, near  # noqa: E402

E = [z * E0 for z in ZEROS[:4]]
MG = E0 / Z0
assert all(near(e, v, 0.006) for e, v in zip(E, (1.407, 2.460, 3.321, 4.083), strict=True))
ALT = ("The energy in peV against the height from 0 to 55 micrometres. A straight black line, the weight, rises from zero to 5.6. At 1.4, 2.5, 3.3 "
       "and 4.1 thin lines carry the densities of the first four states, with 1, 2, 3 and 4 humps. The last hump is the highest, and a tail reaches "
       "beyond the line. Red dots on the line at 13.6, 24.0, 32.4 and 39.8 micrometres mark the rule.")


@figure("q2-12-bouncer", size=(FULL, 3.2), alt=ALT)
def states(c):
    f = ph.Frame(c, (0, 55), (0, 5.5), box=(0, 0, 9.4, 5.2))
    f.axes(r"z\;(\mu\mathrm{m})", "E", "", "peV", xticks=range(0, 56, 10), yticks=range(6), over=(0.25, 0.2), grid=False)
    c.path([f(0, 0), f(5.4 / MG, 5.4)], color="ink", width=style.CURVE)
    for n, e in enumerate(E, 1):
        dens = bounce(n)
        end = height(n) + 13
        zs = [end * i / 200 for i in range(201)]
        c.region([f(z, e + 6.5 * dens(z)) for z in zs] + [f(end, e), f(0, e)], color="ink", k=0.85)
        c.path([f(z, e + 6.5 * dens(z)) for z in zs], color="ink", width=style.VECTOR)
        c.segment(f(0, e), f(end, e), color="ink", width=style.GRID)
        c.point(f(height(n), MG * height(n)), color="accent")
        c.label(f(end, e), f"n = {n}", pos="right", gap=3)
    c.label(f(48.5, 48.5 * MG), "mgz", pos="above left", gap=4)
