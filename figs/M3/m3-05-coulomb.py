"""M3, Chapter 5, fig:orb-coulomb. Paths of 7.7 MeV alpha particles past a gold nucleus, in the frame of the centre
of mass, from tan(Theta/2) = d/(2b) with d = 30.15 fm. The impact parameters are 5, 10, 15, 25, 40 and 70 fm; they are
turned through 143, 113, 90, 62, 41 and 24 degrees. The dashed circle has the radius d."""

import math

import numpy as np

import _m3_05 as k
from phb.figlib import WIDE, figure, style

BS = (5.0, 10.0, 15.0, 25.0, 40.0, 70.0)
X0, X1, Y0, Y1 = -150.0, 150.0, -12.0, 150.0
ANG = [round(math.degrees(k.coulomb_angle(b, k.D_AU))) for b in BS]
assert ANG == [143, 113, 90, 62, 41, 24]

ALT = ("Six curves come in from the left as straight lines at different heights above the axis, and bend away from "
       "a dot on the axis, the gold nucleus. A dashed circle round the dot marks the distance of closest approach "
       "head on, 30 femtometres. The lowest line turns back up to the left; the line at 15 femtometres leaves "
       "straight up; the highest line, at 70 femtometres, is turned by about a quarter of a right angle. A scale "
       "bar shows 50 femtometres.")


@figure("m3-05-coulomb", size=(WIDE, 2.4), alt=ALT)
def coulomb(c):
    c.segment((X0, 0.0), (X1, 0.0), color="muted", width=style.CONSTR, dash="dash dot")
    c.circle((0.0, 0.0), k.D_AU, color="muted", width=style.CTRL, dash="dashed")
    for b, th in zip(BS, ANG, strict=True):
        p = k.clip_box(k.coulomb_path(b, k.D_AU, 3000), X0, X1, Y0, Y1)
        c.path(p, color="accent", width=style.VECTOR if b != 15.0 else style.CURVE)
        lab = rf"{th:.0f}^\circ"
        c.label(tuple(p[-1]), lab, pos="above" if p[-1][1] >= Y1 - 1 else ("left" if p[-1][0] <= X0 + 1 else
                                                                            "right"), gap=2)
        if b >= 15.0:
            c.label((X0, b), rf"{b:.0f}", pos="left", gap=2)
    c.point((0.0, 0.0), color="ink", r=2.4)
    c.text((0.0, 0.0), "gold nucleus", pos="below", gap=5, halo=True)
    c.label((X0, 55.0), r"b\;(\mathrm{fm})", pos="left", gap=2)
    c.segment((95.0, -30.0), (145.0, -30.0), color="ink", width=style.VECTOR)
    c.text((120.0, -30.0), "50 fm", pos="above", gap=2)
