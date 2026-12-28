"""Q2, Chapter 3, fig:tnl-ex-stripes. The density of a beam in front of an edge at x = 0 (exr:tnl-stripes): amplitudes
1.0 and 0.4, wavelength 1.0 nm, highest at the edge.
"""

import math

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

ALT = ("The density in millions for each metre over x from minus 2 to 0 nanometres, on a grid. It swings regularly "
       "between 0.36 and 1.96. The tops are at minus 2, minus 1.5, minus 1, minus 0.5 and 0.")


@figure("q2-03-ex-stripes", size=(WIDE, 2.2), alt=ALT)
def ex_stripes(c):
    g = ph.Frame(c, (-2, 0), (0, 2.2), box=(0, 0, 8.6, 3.3))
    g.axes("x", r"|\psi|^2", "nm", r"10^6\,m^{-1}", xticks=[-2, -1.5, -1, -0.5, 0], yticks=[0, 0.4, 0.8, 1.2, 1.6, 2],
           over=(0.08, 0.1))
    g.curve(lambda x: 1.16 + 0.8 * math.cos(4 * math.pi * x), n=401, color="accent")
