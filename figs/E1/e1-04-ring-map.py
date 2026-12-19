"""E1, Chapter 4, fig:pot-ring-map. Equipotentials and field lines of a ring and of a disc, in a plane through the axis.

Units: the radius R = 1, and (a) kQ/R = 1 for the ring, (b) sigma R/(2 eps0) = 1 for the disc, so the potential at
the centre is 1 in both. The axis is vertical, so the ring cuts the plane at (+-1, 0) and the disc is the segment
|x| <= 1 at height 0. The potential is the sum over the charge, by numerical quadrature: the ring in 720 pieces of
equal angle (midpoint rule), the disc in 120 rings (Gauss-Legendre in s) of 360 pieces each. The grid of V for the
contours is computed once, on the nodes that phb.figlib.physics.contour uses; the field for the field lines is the
sum of Coulomb fields of the same pieces.

Checks: on the axis the quadrature agrees with V = 1/sqrt(1 + z^2) (ring) and V = sqrt(1 + z^2) - z (disc). The centre
of the ring is a saddle of V: a maximum along the axis and a minimum in the plane of the ring, so the level V = 1
crosses itself there. The disc is not an equipotential: V = 1 at its centre and 2/pi = 0.637 at its rim.
"""

import math

import numpy as np
from _e1_04 import line_with_arrow, trace

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

BOX = (-2.2, 2.2, -1.9, 1.9)
N = 200                                    # the grid of contour(): (N + 1) x (N + 1) nodes

# the ring: 720 pieces at angles phi, each 1/720 of the charge, with kQ = 1. The points of the plane y = 0 are at
# the same distance from the pieces at phi and -phi, so we keep the 360 pieces with 0 < phi < pi and double them.
PHI = (np.arange(360) + 0.5) * 2 * math.pi / 720
RING = np.stack([np.cos(PHI), np.sin(PHI), np.zeros_like(PHI)], 1)
RING_Q = np.full(len(PHI), 2 / 720)
# the disc: rings of radius s with Gauss-Legendre weights; dq = sigma 2 pi s ds, and with sigma R/(2 eps0) = 1 and
# k = 1/(4 pi eps0) the potential of the piece is k dq / r = (sigma/(4 pi eps0)) 2 pi s ds dphi/(2 pi) / r
GS, GW = np.polynomial.legendre.leggauss(120)
S, WS = 0.5 * (GS + 1), 0.5 * GW
PH2 = (np.arange(180) + 0.5) * 2 * math.pi / 360       # 0 < phi < pi, doubled as for the ring
SS, PP = np.meshgrid(S, PH2, indexing="ij")
DISC = np.stack([(SS * np.cos(PP)).ravel(), (SS * np.sin(PP)).ravel(), np.zeros(SS.size)], 1)
# sigma/(4 pi eps0) = 1/(2 pi) in these units; the weight of a piece is s ds dphi
DISC_Q = (np.outer(S * WS, np.full(len(PH2), 2 * 2 * math.pi / 360)).ravel()) / (2 * math.pi)


def potential(src, q, x, z):
    """V at the point (x, 0, z) of the plane y = 0 (x across, z along the axis), for arrays x, z."""
    x, z = np.asarray(x, float)[..., None], np.asarray(z, float)[..., None]
    r = np.sqrt((x - src[:, 0]) ** 2 + src[:, 1] ** 2 + (z - src[:, 2]) ** 2)
    return (q / r).sum(-1)


def efield(src, q):
    def e(x, z):
        d = np.array([x, 0.0, z]) - src
        r3 = np.sum(d * d, 1) ** 1.5
        f = (q[:, None] * d / r3[:, None]).sum(0)
        return f[0], f[2]
    return e


def grid(src, q):
    """V on the nodes of contour(). The box is symmetric and V(-x, z) = V(x, z) = V(x, -z), so we compute the
    quarter x, z >= 0 (node N/2 is 0) and mirror it."""
    xs = np.linspace(BOX[0], BOX[1], N + 1)
    zs = np.linspace(BOX[2], BOX[3], N + 1)
    h = N // 2
    quarter = np.empty((h + 1, h + 1))
    for j in range(h + 1):
        quarter[j] = potential(src, q, xs[h:], np.full(h + 1, zs[h + j]))
    idx = np.abs(np.arange(N + 1) - h)
    return xs, zs, quarter[np.ix_(idx, idx)]


