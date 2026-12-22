"""F3, Chapter 9, fig:crv-curved-box. The small box of spherical coordinates and its two faces across r.

(a) In space, the box between r = 1.4 and 2.0, theta = 40 and 60 degrees and phi = 20 and 50 degrees (drawn large),
with the axes, dashed rays from the origin to two inner corners, and its twelve edges; the outer face is shaded. The
edges dr (at theta = 60, phi = 50), r d theta (at r = 2.0, phi = 50) and r sin(theta) d phi (at r = 2.0, theta = 40)
are labelled. (b) A plane
through the origin seen from the side: the sector between the rays at 55 and 85 degrees, with the inner face at
r = 1.2 and the outer face at r + dr = 1.8 drawn thick in the accent, the faces labelled by their areas A(r) and
A(r + dr), and arrows of a radial field through them. The ratio of the areas is (1.8/1.2)^2 = 2.25 (asserted).
"""

import math

import numpy as np
from _f3_09 import polar, rhat, sph

from phb.figlib import FULL, figure, style

R1, R2, T1, T2, P1, P2 = 1.4, 2.0, 40.0, 60.0, 20.0, 50.0
RA, RB, Q1, Q2 = 1.2, 1.8, 55.0, 85.0
assert math.isclose((RB / RA) ** 2, 2.25)

ALT = ("(a) Axes x, y and z, and away from the origin a small box with curved sides: its inner and outer faces are "
       "pieces of two spheres round the origin, two faces are pieces of cones of constant theta, and two are "
       "pieces of half planes of constant phi. Two dashed rays from the origin reach its inner corners. Three edges "
       "on the near side are labelled d r, along the ray, r d theta, along a meridian, and r sin theta d phi, "
       "along a circle of latitude. The outer face is shaded. (b) A slice through the box seen from the side: a "
       "wedge from the origin cut by two arcs, the inner face A of r and the outer face A of r plus d r, which is "
       "longer. Arrows of a field pointing away from the origin cross both arcs.")


def edge(c, pts, **kw):
    for p, q in zip(pts[:-1], pts[1:]):
        c.segment3(p, q, **kw)


@figure("f3-09-curved-box", size=(FULL, 2.5), panels=2, view=(25, 22), share=False, ratios=(1.2, 1.0), alt=ALT)
def curved_box(a, b):
    a.axes3(length=(1.3, 1.3, 1.6), labels=("x", "y", "z"), color="muted")
    n = 16
    ts, ps = np.linspace(T1, T2, n), np.linspace(P1, P2, n)
    for t in (T1, T2):
        a.segment3((0, 0, 0), sph(R1, t, P1), color="muted", width=style.CONSTR, dash="dashed")
    face = ([sph(R2, T1, p) for p in ps] + [sph(R2, t, P2) for t in ts] + [sph(R2, T2, p) for p in ps[::-1]]
            + [sph(R2, t, P1) for t in ts[::-1]])
    a.polygon3(face, fill="accent", k=0.8, opacity=0.6, edge=None)
    for r in (R1, R2):
        for t in (T1, T2):
            edge(a, [sph(r, t, p) for p in ps], color="ink", width=style.CTRL)
        for p in (P1, P2):
            edge(a, [sph(r, t, p) for t in ts], color="ink", width=style.CTRL)
    for t in (T1, T2):
        for p in (P1, P2):
            a.segment3(sph(R1, t, p), sph(R2, t, p), color="ink", width=style.CTRL)
    a.label((sph(R1, T2, P2) + sph(R2, T2, P2)) / 2, "\\mathrm{d}r", pos="below right", gap=2)
    a.label(sph(R2, (T1 + T2) / 2, P2), "r\\,\\mathrm{d}\\theta", pos="right", gap=2)
    a.label(sph(R2, T1, (P1 + P2) / 2), "r\\sin\\theta\\,\\mathrm{d}\\varphi", pos="above right", gap=2)
    a.caption = "the box"

    b.view(-0.35, 1.6, -0.25, 2.25)
    for q in (Q1, Q2):
        b.segment((0, 0), polar(RB + 0.2, q), color="muted", width=style.CONSTR, dash="dashed")
    b.point((0, 0), r=1.6)
    for r in (RA, RB):
        b.arc((0, 0), r, Q1, Q2, color="accent", width=1.8)
    for q in (62.0, 70.0, 78.0):
        b.arrow(polar(RA - 0.25, q), polar(RA + 0.2, q), color="ink", width=style.VECTOR)
        b.arrow(polar(RB - 0.2, q), polar(RB + 0.25, q), color="ink", width=style.VECTOR)
    b.label(polar(RA, Q1), "A(r)", pos="right", color="accent", gap=3)
    b.label(polar(RB, Q1), "A(r + \\mathrm{d}r)", pos="right", color="accent", gap=3)
    b.caption = "the faces across $r$"
