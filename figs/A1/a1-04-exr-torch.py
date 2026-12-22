"""A1, Chapter 4, fig:tel-exr-torch (exr:tel-torch). A torch sends its light into a cone of half angle alpha; at the
distance r the light falls on a cap of the sphere of radius r about the torch.

The solid angle of the cone is 2 pi (1 - cos alpha), so the flux on the cap is P/(2 pi r^2 (1 - cos alpha)), against
P/(4 pi r^2) for a lamp that shines the same power the same way in all directions. The program checks the numbers of
the solution: alpha = 10 degrees, P = 1.0 W and r = 2.0 m give 2.6 W/m^2, 132 times the flux of the lamp.
"""

import math

from phb.figlib import HALF, figure, style
from phb.figlib import physics as ph

ALPHA, P, R = 10.0, 1.0, 2.0
CAP = 2 * math.pi * R ** 2 * (1 - math.cos(math.radians(ALPHA)))
assert round(P / CAP, 1) == 2.6 and round((P / CAP) / (P / (4 * math.pi * R ** 2))) == 132

ALT = ("A torch on the left sends a cone of light to the right, of half angle alpha about its axis. An arc of a "
       "circle of radius r about the torch crosses the cone: the light falls on a cap of the sphere of radius r. "
       "Half the cone is drawn on each side of the dashed axis.")

A_DRAW = 18.0                 # degrees, the half angle as drawn, larger than in the problem to be seen


@figure("a1-04-exr-torch", size=(HALF, 1.8), alt=ALT)
def torch(c):
    a = math.radians(A_DRAW)
    rr = 3.0
    c.rounded_rect(-0.75, -0.13, -0.05, 0.13, 0.04, color="ink", width=style.VECTOR)
    c.polygon([(-0.05, -0.13), (0.0, -0.2), (0.0, 0.2), (-0.05, 0.13)], color="ink", width=style.VECTOR)
    tip = (rr * 1.08 * math.cos(a), rr * 1.08 * math.sin(a))
    c.region([(0, 0), tip, (tip[0], -tip[1])], color="accent")
    for s in (1, -1):
        c.segment((0, 0), (tip[0], s * tip[1]), color="accent", width=style.VECTOR)
    c.segment((0, 0), (rr * 1.15, 0), color="muted", width=style.CONSTR, dash="dashed")
    c.arc((0, 0), rr, -A_DRAW, A_DRAW, color="ink", width=1.6)
    c.arc((0, 0), rr, -32, -A_DRAW, color="muted", width=style.CONSTR)
    c.arc((0, 0), rr, A_DRAW, 32, color="muted", width=style.CONSTR)
    c.angle((0, 0), (1, 0), (math.cos(a), math.sin(a)), r"\alpha", r=40)
    ph.dimension(c, (0, 0), (rr * math.cos(-a), rr * math.sin(-a)), "r", offset=-0.25)
    c.text((-0.4, -0.13), "torch", pos="below", gap=3, size="footnotesize")
    c.text((rr * math.cos(a), rr * math.sin(a)), "cap", pos="above right", gap=3, size="footnotesize")
