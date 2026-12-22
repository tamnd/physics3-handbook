"""F3, Chapter 8, fig:ith-small-box. A small box in a region of charge: Gauss's law at a point.

The box has the edges Delta x = 1.0, Delta y = 0.8, Delta z = 0.6 (in the units of the drawing) and sits in a layer of
charge of a uniform density rho_q (the grey dots, scattered at random with a fixed seed). The field of such a layer
points along x and grows across it, E_x = E_0 + (rho_q/eps0) x, with the sample values E_0 = 0.6 and
rho_q/eps0 = 0.45 (the units of the drawing): the arrows that enter the left face have the length E_x(0) = 0.6, the
arrows that leave the right face E_x(Delta x) = 1.05. The box, the closed surface whose flux is the result, is drawn in
the accent, its hidden edges dashed. The program sums E.n dA over the six faces of the box by Gauss-Legendre
quadrature (4 x 4 points a face) and checks that the flux out is (rho_q/eps0) Delta V = (div E) Delta V to 1e-12, and
that the divergence of the field, by a central difference, is rho_q/eps0.
"""

import numpy as np

from phb.figlib import figure, style, tint

E0, K = 0.6, 0.45                                # E_x = E0 + K x, with K = rho_q/eps0
LO, HI = np.array([0.0, 0.0, 0.0]), np.array([1.0, 0.8, 0.6])
DV = float(np.prod(HI - LO))


def field(p):
    p = np.asarray(p, float)
    return np.stack([E0 + K * p[..., 0], 0 * p[..., 1], 0 * p[..., 2]], axis=-1)


def faces():
    """The six faces as (corner, edge u, edge v, outward normal)."""
    x0, y0, z0 = LO
    dx, dy, dz = HI - LO
    ex, ey, ez = np.eye(3)
    return [(LO, dy * ey, dz * ez, -ex), (LO + dx * ex, dy * ey, dz * ez, ex),
            (LO, dx * ex, dz * ez, -ey), (LO + dy * ey, dx * ex, dz * ez, ey),
            (LO, dx * ex, dy * ey, -ez), (LO + dz * ez, dx * ex, dy * ey, ez)]


def flux_out():
    g, w = np.polynomial.legendre.leggauss(4)
    s, w = 0.5 * (g + 1), 0.5 * w
    tot = 0.0
    for o, u, v, n in faces():
        area = np.linalg.norm(u) * np.linalg.norm(v)
        for si, wi in zip(s, w):
            for sj, wj in zip(s, w):
                tot += wi * wj * area * field(o + si * u + sj * v) @ n
    return tot


FLUX = flux_out()
assert abs(FLUX - K * DV) < 1e-12
H = 1e-4
P0 = np.array([0.4, 0.3, 0.2])
DIV = sum((field(P0 + H * e)[i] - field(P0 - H * e)[i]) / (2 * H) for i, e in enumerate(np.eye(3)))
assert abs(DIV - K) < 1e-9

ALT = ("A small box drawn in perspective, with its edges marked Delta x, Delta y and Delta z, among scattered grey "
       "dots that stand for the charge of the region. Arrows of the field point along x: short arrows enter the left "
       "face and longer arrows leave the right face. The box is drawn in the accent, and an accent label under it "
       "reads: the divergence of E times Delta V equals rho q Delta V over epsilon 0.")


def box_edges(c, color, width):
    """The twelve edges of the box, those hidden behind it dashed."""
    corners = [np.array([x, y, z]) for x in (LO[0], HI[0]) for y in (LO[1], HI[1]) for z in (LO[2], HI[2])]
    seen = [n @ c.camera.eye > 0 for *_, n in faces()]
    for i, a in enumerate(corners):
        for b in corners[i + 1:]:
            if int(np.sum(a != b)) != 1:
                continue
            vis = False
            for (o, u, v, n), s in zip(faces(), seen):
                on = all(abs((p - o) @ n) < 1e-12 for p in (a, b))
                vis = vis or (s and on)
            c.path([a, b], color=color, width=width, dash="solid" if vis else "hidden")


def seg_dist(p, a, b):
    t = np.clip((p - a) @ (b - a) / ((b - a) @ (b - a)), 0.0, 1.0)
    return np.hypot(*(p - a - t * (b - a)))


@figure("f3-08-small-box", size=(3.6, 2.3), view=(-62, 20), alt=ALT)
def small_box(c):
    for o, u, v, n in faces():
        if n @ c.camera.eye > 0:
            c.polygon3([o, o + u, o + u + v, o + v], fill="accent", k=0.93, opacity=0.85, edge=None)
    arrows = []
    for y in (0.22, 0.58):
        for z in (0.17, 0.43):
            for x0 in (LO[0] - field((LO[0], 0, 0))[0], HI[0]):
                x1 = x0 + field((max(x0, LO[0]), 0, 0))[0]
                a, b = np.array([x0, y, z]), np.array([x1, y, z])
                c.segment3(a, b, color="ink", width=style.VECTOR, arrow=True)
                arrows.append((c.P(a), c.P(b)))
    box_edges(c, "accent", style.CURVE)
    tip = np.array([HI[0] + field(HI)[0], 0.58, 0.43])
    c.label(tip, r"\mathbf{E}", pos="right")
    c.label((0.5, 0.0, 0.0), r"\Delta x", pos="below", halo=True)
    c.label((HI[0], 0.4, 0.0), r"\Delta y", pos="below right", halo=True)
    c.label((LO[0], 0.0, 0.3), r"\Delta z", pos="right", halo=True)
    lab = c.P((0.5, 0.4, -0.42))
    c.label(lab, r"(\nabla\cdot\mathbf{E})\,\Delta V = \rho_q\,\Delta V/\varepsilon_0", pos="center", color="accent",
            halo=True)
    # the charge of the region: dots at random places, kept off the arrows and the labels
    pts = np.array([c.P(p) for p in (LO, HI, tip, (LO[0] - E0, 0, 0), (LO[0] - E0, 0.8, 0.6))])
    xa, xb = pts[:, 0].min() - 0.05, pts[:, 0].max() + 0.05
    ya, yb = lab[1] + 0.12, pts[:, 1].max() + 0.08
    rng = np.random.default_rng(8)
    for p in np.column_stack([rng.uniform(xa, xb, 170), rng.uniform(ya, yb, 170)]):
        near = [c.P(q) + d for q, d in (((0.5, 0, 0), (0, -0.13)), ((HI[0], 0.4, 0), (0.1, -0.1)),
                                        ((LO[0], 0, 0.3), (0.12, 0)), (tip, (0.12, 0)))]
        if min(seg_dist(p, a, b) for a, b in arrows) > 0.05 and min(np.hypot(*(p - q)) for q in near) > 0.13:
            c.point(p, color="light", r=1.1)
