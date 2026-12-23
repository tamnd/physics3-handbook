"""S15, Chapter 1, fig:fan-predict (index.md). The predict of the chapter: one pull drawn twice from one point, at 30
degrees above the snow (PULL_T of _s15_01a.py) and laid flat along it as a dashed grey line of the same length, with
a tick at half of that length. No dotted line drops from the tip, so the figure does not give the answer.
"""

import numpy as np

from _s15_01a import PULL_T, unit

from phb.figlib import figure, style
from phb.figlib import physics as ph

L = 2.6                       # length of the pull, in units of the drawing
P = np.array([0.0, 0.0])

ALT = ("A solid arrow, marked pull, starts at a point and rises to the right at an angle marked 30 degrees. From the "
       "same point a dashed grey line of the same length runs flat to the right, marked the pull laid flat at its "
       "end. A short tick crosses the dashed line at its middle, marked half of the pull.")


@figure("s15-01-predict", size=(3.15, 1.6), alt=ALT)
def predict(c):
    end = (L, 0.0)
    c.path([tuple(P), end], color="muted", width=style.VECTOR, dash="dashed")
    c.path([(L / 2, -0.07), (L / 2, 0.07)], color="muted", width=style.VECTOR)
    c.text((L / 2, -0.07), "half of the pull", pos="below", gap=3)
    c.text(end, "the pull laid flat", pos="above left", gap=4)
    tip = ph.force(c, P, L * unit(PULL_T), kind="tension")
    c.text(tuple(tip), "pull", pos="right", gap=3)
    c.angle(tuple(P), end, tuple(tip), r"30^\circ", r=26)
