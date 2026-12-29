"""E4, Chapter 2, fig:mpl-quads. Field lines and equipotentials of the linear and the square quadrupole.

Units of d (a), of a (b); the window is |x|, |z| <= 2.4. (a) q, -2q, q at z = 1, 0, -1. The charges sit on an
axis, so the field lines in a plane through it are the level curves of psi = sum q cos(theta_n) (theta_n the angle
at each charge from +z): psi = 0 on the axis beyond the end charges and on the equator, psi = -2 between the upper
two charges and +2 between the lower two, and psi -> -3 sin^2(theta) cos(theta) d^2/r^2 far out. The levels
|psi| = 0.3, 0.7, 1.1 and 1.5 (q = 1, equal steps of flux; negative above the equator, positive below) give lines that
leave the end charges, swing out and come back into -2q; the axis beyond the end charges and the equator are lines
too. Equipotentials (grey, dashed) at V = +-0.15, 0.4, 1 in units of q/(4 pi eps0 d), left out of two small
ellipses on the axis between the charges, where all of them cross it within a short stretch.
(b) +q at (+-1, 0), -q at (0, +-1), all in the plane drawn, so the field stays in it: lines traced from each
positive charge, 8 per charge, by physics.field_lines in a box of +-8 and clipped to the window; equipotentials at
the same levels, and V = 0, the two diagonals (grey, solid). Asserted: V = 0 on the diagonals of (b); the moments
Q_zz = 4qd^2 of (a) and Q_xx = -Q_yy = 6qa^2 of (b).
"""

import math

import numpy as np
from _e4_02 import keep, mid_arrow, pot_axis, stokes
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

LIN = [(1.0, 1.0), (-2.0, 0.0), (1.0, -1.0)]
SQ = [(1.0, (1.0, 0.0)), (1.0, (-1.0, 0.0)), (-1.0, (0.0, 1.0)), (-1.0, (0.0, -1.0))]
BOX = (-2.4, 2.4, -2.4, 2.4)
VLEV = [0.15, 0.4, 1.0]
PSI = stokes(LIN)
VLIN = pot_axis(LIN)
assert abs(sum(2 * q * z * z for q, z in LIN) - 4.0) < 1e-12
qxx = sum(q * (3 * x * x - (x * x + y * y)) for q, (x, y) in SQ)
qyy = sum(q * (3 * y * y - (x * x + y * y)) for q, (x, y) in SQ)
assert abs(qxx - 6.0) < 1e-12 and abs(qyy + 6.0) < 1e-12


def vsq(x, y):
    out = 0.0
    for q, (x0, y0) in SQ:
        r = math.hypot(x - x0, y - y0)
        if r < 1e-12:
            return math.inf
        out += q / r
    return out


for t in (0.3, 1.1, 2.0):
    assert abs(vsq(t, t)) < 1e-12 and abs(vsq(t, -t)) < 1e-12


def far(charges, r0=0.18):
    return lambda x, y: all(math.hypot(x - cx, y - cy) > r0 for cx, cy in charges)


def equipotentials(c, v, keep_out):
    for lev in VLEV:
        for s in (1, -1):
            for p in keep(ph.contour(v, BOX, s * lev, n=200), keep_out):
                c.path(p, color="muted", width=style.CTRL, dash="dashed")


ALT = ("(a) Three charges on a vertical line, plus at the top and bottom and a larger minus in the middle. Ink field "
       "lines leave the two plus charges, swing out above and below, and come back into the middle charge from the "
       "left and right along the horizontal; grey dashed equipotentials close round each charge. (b) Four charges "
       "at the corners of a diamond, plus on the left and right and minus at the top and bottom. Ink field lines "
       "run from each plus charge to the two minus charges beside it, and the two grey diagonals mark zero "
       "potential.")


@figure("e4-02-quads", size=(FULL, 2.55), panels=2, alt=ALT)
def quads(a, b):
    for c in (a, b):
        c.view(*BOX)
    pts_lin = [(0.0, z) for _, z in LIN]
    keep_lin = far(pts_lin)
    equipotentials(a, VLIN, lambda x, z: keep_lin(x, z) and (x / 0.45) ** 2 + ((abs(z) - 0.5) / 0.32) ** 2 > 1)
    charges_lin = [(q, 0.0, z) for q, z in LIN]
    for lev in (0.3, 0.7, 1.1, 1.5):
        for p in keep(ph.contour(PSI, BOX, lev, n=240), keep_lin):
            a.path(p, color="ink", width=style.VECTOR)
            mid_arrow(a, p, charges_lin)
        for p in keep(ph.contour(PSI, BOX, -lev, n=240), keep_lin):
            a.path(p, color="ink", width=style.VECTOR)
            mid_arrow(a, p, charges_lin)
    for p0, p1 in [((0, 1.16), (0, 2.4)), ((0, -1.16), (0, -2.4)), ((0.2, 0), (2.4, 0)), ((-0.2, 0), (-2.4, 0))]:
        p = np.array([p0, ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2), p1])
        a.path(p, color="ink", width=style.VECTOR)
        mid_arrow(a, p, charges_lin)
    for q, z in LIN:
        ph.charge(a, (0, z), q, r=0.14 if abs(q) < 1.5 else 0.18)
    a.label((0.2, 0.0), "-2q", pos="above right", size="footnotesize", halo=True)
    a.label((0.16, 1.0), "q", pos="right", size="footnotesize", halo=True)
    a.label((0.16, -1.0), "q", pos="right", size="footnotesize", halo=True)
    a.caption = "linear"

    pts_sq = [x for _, x in SQ]
    keep_sq = far(pts_sq)
    for s in (1, -1):
        b.segment((-2.4, -2.4 * s), (2.4, 2.4 * s), color="muted", width=style.CTRL)
    equipotentials(b, vsq, keep_sq)
    ph.field_lines(b, SQ, n=8, box=(-8, 8, -8, 8), start=0.16, color="ink", width=style.VECTOR)
    b.label((1.95, 1.95), "V = 0", pos="left", color="muted", size="footnotesize", halo=True)
    b.caption = "square"
