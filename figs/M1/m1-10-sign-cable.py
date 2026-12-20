"""M1, Chapter 10, fig:sign-cable and ex:sign-cable. A uniform rod (L = 1.20 m, 3.0 kg) sticks out from a wall on a
hinge; a sign of 8.0 kg hangs from its far end; a cable at 40 degrees to the rod holds it level. (a) The set-up. (b)
The free-body diagram of the rod, with each force to scale from its point: F_T = 145 N, H_x = 111 N, H_y = 14.7 N."""

import math

from _m1_10 import G, SUPPORT, TENSION, WEIGHT, add, beam, force, hinge, polar, wall

from phb.figlib import FULL, figure, style, tint

L, MR, MS, TH = 1.20, 3.0, 8.0, 40.0
FT = (MR / 2 + MS) * G / math.sin(math.radians(TH))
HX = FT * math.cos(math.radians(TH))
HY = (MR + MS) * G - FT * math.sin(math.radians(TH))
assert round(FT) == 145 and round(HX) == 111 and abs(HY - 14.7) < 0.05
assert abs(HY * L - MR * G * L / 2) < 1e-9          # the check about the far end
K = 0.0062   # units of the drawing for each newton
S = 1.6      # units of the drawing for each metre

ALT = ("(a) A rod sticks out level from a wall on a hinge. A cable runs from the far end of the rod up to the wall, at "
       "40 degrees to the rod. A sign hangs from the far end on two short chains. (b) The rod by itself, with its forces "
       "drawn to scale: the tension F_T along the cable toward the wall, the weight of the rod at its middle, the pull "
       "of the sign at the far end, and at the hinge a long arrow H_x away from the wall and a short arrow H_y up.")


@figure("m1-10-sign-cable", size=(FULL, 2.4), alt=ALT)
def sign(c):
    x1 = L * S
    top = (0.0, x1 * math.tan(math.radians(TH)))
    wall(c, 0.0, -1.0, top[1] + 0.2, step=0.2, depth=0.12, side=-1)
    beam(c, 0.0, x1, 0.05, h=0.1)
    hinge(c, (0.0, 0.0))
    c.segment((x1, 0.0), top, color=TENSION, width=style.VECTOR)
    c.angle((x1, 0.0), top, (0.0, 0.0), label="40^\\circ", r=24)
    w, sx = 0.7, x1 - 0.05        # the sign hangs from a hook at the far end on two chains
    c.segment((x1 - 0.02, -0.05), (sx - w / 2 + 0.08, -0.35), color="ink", width=style.CTRL)
    c.segment((x1 - 0.02, -0.05), (sx + w / 2 - 0.08, -0.35), color="ink", width=style.CTRL)
    c.polygon([(sx - w / 2, -0.35), (sx + w / 2, -0.35), (sx + w / 2, -0.75), (sx - w / 2, -0.75)],
              fill=tint("ink", 0.9), color="ink", width=style.VECTOR)
    c.text((sx, -0.55), "SIGN", pos="center")
    c.text((x1 / 2, -1.05), "(a)", pos="center")
    # (b) the free-body diagram
    x0 = x1 + 1.3
    beam(c, x0, x0 + x1, 0.05, h=0.1, fill=tint("ink", 0.92))   # the rod alone: no hinge, its force instead
    force(c, (x0 + x1, 0.0), polar(K * FT, 180 - TH), "F_T", color=TENSION, pos="above")
    force(c, (x0 + x1 / 2, 0.0), (0, -K * MR * G), "m_r g", color=WEIGHT, pos="below")
    force(c, (x0 + x1, 0.0), (0, -K * MS * G), "m_s g", color=WEIGHT, pos="right")
    force(c, (x0, 0.0), (K * HX, 0), None, color=SUPPORT)               # from the hinge, along the rod
    c.label((x0 + K * HX / 2, -0.05), "H_x", pos="below", color=SUPPORT)
    force(c, (x0, 0.0), (0, K * HY), "H_y", color=SUPPORT, pos="above left")
    c.text((x0 + x1 / 2, -1.05), "(b)", pos="center")
