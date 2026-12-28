"""R1, Chapter 4, fig:lrt-two-frames and the moving figure lrt-boost. One event in two frames.

The frame S' moves along the x axis of S at v = 0.6c, and the origins met at the time zero. At the time t of S the
origin O' is at vt. A lamp flashes at x on the rulers of S and at x' on the rulers of S'. The drawing is at the
moment of the flash in S; x - vt is the distance from O' to the lamp on the rulers of S, which the Lorentz
transformation turns into x' = gamma (x - vt). Not to scale: the rulers of S' are drawn like those of S.
"""

from _r1_04 import axis, lamp

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

XO = 0.0                          # O
XV = 1.9                          # O', at vt
XL = 3.6                          # the lamp
YS, YP = 0.0, 1.15                # the axes of S and S'

ALT = ("Two horizontal axes, x below for the frame S and x prime above for the frame S prime, which moves to the "
       "right at v equal to 0.6 c. The origin O of S is at the left. The origin O prime of S prime is further right, "
       "a distance v t from O, where t is the time of S. A lamp flashes between the two axes, at the distance x from "
       "O on the axis of S and at the distance x prime from O prime on the axis of S prime. The clocks of S read t "
       "and the clocks of S prime read t prime at the flash.")


@figure("r1-04-two-frames", size=(FULL, 2.1), alt=ALT)
def two_frames(c):
    c.view(-0.9, 5.3, -0.75, 1.8)
    axis(c, -0.4, 4.7, YS, "x")
    axis(c, XV - 0.4, 4.7, YP, "x'", color="accent")
    c.label((-0.4, YS), "S", pos="left", gap=8)
    c.label((XV - 0.4, YP), "S'", pos="left", color="accent", gap=8)
    c.point((XO, YS), color="ink", r=2.4)
    c.label((XO, YS), "O", pos="above left", gap=3)
    c.point((XV, YP), color="accent", r=2.4)
    c.label((XV, YP), "O'", pos="above left", color="accent", gap=3)
    c.arrow((XV, YP + 0.3), (XV + 0.7, YP + 0.3), color="accent", width=style.VECTOR, label=r"v = 0.6c",
            pos="right")
    c.segment((XV, YS), (XV, YP), color="muted", width=style.CONSTR, dash="dashed")
    c.segment((XL, YS), (XL, YP), color="muted", width=style.CONSTR, dash="dashed")
    lamp(c, (XL, 0.55))
    c.label((XL, 0.55), r"t,\ t'", pos="right", gap=10)
    ph.dimension(c, (XO, -0.42), (XL, -0.42), r"x", offset=-0.0001, ext=False)
    ph.dimension(c, (XO, -0.18), (XV, -0.18), r"vt", offset=-0.0001, ext=False)
    ph.dimension(c, (XV, YP - 0.25), (XL, YP - 0.25), r"x'", offset=-0.0001, ext=False)
