"""M1, Chapter 8, fig:wrench-30. A spanner 0.25 m long turns a bolt at O. The hand pulls with 50 N at 30 degrees to the
handle. The torque is r F sin phi = 0.25 x 50 x 0.5 = 6.25 N m; a pull at right angles would give 12.5 N m."""

import math

from phb.figlib import WIDE, figure, style, tint

ALT = ("A spanner seen from above, its head on a hexagonal bolt O at the left and its handle along a horizontal line "
       "to the right, 0.25 m long. At the end of the handle a force of 50 N pulls up and to the right at 30 degrees "
       "to the handle. The dashed line of action of the force and the lever arm from O to it are shown.")

R, F, PHI = 0.25, 50.0, 30.0
TAU = R * F * math.sin(math.radians(PHI))
assert abs(TAU - 6.25) < 1e-12 and abs(R * F - 12.5) < 1e-12


@figure("m1-08-wrench-30", size=(WIDE, 1.9), alt=ALT)
def wrench(c):
    s = 16.0     # drawing units per metre
    L = s * R
    hexa = [(0.32 * math.cos(math.radians(30 + 60 * k)), 0.32 * math.sin(math.radians(30 + 60 * k))) for k in range(6)]
    c.polygon([(-0.15, -0.5), (L + 0.15, -0.12), (L + 0.15, 0.12), (-0.15, 0.5)], fill=tint("muted", 0.75),
              color="ink", width=style.VECTOR)
    c.circle((0, 0), 0.55, color="ink", width=style.VECTOR, fill=tint("muted", 0.75))
    c.polygon(hexa, fill="white", color="ink", width=style.VECTOR)
    c.point((0, 0), "O", pos="above")
    p = (L, 0.0)
    a = math.radians(PHI)
    fl = 1.6
    q = (p[0] + fl * math.cos(a), p[1] + fl * math.sin(a))
    c.segment((p[0] - 4.6 * math.cos(a), p[1] - 4.6 * math.sin(a)), p, color="muted", width=style.CTRL, dash="dashed")
    c.arrow(p, q, color="accent", width=style.CURVE, label=r"50\ \mathrm{N}", pos="right")
    c.helper(p, (p[0] + 1.0, p[1]))
    c.angle(p, (p[0] + 1.0, p[1]), q, label=r"30^\circ", r=20)
    ux, uy = math.cos(a), math.sin(a)
    t = -p[0] * ux - p[1] * uy
    foot = (p[0] + t * ux, p[1] + t * uy)
    c.segment((0, 0), foot, color="accent", width=style.VECTOR)
    c.right_angle(foot, (0, 0), p)
    c.label((foot[0] / 2, foot[1] / 2), r"r_\perp", pos="left", color="accent")
    c.brace((L, -0.3), (0, -0.3), r"0.25\ \mathrm{m}")
