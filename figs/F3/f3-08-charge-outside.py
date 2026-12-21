"""F3, Chapter 8, fig:ith-charge-outside. A point charge outside a closed surface: each cone meets it twice.

The charge q sits at (-2.4, 0), outside a closed surface: the surface of revolution about the x axis (the line through
the charge) of the convex egg-shaped curve x = 1.0 + 1.2 cos t + 0.1 cos 2t, y = 1.0 sin t. The program checks that
the curve is convex (the turn between successive pieces never changes sign), so that each ray from the charge meets it
at most twice. The cut through the axis is drawn, with radial field lines of the charge (thin grey, pointing away from
it) and the two wedges where the cut meets the thin cone of the directions between 7 and 13 degrees from the axis.
Each wedge meets the curve in a near patch (thick ink), where the field goes in, and a far patch (thick accent), where
it comes out; the outward normals n-hat are drawn at the patches of the upper wedge. With E = r-hat/r^2 (that is,
q/(4 pi eps0) = 1), the flux through the near band of the surface, by quadrature of E.n 2 pi y ds along the curve, is
-2 pi (cos 7 deg - cos 13 deg) and through the far band +2 pi (cos 7 deg - cos 13 deg), each to 1e-4; the far band is
larger in area (asserted) and the field on it weaker, and the flux out of the whole surface is zero to 1e-6 (asserted).
"""

import math

import numpy as np

from phb.figlib import figure, style, tint

Q = np.array([-2.4, 0.0])
A0, A1 = math.radians(7.0), math.radians(13.0)
T = np.linspace(0.0, 2 * math.pi, 40001)
CURVE = np.stack([1.0 + 1.2 * np.cos(T) + 0.1 * np.cos(2 * T), 1.0 * np.sin(T)], axis=1)
SEG = np.diff(CURVE, axis=0)
TURN = SEG[:-1, 0] * SEG[1:, 1] - SEG[:-1, 1] * SEG[1:, 0]
assert (TURN > 0).all()                         # convex, run counterclockwise


def bands():
    """The flux of r-hat/r^2 and the area through the near and the far band of the surface of revolution between the
    angles A0 and A1 from the axis, and the flux through the whole surface; midpoint rule on the upper half."""
    up = CURVE[:20001]
    mid, d = 0.5 * (up[1:] + up[:-1]), np.diff(up, axis=0)
    ds = np.hypot(d[:, 0], d[:, 1])
    nrm = np.stack([d[:, 1], -d[:, 0]], axis=1) / ds[:, None]        # outward for a counterclockwise curve
    r = mid - Q
    rr = np.hypot(r[:, 0], r[:, 1])
    flux = (r * nrm).sum(axis=1) / rr ** 3 * 2 * math.pi * mid[:, 1] * ds
    area = 2 * math.pi * mid[:, 1] * ds
    ang = np.arctan2(r[:, 1], r[:, 0])
    inside = (ang > A0) & (ang < A1)
    near = inside & ((r * nrm).sum(axis=1) < 0)
    far = inside & ((r * nrm).sum(axis=1) > 0)
    return flux[near].sum(), flux[far].sum(), area[near].sum(), area[far].sum(), flux.sum()


FN, FF, AN, AF, TOTAL = bands()
OMEGA = 2 * math.pi * (math.cos(A0) - math.cos(A1))
assert abs(FN + OMEGA) < 1e-4 and abs(FF - OMEGA) < 1e-4 and abs(TOTAL) < 1e-6 and AF > AN

ALT = ("A point charge q on the left, outside a closed egg-shaped curve on the right, the cut of a closed surface. "
       "Thin grey straight field lines leave the charge in all directions. Two thin wedges from the charge, one "
       "above and one below the axis, cross the curve twice: a short near patch, drawn thick in ink, where the "
       "field goes in and the outward normal points back toward the charge, labelled in, negative flux; and a "
       "longer far patch, thick in the accent, where the field comes out along the outward normal, labelled out, "
       "positive flux. A label above the curve says that the two fluxes cancel.")


def cut(a):
    """The near and the far point where the ray from the charge at the angle a crosses the curve."""
    u = np.array([math.cos(a), math.sin(a)])
    r = CURVE - Q
    side = r[:, 0] * u[1] - r[:, 1] * u[0]
    pts = []
    for k in np.flatnonzero(np.sign(side[:-1]) != np.sign(side[1:])):
        s = side[k] / (side[k] - side[k + 1])
        p = CURVE[k] + s * (CURVE[k + 1] - CURVE[k])
        if (p - Q) @ u > 0:
            pts.append(p)
    pts.sort(key=lambda p: np.linalg.norm(p - Q))
    assert len(pts) == 2
    return pts[0], pts[1]


def arc(p0, p1):
    """The piece of the curve between the points p0 and p1 (the shorter way)."""
    k0, k1 = (int(np.argmin(np.hypot(*(CURVE - p).T))) for p in (p0, p1))
    k0, k1 = min(k0, k1), max(k0, k1)
    if k1 - k0 > len(CURVE) // 2:
        return np.vstack([CURVE[k1:], CURVE[1:k0 + 1]])
    return CURVE[k0:k1 + 1]


def normal_at(p):
    k = int(np.argmin(np.hypot(*(CURVE - p).T)))
    d = CURVE[min(k + 1, len(CURVE) - 1)] - CURVE[max(k - 1, 0)]
    return np.array([d[1], -d[0]]) / np.hypot(*d)


@figure("f3-08-charge-outside", size=(4.2, 2.35), alt=ALT)
def charge_outside(c):
    c.view(-2.75, 3.55, -1.45, 1.45)
    for deg in range(-180, 180, 15):
        a = math.radians(deg)
        u = np.array([math.cos(a), math.sin(a)])
        c.path([Q + 0.18 * u, Q + 8 * u], color="light", width=style.CONSTR, layer=0)
        c.arrow(Q + 0.45 * u, Q + 0.75 * u, color="muted", width=style.CONSTR)
    c.path(CURVE[::40], color="ink", width=style.VECTOR, closed=True, fill=tint("ink", 0.94))
    for sgn in (1, -1):
        n0, f0 = cut(sgn * A0)
        n1, f1 = cut(sgn * A1)
        c.region([Q, f0, f1], color="ink", k=0.82)
        c.path(arc(n0, n1), color="ink", width=2.2)
        c.path(arc(f0, f1), color="accent", width=2.2)
        if sgn == 1:
            pn, pf = 0.5 * (n0 + n1), 0.5 * (f0 + f1)
            c.arrow(pn, pn + 0.45 * normal_at(pn), color="ink", width=style.VECTOR)
            c.label(pn + 0.45 * normal_at(pn), r"\hat{\mathbf{n}}", pos="above", gap=1.5)
            c.arrow(pf, pf + 0.45 * normal_at(pf), color="accent", width=style.VECTOR)
            c.label(pf + 0.45 * normal_at(pf), r"\hat{\mathbf{n}}", pos="above", color="accent", gap=1.5)
        else:
            pn, pf = 0.5 * (n0 + n1), 0.5 * (f0 + f1)
            c.text((pn[0] - 0.55, -1.12), "in, negative flux", pos="below", size="footnotesize", halo=True)
            c.text((pf[0] + 0.55, -1.12), "out, positive flux", pos="below", size="footnotesize", color="accent",
                   halo=True)
    c.point(Q, color="ink", r=3.0)
    c.label(Q, "+q", pos="below", gap=4)
    c.label(CURVE[2200], "S", pos="right", gap=3)
    c.text((0.3, 1.12), "the two fluxes cancel", pos="above", size="footnotesize", halo=True)
