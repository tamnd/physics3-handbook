"""Q2, Chapter 3, fig:tnl-under. The density of an electron of 1.0 eV at a step of 2.0 eV, with |A|^2 = 1. At the step
it is 4E/U_0 = 2, and it falls to 1/e of this over 1/(2 kappa) = 0.098 nm.
"""

import math
import os
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_03 import ONE, Walls  # noqa: E402

W = Walls(1.0, right=2.0)
D = 1 / (2 * ONE)
assert (f"{W.density(0):.3f}", f"{W.r:.4f}", f"{D:.3f}") == ("2.000", "1.0000", "0.098")
ALT = ("The density over x from minus 1.5 to 0.6 nanometres. On the left it swings between 0 and 4. At the step, "
       "x = 0, it has just started down and is at 2. To the right, on a grey ground, it falls towards zero within "
       "about 0.3 nanometres. A dotted line marks the place where it has fallen by the factor e, at 0.098.")


@figure("q2-03-under", size=(WIDE, 2.4), alt=ALT)
def under(c):
    g = ph.Frame(c, (-1.5, 0.6), (0, 4.3), box=(0, 0, 8.4, 3.7))
    c.region([g(0, 0), g(0.6, 0), g(0.6, 4.3), g(0, 4.3)], color="muted", k=0.8)
    g.axes("x", r"|\psi|^2", "nm", "", xticks=[-1.5, -1, -0.5, 0, 0.5], yticks=[0, 1, 2, 3, 4], over=(0.1, 0.1))
    c.segment(g(D, 0), g(D, 2 / math.e), color="ink", width=style.CTRL, dash="dotted")
    g.curve(W.density, n=700, color="accent")
    c.label(g(D, 2 / math.e), r"1/(2\kappa)", pos="above right", size="footnotesize", gap=4)
