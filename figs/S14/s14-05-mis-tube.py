"""S14, Chapter 5, fig:tdm-mis-tube. A ball that runs through a curved tube on a flat table, seen from above (after
the tube problem of McCloskey, Caramazza and Green 1980).

The tube is a quarter circle of radius 1 about the origin, from (-1, 0) to its exit at (0, 1), with walls 0.09 on each
side of its middle line. The ball goes in at (-1, 0) moving up and leaves at (0, 1) moving to the right. (a) The wrong
idea: the dashed path keeps the curve of the tube after the exit. (b) What happens: the dashed path is the straight
line in the direction of the velocity at the exit (open arrow), because nothing pushes the ball sideways after it
leaves the tube (friction and air are left out).
"""

import math

from _s14_02a import open_arrow

from phb.figlib import figure, style
from phb.figlib import physics as ph

RT = 1.0          # the radius of the middle line of the tube
WT = 0.09         # the half width of the tube
RB = 0.06         # the radius of the ball

ALT = ("Two drawings seen from above, each with a tube bent in a quarter circle. The tube starts at the lower "
       "left, goes up and turns to the right, and ends at the top, where a ball has just left it. (a) The wrong "
       "idea: a dashed path keeps curving after the end of the tube and bends down to the right. (b) What "
       "happens: a dashed path goes on in a straight line to the right, and an open arrow at the end of the tube "
       "points along it.")


def arc(r, a0, a1, n=60):
    return [(r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), r * math.sin(math.radians(a0 + (a1 - a0) * k / n)))
            for k in range(n + 1)]


def tube(c):
    inner, outer = arc(RT - WT, 180, 90), arc(RT + WT, 180, 90)
    c.polygon(inner + outer[::-1], fill="muted!25", color=None)
    c.path(inner, color="ink", width=1.4)
    c.path(outer, color="ink", width=1.4)
    c.path([inner[0], outer[0]], color="ink", width=style.CONSTR)
    c.path([inner[-1], outer[-1]], color="ink", width=style.CONSTR)
    # the ball comes in at the lower end, moving up
    c.path([(-RT, -0.35), (-RT, -0.05)], color="ink", width=style.CTRL, arrow="->")
    c.text((-RT, -0.35), "tube", pos="right", gap=8)


@figure("s14-05-mis-tube", size=(4.4, 2.3), panels=2, alt=ALT)
def mis_tube(a, b):
    tube(a)
    a.path(arc(RT, 90, 25), color="accent", width=style.CTRL, dash="dashed")
    ph.ball(a, (0.25, RT - 0.03), r=RB, fill="accent", k=0.4)
    tube(b)
    b.path([(0.0, RT), (1.3, RT)], color="accent", width=style.CTRL, dash="dashed")
    ph.ball(b, (0.25, RT), r=RB, fill="accent", k=0.4)
    open_arrow(b, (0.4, RT + 0.2), (0.95, RT + 0.2), color="ink", w=0.035, head=0.14)
    b.label((0.95, RT + 0.2), r"\mathbf{v}", pos="right", gap=3)
