"""M1, Chapter 8, fig:i-sphere-shells. (a) A thin spherical shell with three axes x, y, z at right angles through its
centre. For each piece, x^2 + y^2 + z^2 = R^2, and the distance squared from the z axis is x^2 + y^2, so the three
moments of inertia add to 2 M R^2; by symmetry each is 2/3 M R^2. (b) A solid ball cut into thin shells of radius r and
thickness dr; the sum of the shells gives 2/5 M R^2."""

import math

from phb.figlib import WIDE, figure, style, tint

ALT = ("(a) A thin spherical shell of radius R with three axes x, y and z through its centre. A piece of the shell is "
       "marked, with its distance rho from the z axis. (b) A solid ball of radius R, cut into thin shells; one shell of "
       "radius r and thickness dr is shaded.")

R = 1.4


def ellipse(cx, cy, a, b, t0=0.0, t1=360.0, n=90):
    return [(cx + a * math.cos(math.radians(t0 + (t1 - t0) * i / n)),
             cy + b * math.sin(math.radians(t0 + (t1 - t0) * i / n))) for i in range(n + 1)]


@figure("m1-08-i-sphere-shells", size=(WIDE, 2.4), alt=ALT)
def shells(c):
    o = (0.0, 0.0)
    c.circle(o, R, color="ink", width=style.VECTOR, fill=tint("muted", 0.9))
    c.path(ellipse(0, 0, R, 0.35 * R, 180, 360), color="muted", width=style.CTRL)
    c.path(ellipse(0, 0, R, 0.35 * R, 0, 180), color="muted", width=style.CONSTR, dash="dashed")
    c.arrow((0, 0), (0, R + 0.5), color="ink", width=style.AXIS, label="z", pos="right")
    c.arrow((0, 0), (R + 0.5, 0), color="ink", width=style.AXIS, label="y", pos="right")
    c.arrow((0, 0), (-0.75, -0.75), color="ink", width=style.AXIS, label="x", pos="below left")
    p = (R * math.cos(math.radians(40)), R * math.sin(math.radians(40)))
    c.circle(p, 0.08, color="ink", width=style.VECTOR, fill=tint("accent", 0.4))
    c.label(p, r"\mathrm{d}m", pos="above right", gap=4)
    c.segment((0, p[1]), p, color="accent", width=style.VECTOR)
    c.label((0.5 * p[0], p[1]), r"\rho", pos="above", color="accent")
    c.right_angle((0, p[1]), (0, 0), p)
    c.text((-R - 0.3, R + 0.4), "(a)", pos="right")
    o2 = (4.2, 0.0)
    c.circle(o2, R, color="ink", width=style.VECTOR, fill=tint("muted", 0.8))
    for rr in (0.35, 0.7, 1.05):
        c.circle(o2, rr, color="muted", width=style.CONSTR)
    r, dr = 0.85, 0.14
    n = 120
    outer = [(o2[0] + (r + dr) * math.cos(2 * math.pi * i / n), (r + dr) * math.sin(2 * math.pi * i / n))
             for i in range(n + 1)]
    inner = [(o2[0] + r * math.cos(-2 * math.pi * i / n), r * math.sin(-2 * math.pi * i / n)) for i in range(n + 1)]
    c.polygon(outer + inner, fill=tint("accent", 0.4), color=None)
    c.segment(o2, (o2[0] - r, 0), color="ink", width=style.CTRL)
    c.label((o2[0] - 0.5 * r, 0), "r", pos="above")
    c.segment(o2, (o2[0] + R * math.cos(math.radians(-40)), R * math.sin(math.radians(-40))), color="ink",
              width=style.CTRL)
    c.label((o2[0] + 0.8 * R * math.cos(math.radians(-40)), 0.8 * R * math.sin(math.radians(-40))), "R",
            pos="below left")
    c.label((o2[0] + (r + dr) * math.cos(math.radians(60)), (r + dr) * math.sin(math.radians(60))), r"\mathrm{d}r",
            pos="above right", color="accent")
    c.point(o2, r=1.2)
    c.text((o2[0] - R - 0.3, R + 0.4), "(b)", pos="right")
