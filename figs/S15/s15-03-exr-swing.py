"""S15, Chapter 3, fig:kpe-exr-swing (exr:kpe-swing). The swing of Mai, one unit of the drawing for each metre (SW_*
of _s15_03c.py): a beam hatched above, the rope of 2.5 m at 40 degrees to the vertical with Mai as a small body (a
filled ball on a seat) at the start, and the rope hanging straight down (dashed grey) to a dashed outline of Mai on her
seat at the lowest point. A dashed arc shows the path of the centre of the ball, broken where the outline is, and an
arc at the top marks the 40 degrees. The rise h and the bars are left for the reader.
"""

import math

from _s15_03c import SW_L, SW_T

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (SW_L, SW_T) == (2.5, 40.0)

ALT = ("A swing hangs from a beam. A dashed rope 2.5 m long hangs straight down to a dashed outline of the "
       "child on a seat at the lowest point. A second, solid rope makes an angle of 40 degrees with the vertical and holds a child, drawn as a "
       "ball on a seat, pulled back to the left and higher than the lowest point. A dashed arc joins the two places.")

P = (0.0, SW_L)


def seat(c, q, **kw):
    c.path([(q[0] - 0.18, q[1]), (q[0] + 0.18, q[1])], width=3.0, **kw)


@figure("s15-03-exr-swing", size=(4.0, 3.0), alt=ALT)
def swing(c):
    ph.ceiling(c, -2.3, 1.2, SW_L)
    t = math.radians(SW_T)
    start = (-SW_L * math.sin(t), SW_L - SW_L * math.cos(t))
    r = 0.15
    c.path([P, (0.0, r)], color="muted", width=style.CTRL, dash="dashed")
    seat(c, (0.0, -r - 0.02), color="muted")
    c.circle((0.0, 0.0), r, color="muted", width=style.CONSTR, dash="dashed")
    gap = math.degrees(r / SW_L) + 0.5
    for lo, hi in ((gap, SW_T), (-SW_T, -gap)):
        a = [(-SW_L * math.sin(math.radians(x)), SW_L - SW_L * math.cos(math.radians(x)))
             for x in [lo + (hi - lo) * i / 60 for i in range(61)]]
        c.path(a, color="muted", width=style.CONSTR, dash="dashed")
    u = ((P[0] - start[0]) / SW_L, (P[1] - start[1]) / SW_L)
    c.path([P, (start[0] + r * u[0], start[1] + r * u[1])], color="ink", width=style.CURVE)
    seat(c, (start[0], start[1] - r - 0.02), color="ink")
    ph.ball(c, start, r=r, fill="muted", k=0.7)
    c.arc(P, 0.7, 270 - SW_T, 270, color="ink", width=style.CONSTR)
    c.label((P[0] + 0.95 * math.cos(math.radians(270 - SW_T / 2)), P[1] + 0.95 * math.sin(math.radians(270 - SW_T / 2))),
            r"40^\circ", pos="center")
    mid = ((P[0] + start[0]) / 2, (P[1] + start[1]) / 2)
    c.label(mid, r"2.5\,\mathrm{m}", pos="left", gap=6)
