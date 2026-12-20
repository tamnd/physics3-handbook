"""M1, Chapter 11, fig:cavendish-far-ball. The plan of the torsion balance of ex:cavendish-twist to scale, in metres:
the rod of length L = 1.86 m, the small balls of 5 cm and the large balls of 30 cm across, with the centres of a large
ball and the near small ball r = 0.225 m apart. Each large ball pulls the near small ball with F at right angles to the
rod. It also pulls the small ball at the far end, at the distance d = sqrt(L^2 + r^2) = 1.87 m, with
(r/d)^2 F = 0.014 F, along a line at atan(r/L) = 6.9 degrees to the rod. The part of this far pull at right angles to
the rod is (r/d)^3 F = 0.0017 F and turns the rod the other way, so the far pull lowers the torque by 0.17 percent. The
arrows show directions, not sizes."""

import math

from _m1_11 import ball

from phb.figlib import FULL, figure, style

L, R = 1.86, 0.225
RS, RB = 0.025, 0.15           # the radii of the small and the large balls, m
D = math.hypot(L, R)
ANG = math.degrees(math.atan2(R, L))
FAR = (R / D) ** 2             # the far pull over the near pull
TOR = (R / D) ** 3             # the torque of the far pull over the torque of the near pull
assert f"{D:.2f}" == "1.87" and f"{ANG:.1f}" == "6.9" and f"{FAR:.3f}" == "0.014" and f"{100 * TOR:.2f}" == "0.17"
assert R - RB - RS > 0         # the balls do not touch

ALT = ("A plan of the torsion balance to scale: a rod 1.86 metres long with a small ball at each end. A large ball "
       "sits 0.225 metres from each small ball, on opposite sides. An arrow at each small ball points to the near "
       "large ball, at right angles to the rod. A dashed line goes from the left small ball to the far large ball, "
       "1.87 metres away, at 6.9 degrees to the rod. A short arrow along it marks the far pull, 0.014 F.")


@figure("m1-11-cavendish-far-ball", size=(FULL, 2.3), alt=ALT)
def plan(c):
    h = L / 2
    p, q = (h, 0.0), (-h, 0.0)                     # the small balls
    b1, b2 = (h, R), (-h, -R)                      # the large balls
    c.segment(q, p, color="ink", width=1.6)
    c.point((0, 0), color="ink", r=2.0)
    c.text((0, 0.02), "wire", pos="above", size="small", color="mutedtext", gap=3)
    for B in (b1, b2):
        ball(c, B, RB, color="muted", k=0.85)
    c.label((b1[0] + 0.07, b1[1] + 0.05), "M", pos="center", size="small")
    c.label((b2[0] - 0.07, b2[1] - 0.05), "M", pos="center", size="small")
    c.path([q, b1], color="muted", width=style.CONSTR, dash="dashed")
    for s in (p, q):
        ball(c, s, RS, color="muted", k=0.5)
    c.label(p, "m", pos="below right", size="small", gap=5)
    c.label(q, "m", pos="above left", size="small", gap=5)
    # the near pulls, at right angles to the rod
    c.arrow((h, RS), (h, RS + 0.16), color="accent", width=style.CURVE)
    c.arrow((-h, -RS), (-h, -RS - 0.16), color="accent", width=style.CURVE)
    c.label((h, RS + 0.16), "F", pos="left", size="small", color="accent", gap=4)
    c.label((-h, -RS - 0.16), "F", pos="right", size="small", color="accent", gap=4)
    # the far pull on the left small ball, along the dashed line
    u = ((b1[0] - q[0]) / D, (b1[1] - q[1]) / D)
    tip = (q[0] + 0.30 * u[0], q[1] + 0.30 * u[1])
    c.arrow((q[0] + RS * u[0], q[1] + RS * u[1]), tip, color="ink", width=style.VECTOR)
    c.label(tip, r"0.014\,F", pos="above", size="small", gap=4)
    c.angle(q, (0, 0), b1, rf"{ANG:.1f}^\circ", r=70)
    c.label(((q[0] + b1[0]) / 2 + 0.25, (q[1] + b1[1]) / 2 + 0.03), r"d = 1.87\ \mathrm{m}", pos="above",
            size="small", gap=4)
    # the dimensions r and L
    c.arrow((h + 0.2, 0), (h + 0.2, R), color="ink", width=style.CTRL, both=True)
    c.helper((h + RS, 0), (h + 0.24, 0))
    c.helper((h, R), (h + 0.24, R))
    c.label((h + 0.2, R / 2), r"r = 0.225\ \mathrm{m}", pos="right", size="small", gap=3)
    y = -R - RB - 0.12
    c.helper((-h, -0.03), (-h, y - 0.03))
    c.helper((h, -0.03), (h, y - 0.03))
    c.arrow((-h, y), (h, y), color="ink", width=style.CTRL, both=True)
    c.label((0.35, y), r"L = 1.86\ \mathrm{m}", pos="below", size="small", gap=3)
