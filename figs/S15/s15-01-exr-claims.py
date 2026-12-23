"""S15, Chapter 1, fig:fan-exr-claims (exr:fan-claims). The free-body diagram of a student for claim (b): a box on a
slope of 25 degrees that rises to the right (CL_* of _s15_01c.py), its weight as a solid arrow down from its middle,
and the two components of the weight as dashed arrows of the right lengths, along the slope (0.42 F_g) and into the
slope (0.91 F_g). The student has swapped the names: the arrow along the slope is marked F_g cos(theta) and the arrow
into the slope F_g sin(theta). The reader finds the mistake.
"""

import numpy as np

from _s15_01c import CL_T, cosd, sind

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert CL_T == 25.0

ALT = ("A slope rises to the right at an angle marked 25 degrees, with a box on it. A solid arrow points straight down "
       "from the middle of the box, marked F g. Two dashed arrows start at the same point. A short one points down "
       "along the slope and is marked F g cos theta. A longer one points into the slope and is marked F g sin theta. "
       "Dotted lines join their tips to the tip of the weight.")

FG = 0.8                       # the length of the weight arrow


@figure("s15-01-exr-claims", size=(3.4, 2.0), alt=ALT)
def claims(c):
    s = ph.incline(c, (0.0, 0.0), base=3.2, angle=CL_T, label=r"25^\circ")
    b = ph.block_on(c, s, 2.45, w=0.6, h=0.4)
    p = b.center
    w = np.array([0.0, -FG])
    tip = ph.force(c, p, w, kind="weight")
    c.label(tuple(tip), "F_g", pos="below", gap=3, color="series1")
    a = float(w @ s.u) * s.u                  # along the slope, down it: F_g sin(theta)
    n = float(w @ s.n) * s.n                  # into the slope: F_g cos(theta)
    assert abs(np.linalg.norm(a) - FG * sind(CL_T)) < 1e-9 and abs(np.linalg.norm(n) - FG * cosd(CL_T)) < 1e-9
    c.arrow(tuple(p), tuple(p + a), color="series1", width=style.VECTOR, dash="dashed")
    c.arrow(tuple(p), tuple(p + n), color="series1", width=style.VECTOR, dash="dashed")
    c.label(tuple(p + a), r"F_g\cos\theta", pos="left", gap=3, color="series1")
    c.label(tuple(p + n), r"F_g\sin\theta", pos="right", gap=3, color="series1")
    c.path([tuple(p + a), tuple(tip)], color="muted", width=style.CONSTR, dash="dotted")
    c.path([tuple(p + n), tuple(tip)], color="muted", width=style.CONSTR, dash="dotted")
