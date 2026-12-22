"""F3, Chapter 8, fig:ith-fluid-box. A box fixed in space in a flow of a gas, at two times.

The box has the edges 1.0, 0.8, 0.6 (the units of the drawing) and is drawn twice, at the time t (left) and t + dt
(right). The mass flux density rho v of the gas points along x and grows across the box, rho v_x = j_0 + k x, with the
sample values j_0 = 0.6 and k = 0.45: the arrows (ink) that enter the left face have the length 0.6, those that leave
the right face 1.05. The program sums rho v . n dA over the six faces by Gauss-Legendre quadrature (4 x 4 points a
face) and checks that the flux out is k Delta V > 0 to 1e-12. By the integral form of the conservation of mass the mass
inside falls at this rate, so the density, the same through the box, falls by k dt in the time dt; with the density
1.20 at t and dt = 0.5 it is 0.975 at t + dt (asserted, and checked against a step of d rho/dt = -div(rho v), the
divergence by a central difference). The grey of each box is the density: the tint 0.95 - 0.6 (rho - 0.9) of ink,
darker at t, lighter at t + dt. The box edges, the surface of the flux, and the words "flux out > 0, mass inside falls"
are in the accent.
"""

import numpy as np

from phb.figlib import figure, style

J0, K = 0.6, 0.45                                # rho v_x = J0 + K x
RHO0, DT = 1.20, 0.5
SIZE = np.array([1.0, 0.8, 0.6])
DV = float(np.prod(SIZE))


def jx(x):
    return J0 + K * x


def faces(lo):
    """The six faces of the box at lo as (corner, edge u, edge v, outward normal)."""
    dx, dy, dz = SIZE
    ex, ey, ez = np.eye(3)
    return [(lo, dy * ey, dz * ez, -ex), (lo + dx * ex, dy * ey, dz * ez, ex),
            (lo, dx * ex, dz * ez, -ey), (lo + dy * ey, dx * ex, dz * ez, ey),
            (lo, dx * ex, dy * ey, -ez), (lo + dz * ez, dx * ex, dy * ey, ez)]


def flux_out():
    g, w = np.polynomial.legendre.leggauss(4)
    s, w = 0.5 * (g + 1), 0.5 * w
    tot = 0.0
    for o, u, v, n in faces(np.zeros(3)):
        area = np.linalg.norm(u) * np.linalg.norm(v)
        for si, wi in zip(s, w):
            for sj, wj in zip(s, w):
                p = o + si * u + sj * v
                tot += wi * wj * area * np.array([jx(p[0]), 0.0, 0.0]) @ n
    return tot


FLUX = flux_out()
assert FLUX > 0 and abs(FLUX - K * DV) < 1e-12
DMDT = -FLUX                                     # the mass inside falls at the rate of the flux out
RHO1 = RHO0 + DMDT / DV * DT
H = 1e-4
assert abs(RHO1 - (RHO0 - (jx(0.5 + H) - jx(0.5 - H)) / (2 * H) * DT)) < 1e-9
assert abs(RHO1 - 0.975) < 1e-12 and RHO1 < RHO0
SHADE = [0.95 - 0.6 * (r - 0.9) for r in (RHO0, RHO1)]

ALT = ("The same small box drawn twice side by side, at the time t on the left and at t plus dt on the right. In each "
       "copy, arrows of rho v point along x: short arrows enter the left face and longer arrows leave the right face. "
       "The left box is shaded darker grey than the right one, because the density inside has fallen. The box edges "
       "are in the accent, and accent words under the boxes say: flux out greater than 0, mass inside falls.")


def box_edges(c, lo, color, width):
    """The twelve edges of the box at lo, those hidden behind it dashed."""
    hi = lo + SIZE
    corners = [np.array([x, y, z]) for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])]
    for i, a in enumerate(corners):
        for b in corners[i + 1:]:
            if int(np.sum(a != b)) != 1:
                continue
            vis = any(n @ c.camera.eye > 0 and all(abs((p - o) @ n) < 1e-12 for p in (a, b))
                      for o, u, v, n in faces(lo))
            c.path([a, b], color=color, width=width, dash="solid" if vis else "hidden")


@figure("f3-08-fluid-box", size=(4.2, 1.9), view=(-62, 20), alt=ALT)
def fluid_box(c):
    lo2 = 2.9 * c.camera.right                   # the second copy beside the first on the page
    for lo, shade, name in ((np.zeros(3), SHADE[0], "t"), (lo2, SHADE[1], r"t+\mathrm{d}t")):
        for o, u, v, n in faces(lo):
            if n @ c.camera.eye > 0:
                c.polygon3([o, o + u, o + u + v, o + v], fill="ink", k=shade, opacity=0.85, edge=None)
        for y in (0.22, 0.58):
            for z in (0.17, 0.43):
                for x0, x1 in ((-jx(0.0), 0.0), (SIZE[0], SIZE[0] + jx(SIZE[0]))):
                    c.segment3(lo + (x0, y, z), lo + (x1, y, z), color="ink", width=style.VECTOR, arrow=True)
        box_edges(c, lo, "accent", style.CURVE)
        c.label(lo + (0.5, 0.0, 0.0), name, pos="below", gap=4)
        if name == "t":
            c.label(lo + (SIZE[0] + jx(SIZE[0]), 0.58, 0.43), r"\rho\mathbf{v}", pos="right")
    mid = 0.5 * (c.P((0.5, 0.0, 0.0)) + c.P(lo2 + (0.5, 0.0, 0.0)))
    c.text(mid + (0, -0.42), "flux out $> 0$, mass inside falls", pos="center", color="accent",
           size="footnotesize")