def lookup(xs, zs, g):
    def f(x, y):
        i, j = int(round((x - xs[0]) / (xs[1] - xs[0]))), int(round((y - zs[0]) / (zs[1] - zs[0])))
        return g[j, i]
    return f


# the axis values against the closed forms of eq:pot-ring and eq:pot-disc
for z in (0.0, 0.5, 1.0, 2.0):
    assert abs(potential(RING, RING_Q, 0.0, z) - 1 / math.sqrt(1 + z * z)) < 1e-9
    assert abs(potential(DISC, DISC_Q, 0.0, z) - (math.sqrt(1 + z * z) - z)) < 2e-3
assert abs(potential(DISC, DISC_Q, 0.999999, 0.0) - 2 / math.pi) < 5e-3
# the saddle at the centre of the ring
assert potential(RING, RING_Q, 0.0, 0.2) < 1 < potential(RING, RING_Q, 0.2, 0.0)

RING_LEV = [0.35, 0.5, 0.7, 0.85, 1.0, 1.3, 1.8]
DISC_LEV = [0.25, 0.35, 0.5, 0.65, 0.8, 0.92]

ALT = ("Two panels, each a cut through the axis of a charged body, with the axis vertical. In the first, a ring cuts "
       "the plane in two dots. Small dashed loops surround each dot; farther out the dashed equipotentials join into "
       "one oval round both, and far away they become circles. The equipotential through the centre crosses itself "
       "in an X. Field lines leave each dot in all directions; those that leave toward the centre turn and go out "
       "along the axis. In the second, a disc is a horizontal segment; the dashed equipotentials are ovals round it "
       "that cross the disc, and the field lines leave both faces and spread out.")


@figure("e1-04-ring-map", size=(FULL, 2.9), panels=2, alt=ALT)
def ring_map(a, b):
    # (a) the ring
    a.view(*BOX)
    xs, zs, g = grid(RING, RING_Q)
    f = lookup(xs, zs, g)
    for lev in RING_LEV:
        for pts in ph.contour(f, BOX, lev, n=N):
            if len(pts) > 1:
                a.path(pts, color="ink" if lev == 1.0 else "muted", width=style.CTRL, dash="dashed")
    e = efield(RING, RING_Q)
    for x0 in (-1.0, 1.0):
        for k in range(12):
            t = 2 * math.pi * (k + 0.5) / 12
            pts = trace(e, (x0 + 0.09 * math.cos(t), 0.09 * math.sin(t)), BOX, h=0.01,
                        stop=lambda p: math.hypot(p[0], p[1]) < 0.02)
            line_with_arrow(a, pts, at=0.5)
    for x0 in (-1.0, 1.0):
        ph.charge(a, (x0, 0.0), 1.0, r=0.08)
    a.path([(0, BOX[2]), (0, BOX[3])], color="muted", width=style.CONSTR, dash="dotted")
    a.label((0, BOX[3]), "z", pos="below right", size="footnotesize")
    a.label((0.0, 0.0), r"V = 1", pos="below right", size="footnotesize", halo=True)
    a.caption = r"a ring, $V$ in units of $kQ/R$"
    # (b) the disc
    b.view(*BOX)
    xs, zs, g = grid(DISC, DISC_Q)
    f = lookup(xs, zs, g)
    for lev in DISC_LEV:
        for pts in ph.contour(f, BOX, lev, n=N):
            if len(pts) > 1:
                b.path(pts, color="muted", width=style.CTRL, dash="dashed")
    e = efield(DISC, DISC_Q)
    for side in (1, -1):
        for x0 in (-0.8, -0.4, 0.0, 0.4, 0.8):
            pts = trace(e, (x0, side * 0.06), BOX, h=0.01)
            pts = np.vstack([[x0, 0.0], pts])
            line_with_arrow(b, pts, at=0.55)
    for side in (1, -1):                   # three lines from each rim
        for ang in (-0.6, 0.0, 0.6):
            p0 = (side * (1 + 0.07 * math.cos(ang)), 0.07 * math.sin(ang))
            line_with_arrow(b, trace(e, p0, BOX, h=0.01), at=0.55)
    b.path([(-1, 0), (1, 0)], color="accent", width=2.4)
    b.path([(0, BOX[2]), (0, BOX[3])], color="muted", width=style.CONSTR, dash="dotted")
    b.label((0, BOX[3]), "z", pos="below right", size="footnotesize")
    b.caption = r"a disc, $V$ in units of $\sigma R/2\varepsilon_0$"
