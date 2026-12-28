"""Q2, Chapter 3, fig:tnl-step-density. The density of the state of ex:tnl-step around the step, with |A|^2 = 1."""

import os
import sys

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_03 import STEP  # noqa: E402

LOW, HIGH = (1 - STEP.back.real) ** 2, (1 + STEP.back.real) ** 2
assert f"{LOW:.2f} {HIGH:.2f}" == "0.54 1.61"
ALT = ("The density over x from minus 2 to 1.5 nanometres. On the left it swings between 0.54 and 1.61, once in "
       "half a nanometre. At the step, x = 0, it is at its highest value. To the right of the step, on a grey "
       "ground, it keeps this value as a level line.")


@figure("q2-03-step-density", size=(WIDE, 2.2), alt=ALT)
def step_density(c):
    g = ph.Frame(c, (-2, 1.5), (0, 2), box=(0, 0, 8.6, 3.2))
    c.region([g(0, 0), g(1.5, 0), g(1.5, 2), g(0, 2)], color="muted", k=0.8)
    g.axes("x", r"|\psi|^2", "nm", "", xticks=[-2, -1.5, -1, -0.5, 0, 0.5, 1, 1.5], yticks=[0, 0.5, 1, 1.5, 2],
           over=(0.12, 0.1))
    g.curve(STEP.density, n=600, color="accent")
