"""Q2, Chapter 4, fig:qho-ground. The state of lowest energy, psi_0 (solid) and its density (dashed), in units of
x_0.
"""

import os
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_04 import state  # noqa: E402

assert (f"{state(0, 0):.2f}", f"{state(0, 0) ** 2:.2f}") == ("0.75", "0.56")
assert (f"{state(0, 1) / state(0, 0):.2f}", f"{(state(0, 2) / state(0, 0)) ** 2:.3f}") == ("0.61", "0.018")
ALT = ("Two smooth hills around x = 0, for x from minus 3.5 to 3.5 lengths x 0. The solid one, the wave function, "
       "is 0.75 high in the middle and wider. The dashed one, the density, is 0.56 high and narrower. Dotted "
       "upright lines stand at minus 1 and 1, where the solid curve changes the way it bends. Both hills are close "
       "to zero at 3.")


@figure("q2-04-ground", size=(WIDE, 2.2), alt=ALT)
def ground(c):
    g = ph.Frame(c, (-3.5, 3.5), (0, 0.8), box=(0, 0, 8.0, 3.2))
    g.axes("x/x_0", "", "", "", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[0, 0.2, 0.4, 0.6], over=(0.15, 0.15))
    for x in (-1, 1):
        c.segment(g(x, 0), g(x, state(0, x)), color="muted", width=style.CTRL, dash="dotted")
    g.curve(lambda x: state(0, x) ** 2, n=200, color="ink", dash="dashed")
    g.curve(lambda x: state(0, x), n=200, color="accent")
