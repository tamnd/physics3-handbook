"""S15, Chapter 1, fig:fan-launch-parts (sec:fan-launch-angle). A ball on level ground and its launch velocity v_0 at
the launch angle theta (drawn at 35 degrees, no numbers), with its components v_0x = v_0 cos theta across and v_0y =
v_0 sin theta up as dashed arrows (dashed of _s15_01a.py), dotted lines from the tip of v_0 to them, and the path that
follows, a parabola that leaves the ball along v_0, faint and dotted.
"""

import numpy as np

from _s15_01a import dashed, unit

from phb.figlib import figure, style
from phb.figlib import physics as ph

T = 35.0                       # the angle of the drawing
V = 2.2 * unit(T)              # the arrow of v_0, in the units of the drawing
P = np.array([0.0, 0.0])       # the centre of the ball
R_BALL = 0.09
RANGE = 4.0                    # where the faint path comes down

ALT = ("A ball rests on level ground at the left. A solid arrow marked v 0 leaves the ball up and to the right, at "
       "an angle marked theta above the ground. A dashed arrow along the ground, marked v 0 x equals v 0 cos theta, "
       "ends under the tip of the solid arrow. A dashed arrow straight up from the ball, marked v 0 y equals v 0 "
       "sin theta, ends level with the tip. Dotted lines join the tips. A faint dotted curve leaves the ball along "
       "the solid arrow, rises and comes down on the ground at the right.")


@figure("s15-01-launch-parts", size=(4.3, 1.75), alt=ALT)
def launch_parts(c):
    ph.ground(c, -0.45, RANGE + 0.2, -R_BALL)
    k = np.tan(np.radians(T)) / RANGE
    xs = np.linspace(0.0, RANGE, 121)
    c.path([(x, x * np.tan(np.radians(T)) - k * x * x) for x in xs], color="muted", width=style.CONSTR,
           dash="dotted")
    c.circle(tuple(P), R_BALL, color="ink", width=style.CTRL, fill="muted!30")
    tip = P + V
    t1, t2 = P + (V[0], 0.0), P + (0.0, V[1])
    dashed(c, P, t1, "accent")
    dashed(c, P, t2, "accent")
    c.path([tuple(t1), tuple(tip)], color="muted", width=style.CONSTR, dash="dotted")
    c.path([tuple(t2), tuple(tip)], color="muted", width=style.CONSTR, dash="dotted")
    c.arrow(tuple(P), tuple(tip), color="accent", width=style.CURVE)
    c.label(tuple(tip), "v_0", pos="above right", gap=2, color="accent")
    c.label((V[0] * 0.68, 0.0), r"v_{0x} = v_0\cos\theta", pos="above", gap=4, color="accent")
    c.label((0.0, V[1] * 0.6), r"v_{0y} = v_0\sin\theta", pos="left", gap=4, color="accent")
    c.angle(tuple(P), tuple(t1), tuple(tip), r"\theta", r=18)
