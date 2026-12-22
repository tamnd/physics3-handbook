"""S14, Chapter 3, fig:acc-exr-ramp. A ball rolled up a straight ramp for exr:acc-ramp-ball, not to scale.

The axis x points up the ramp from the start. The open arrow is the velocity at the start, v0 = 3.0 m/s up the ramp;
the thin solid arrow is the acceleration, 1.2 m/s^2 down the ramp (a = -1.2 m/s^2).
"""

import numpy as np

from _s14_03a import acc_arrow, open_arrow

from phb.figlib import figure, style
from phb.figlib import physics as ph

ALT = ("A long ramp that rises to the right, with a ball near its foot. An open arrow from the ball points up the "
       "ramp and is marked v0 = 3.0 m/s. A thin solid arrow from the ball points down the ramp and is marked "
       "a = -1.2 m/s². An axis x along the ramp points up the ramp.")


@figure("s14-03-exr-ramp", size=(4.6, 1.9), alt=ALT)
def ramp(c):
    s = ph.incline(c, foot=(0, 0), base=6.0, angle=14.0, label=None)
    p = s.at(1.4, 0.25)
    ph.ball(c, p, r=0.25, fill="accent", k=0.55)
    open_arrow(c, s.at(1.75, 0.25), s.at(3.6, 0.25), w=0.05, head=0.25)
    c.label(s.at(3.6, 0.25), r"v_0 = 3.0\,\mathrm{m/s}", pos="above left", color="accent", gap=6)
    acc_arrow(c, s.at(1.1, 0.25), s.at(0.25, 0.25))
    c.label(s.at(0.4, 0.3), r"a = -1.2\,\mathrm{m/s^2}", pos="above", gap=5)
    q0, q1 = s.at(1.4, -0.35), s.at(4.8, -0.35)
    c.path([q0, q1], color="ink", width=style.AXIS, arrow="->")
    c.label(q1, "x", pos="below right", gap=2)
    c.tick(q0, s.n)
    c.label(q0, "0", pos="below", size="footnotesize", gap=3, tick=True)
