"""M1, Chapter 8, fig:gears. Two gears in mesh: gear 1 with radius r_1 and 12 teeth drives gear 2 with radius
r_2 = 2 r_1 and 24 teeth. At the contact the rims move with the same speed v, so omega_1 r_1 = omega_2 r_2. Gear 1
pushes gear 2 up with the force F, and gear 2 pushes gear 1 down with -F. Gear 2 turns at half the rate, the other way,
with twice the torque (eq:gear-ratio)."""

import math

from _m1_08 import axis_dot, turn_arrow

from phb.figlib import WIDE, figure, style, tint

ALT = ("Two gears in mesh, seen along their axles. A small gear 1 on the left with radius r 1 and 12 teeth turns "
       "counterclockwise. A large gear 2 on the right with radius r 2, twice as large, and 24 teeth turns clockwise. "
       "Above the point where the teeth meet, in the gap between the gears, a short arrow v points up: the rims move "
       "together there. The force F of "
       "gear 1 on gear 2 points up at the contact, and the force minus F of gear 2 on gear 1 points down.")

R1, N1 = 0.6, 12
R2, N2 = 1.2, 24
assert abs(R2 / R1 - N2 / N1) < 1e-12        # the same size of tooth on both gears
H = 0.07                                     # half the height of a tooth


def gear(c, o, r, n, phase, fill):
    pts = []
    for k in range(n):
        a0 = 2 * math.pi * k / n + phase
        for f, rr in ((0.0, r - H), (0.18, r - H), (0.28, r + H), (0.72, r + H), (0.82, r - H)):
            a = a0 + f * 2 * math.pi / n
            pts.append((o[0] + rr * math.cos(a), o[1] + rr * math.sin(a)))
    c.polygon(pts, fill=fill, color="ink", width=style.VECTOR)
    c.circle(o, 0.55 * r if r < 1 else 0.3 * r, color="muted", width=style.CONSTR)


@figure("m1-08-gears", size=(WIDE, 2.1), alt=ALT)
def gears(c):
    o1, o2 = (0.0, 0.0), (R1 + R2, 0.0)
    gear(c, o1, R1, N1, -0.5 * 2 * math.pi / N1, tint("muted", 0.8))
    gear(c, o2, R2, N2, math.pi - 0.5 * 2 * math.pi / N2 + math.pi / N2, tint("muted", 0.9))
    axis_dot(c, o1)
    axis_dot(c, o2)
    c.segment(o1, (R1 * math.cos(math.radians(225)), R1 * math.sin(math.radians(225))), color="ink",
              width=style.CTRL)
    c.label((0.5 * R1 * math.cos(math.radians(225)), 0.5 * R1 * math.sin(math.radians(225))), "r_1",
            pos="above left")
    p2 = (o2[0] + R2 * math.cos(math.radians(-40)), R2 * math.sin(math.radians(-40)))
    c.segment(o2, p2, color="ink", width=style.CTRL)
    c.label(((o2[0] + p2[0]) / 2, p2[1] / 2), "r_2", pos="above right")
    c.label(o1, "1", pos="above right")
    c.label(o2, "2", pos="above right")
    turn_arrow(c, o1, R1 + 0.3, 110, 200, label=r"\omega_1", pos="above left", at=0.2)
    turn_arrow(c, o2, R2 + 0.3, 70, -10, label=r"\omega_2", pos="above right", at=0.2)
    p = (R1, 0.0)
    c.arrow((p[0] + 0.1, 0.12), (p[0] + 0.1, 0.85), color="accent", width=style.CURVE, label=r"\mathbf{F}",
            pos="above", at=1.0)
    c.arrow((p[0] - 0.1, -0.12), (p[0] - 0.1, -0.85), color="accent", width=style.CURVE, label=r"-\mathbf{F}",
            pos="left", at=1.0)
    c.arrow((p[0] - 0.08, 0.45), (p[0] - 0.08, 0.85), color="ink", width=style.VECTOR, label=r"\mathbf{v}",
            pos="left", at=1.0)
    c.text((o1[0], -R1 - 0.45), r"$N_1 = 12$", pos="below")
    c.text((o2[0], -R2 - 0.2), r"$N_2 = 24$", pos="below")
