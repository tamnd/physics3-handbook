"""Q2, Chapter 2, fig:sst-well-states. The three bound states of an electron in a well of 0.5 nm and 10 eV, each at the
height of its energy, 0.961, 3.755 and 7.950 eV (ex:sst-well, asserted in _q2_02.py).
"""

import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_02 import Z10, radius, well  # noqa: E402

Z0 = radius(10, 0.5)
ALT = ("A well from minus 0.25 to 0.25 nanometres with walls 10 electronvolts high. Three waves stand in it at the "
       "heights 0.96, 3.76 and 7.95 electronvolts, with one, two and three bumps. Each has a tail outside the "
       "well. The tails of the lowest state are short, those of the highest reach about 0.3 nanometres out.")


@figure("q2-02-well-states", size=(WIDE, 2.9), alt=ALT)
def well_states(c):
    g = ph.Frame(c, (-0.75, 0.75), (0, 11), box=(0, 0, 7.4, 5.0))
    g.axes("x", "E", "nm", "eV", xticks=[-0.5, -0.25, 0, 0.25, 0.5], yticks=[0, 2, 4, 6, 8, 10], over=(0.2, 0.1))
    c.path([g(-0.75, 10), g(-0.25, 10), g(-0.25, 0), g(0.25, 0), g(0.25, 10), g(0.75, 10)], color="ink",
           width=style.CURVE)
    for n, z in enumerate(Z10, 1):
        e = 10 * (z / Z0) ** 2
        c.segment(g(-0.75, e), g(0.75, e), color="muted", width=style.CTRL, dash="dashed")
        g.curve(lambda x, n=n, e=e: e + 0.8 * well(n, Z0, 2 * x), n=300, color="accent")
        c.label(g(0.75, e), f"E_{n}", pos="right", size="footnotesize", gap=4)
