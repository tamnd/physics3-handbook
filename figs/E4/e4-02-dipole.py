"""E4, Chapter 2, fig:mpl-dipole. Field lines of a point dipole and of two charges, in a plane through the axis.

Units of d, the distance between the charges of (b); the window is |x|, |z| <= 3.2 d. (a) The point dipole p up at
the origin: the field lines r = C sin^2(theta) for C = 1.5, 2, 2.75, 4, 6 and 10 d (ink), and the equipotentials
cos(theta)/r^2 = +-0.1, 0.25, 0.6 and 1.5 in units of p/(4 pi eps0 d^2) (grey, dashed), drawn outside r = 0.6 d
(all of them meet the equator at the origin, and there they would merge into one smear); the lines stop at
r = 0.45 d, round the arrow p. The field runs along each line the way theta grows: up near the axis above, down
across the equator.
(b) +q at z = d/2 and -q at z = -d/2, p = qd up. For charges on an axis the field lines are the level curves of
psi = sum q cos(theta_n), theta_n the angle at each charge from +z to the point; with q = 1 the curve
cos(theta_-) - cos(theta_+) = d/C tends to r = C sin^2(theta) far away, so (b) draws the same six values of C, one
more line with C = 0.75 d, and the axis between the charges (psi = 2, C = d/2), where the field runs from +q down to
-q, against p. The equipotentials are 1/r_+ - 1/r_- at the same levels, in the same units (q/(4 pi eps0 d) =
p/(4 pi eps0 d^2)), left out of the small ellipse between the charges where they crowd onto the equator for the
same reason. Asserted: far out the level curve of (b) is within 1 % of the line of (a).
"""

import math

import numpy as np

from _e4_02 import keep, mid_arrow, pot_axis, stokes
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

CS = [1.5, 2.0, 2.75, 4.0, 6.0, 10.0]
VLEV = [0.1, 0.25, 0.6, 1.5]
BOX = (-3.2, 3.2, -3.2, 3.2)
PAIR = [(1.0, 0.5), (-1.0, -0.5)]
PSI = stokes(PAIR)
VP = pot_axis(PAIR)


def psi_b(x, z):
    return -PSI(x, z)       # cos(theta_-) - cos(theta_+), positive off the axis


# far out, on the line r = C sin^2(theta) with C = 10 at theta = 60 degrees, psi_b is close to d / C
th = math.radians(60)
r = 10 * math.sin(th) ** 2
assert abs(psi_b(r * math.sin(th), r * math.cos(th)) * 10 - 1) < 0.01
assert abs(psi_b(0.0, 0.0) - 2.0) < 1e-12


def v_point(x, z):
    r2 = x * x + z * z
    return z / r2 ** 1.5 if r2 > 1e-12 else math.nan


def line_a(C, side):
    t = np.linspace(0.01, math.pi - 0.01, 400)
    r = C * np.sin(t) ** 2
    return np.stack([side * r * np.sin(t), r * np.cos(t)], axis=1)


def inside(x, z):
    return abs(x) <= 3.2 and abs(z) <= 3.2


def equipotentials(c, v, far):
    for lev in VLEV:
        for s in (1, -1):
            for p in keep(ph.contour(v, BOX, s * lev, n=200), far):
                c.path(p, color="muted", width=style.CTRL, dash="dashed")


ALT = ("Two square drawings of field lines in a plane through a vertical axis. (a) A small upward arrow p at the "
       "centre; six pairs of ink loops leave it upward, bulge out to the left and right, and return from below, "
       "with arrows pointing down where they cross the horizontal; grey dashed equipotentials form small closed "
       "curves above and below the centre. (b) A plus charge a little above the centre and a minus charge a little "
       "below it; far out the loops are the same as in (a), and near the charges they run from the plus charge to "
       "the minus charge, with an arrow down along the short line between them.")


@figure("e4-02-dipole", size=(FULL, 2.55), panels=2, alt=ALT)
def dipole(a, b):
    for c in (a, b):
        c.view(*BOX)
    # (a) the point dipole
    equipotentials(a, v_point, lambda x, z: x * x + z * z > 0.36)
    charges_pt = [(1.0, 0.0, 0.005), (-1.0, 0.0, -0.005)]
    for C in CS:
        for side in (1, -1):
            pts = [q for q in line_a(C, side) if q[0] ** 2 + q[1] ** 2 > 0.2]
            for p in keep([np.array(pts)], inside):
                a.path(p, color="ink", width=style.VECTOR)
            if C <= 3.0:
                at = (side * C, 0.0)
            else:
                t = math.asin(math.sqrt(2.6 / C))
                at = (side * 2.6 * math.sin(t), 2.6 * math.cos(t))
            for p in keep([line_a(C, side)], inside):
                mid_arrow(a, p, charges_pt, at=at)
    a.arrow((0, -0.4), (0, 0.4), color="accent", width=style.CURVE)
    a.label((-0.08, 0.1), "\\mathbf{p}", pos="left", color="accent", halo=True)
    a.caption = "point dipole"

    # (b) two charges
    far = lambda x, z: math.hypot(x, z - 0.5) > 0.2 and math.hypot(x, z + 0.5) > 0.2
    equipotentials(b, VP, lambda x, z: far(x, z) and (x / 0.6) ** 2 + (z / 0.36) ** 2 > 1)
    charges = [(q, 0.0, z) for q, z in PAIR]
    for C in CS + [0.75]:
        for p in keep(ph.contour(psi_b, BOX, 1.0 / C, n=240), far):
            b.path(p, color="ink", width=style.VECTOR)
            mid_arrow(b, p, charges)
    b.segment((0, 0.38), (0, -0.38), color="ink", width=style.VECTOR, arrow="->")
    ph.charge(b, (0, 0.5), 1, r=0.13)
    ph.charge(b, (0, -0.5), -1, r=0.13)
    b.label((0.12, 0.6), "+q", pos="above right", size="footnotesize", halo=True)
    b.label((0.12, -0.6), "-q", pos="below right", size="footnotesize", halo=True)
    b.caption = "charges $\\pm q$ at distance $d$"
