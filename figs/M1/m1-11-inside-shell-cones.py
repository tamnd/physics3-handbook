"""M1, Chapter 11, fig:inside-shell-cones. Newton's argument for the zero field inside a shell. Two thin opposite
cones with their tip at P cut the shell in two patches. The areas grow as the square of the distances r1 and r2, and the
pull of each patch falls as the inverse square: the two pulls are equal and opposite."""

import math

from phb.figlib import HALF, figure, style

R = 1.4
P = (-0.55, 0.25)
DIR = math.radians(25)
HALF_ANGLE = math.radians(7)


def hit(p, ang):
    """The distance from p along the direction ang to the circle of radius R."""
    ux, uy = math.cos(ang), math.sin(ang)
    b = p[0] * ux + p[1] * uy
    cc = p[0] ** 2 + p[1] ** 2 - R * R
    return -b + math.sqrt(b * b - cc)


R1, R2 = hit(P, DIR + math.pi), hit(P, DIR)
assert R2 > 1.5 * R1

ALT = ("A circle, the side view of a thin shell, with a point P inside it, nearer to the left side. Two thin cones "
       "with their tip at P open in opposite directions. The short cone meets the near side of the shell at the "
       "distance r1 and cuts a small patch; the long cone meets the far side at the distance r2 and cuts a larger "
       "patch. The two patches pull P with equal forces in opposite directions.")


@figure("m1-11-inside-shell-cones", size=(HALF, 2.3), alt=ALT)
def cones(c):
    c.circle((0, 0), R, color="ink", width=style.CURVE)
    for base, dist, lab in ((DIR, R2, "r_2"), (DIR + math.pi, R1, "r_1")):
        a0, a1 = base - HALF_ANGLE, base + HALF_ANGLE
        q0 = (P[0] + hit(P, a0) * math.cos(a0), P[1] + hit(P, a0) * math.sin(a0))
        q1 = (P[0] + hit(P, a1) * math.cos(a1), P[1] + hit(P, a1) * math.sin(a1))
        c.region([P, q0, q1], color="accent", k=0.75)
        c.segment(P, q0, color="muted", width=style.CONSTR)
        c.segment(P, q1, color="muted", width=style.CONSTR)
        t0, t1 = math.atan2(q0[1], q0[0]), math.atan2(q1[1], q1[0])
        c.arc((0, 0), R, math.degrees(min(t0, t1)), math.degrees(max(t0, t1)), color="accent", width=2.4)
        mid = (P[0] + 0.5 * dist * math.cos(base), P[1] + 0.5 * dist * math.sin(base))
        c.label(mid, lab, pos="below right" if lab == "r_2" else "below", gap=5)
    c.point(P, "P", pos="above left", color="ink")
    c.arrow(P, (P[0] + 0.5 * math.cos(DIR), P[1] + 0.5 * math.sin(DIR)), color="ink", width=style.CURVE)
    c.arrow(P, (P[0] - 0.5 * math.cos(DIR), P[1] - 0.5 * math.sin(DIR)), color="ink", width=style.CURVE)
