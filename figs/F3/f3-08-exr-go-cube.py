"""F3, Chapter 8, fig:ith-exr-go-cube. The errors of two sums for the flux out of a cube (exr:ith-go-cube).

The cube -1 <= x, y, z <= 1 with n parts along each edge, as in the Go package examples/F3/cubeflux. Dots: the error
of the sum (iii) of div F dV at the centres of the n^3 small cubes for F = (x^3, y^3, z^3), whose flux is 24; computed
here, the error is exactly 24/n^2: 6, 1.5, 0.375, 0.09375, 0.0234 and 0.00586 at n = 2, 4, 8, 16, 32 and 64 (asserted
to 1e-12 relative). Accent squares: the error of the face sum (i), n x n squares on each face taken at their centres
(midpoint rule, outward normals), for the field (r - p)/|r - p|^3 of a point charge at p = (0.13, 0.21, 0.37), against
4 pi: 0.5636, 0.1982, 0.04843, 0.01211, 0.003026 and 0.000757 (asserted), all positive. Faces(4) = 12.76454,
Faces(16) = 12.57848 and Faces(64) = 12.56713 (asserted to 1e-5, the numbers of cubeflux_test.go). The dashed line is
9/n^2, a reference of slope -2. Log-log axes: n from 2 to 64, the error from 1e-4 to 10. Checked for the solution: the
sum (iii) gives 18, 23.625 and 23.977 at n = 2, 8 and 32; the face errors 0.198 and 0.0121 at n = 4 and 16; the sum
(ii) of the n^3 small cubes, each with its six faces at their centres (CellFlux of cubeflux.go), equals (i) at n = 8;
there the cube that holds the charge gives 47.75 and its neighbour on the side of +y gives -33.04.
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

NS = (2, 4, 8, 16, 32, 64)
P = (0.13, 0.21, 0.37)


def volume_cubic(n):
    """The sum (iii) of div F dV at the centres of the small cubes, for F = (x^3, y^3, z^3)."""
    h = 2 / n
    u = -1 + (np.arange(n) + 0.5) * h
    x, y, z = np.meshgrid(u, u, u, indexing="ij")
    return float(np.sum(3 * (x * x + y * y + z * z)) * h ** 3)


def faces_charge(n, p=P):
    """The sum (i): the flux of (r - p)/|r - p|^3 out through the six faces, n x n squares at their centres."""
    h = 2 / n
    u = -1 + (np.arange(n) + 0.5) * h
    s, t = np.meshgrid(u, u)
    total = 0.0
    for ax in range(3):
        others = [k for k in range(3) if k != ax]
        for sign in (-1.0, 1.0):
            r = [None, None, None]
            r[ax], r[others[0]], r[others[1]] = np.full_like(s, sign), s, t
            d = [r[k] - p[k] for k in range(3)]
            total += float(np.sum(sign * d[ax] / (d[0] ** 2 + d[1] ** 2 + d[2] ** 2) ** 1.5)) * h * h
    return total


DIV_ERR = [24 - volume_cubic(n) for n in NS]
FACE_ERR = [faces_charge(n) - 4 * math.pi for n in NS]
assert all(abs(e / (24 / n ** 2) - 1) < 1e-12 for n, e in zip(NS, DIV_ERR, strict=True))
assert [round(volume_cubic(n), 3) for n in (2, 8, 32)] == [18, 23.625, 23.977]
for n, want in ((4, 12.76454), (16, 12.57848), (64, 12.56713)):
    assert abs(faces_charge(n) - want) < 1e-5
assert [float(f"{e:.4g}") for e in FACE_ERR[:5]] == [0.5636, 0.1982, 0.04843, 0.01211, 0.003026]
assert float(f"{FACE_ERR[5]:.3g}") == 0.000757
assert all(e > 0 for e in FACE_ERR)
assert round(FACE_ERR[0], 3) == 0.564 and f"{FACE_ERR[-1]:.1e}" == "7.6e-04"
assert round(DIV_ERR[-1], 4) == 0.0059
assert [round(e, 4) for e in FACE_ERR[1:4:2]] == [0.1982, 0.0121] and round(FACE_ERR[1], 3) == 0.198


def cell_flux(x, y, z, h, p=P):
    """The flux of the point charge out of the small cube of side h about (x, y, z), its faces at their centres."""
    c, s = np.array([x, y, z], float), 0.0
    for k in range(3):
        e = np.zeros(3)
        e[k] = h / 2
        dp, dm = c + e - np.asarray(p), c - e - np.asarray(p)
        s += dp[k] / np.linalg.norm(dp) ** 3 - dm[k] / np.linalg.norm(dm) ** 3
    return s * h * h


_h = 2 / 8
_u = -1 + (np.arange(8) + 0.5) * _h
assert abs(sum(cell_flux(x, y, z, _h) for x in _u for y in _u for z in _u) - faces_charge(8)) < 1e-9
_i = [int((P[k] + 1) // _h) for k in range(3)]
assert round(cell_flux(_u[_i[0]], _u[_i[1]], _u[_i[2]], _h), 2) == 47.75
assert round(cell_flux(_u[_i[0]], _u[_i[1] + 1], _u[_i[2]], _h), 2) == -33.04
REF = 9.0                                   # the dashed reference line REF/n^2

ALT = ("Log-log axes: the number n of parts along an edge of the cube, from 2 to 64, across, and the error, from 10 "
       "to the minus 4 to 10, up. Black dots, the error of the sum of the divergence of x cubed, y cubed, z cubed, "
       "fall from 6 at n = 2 to 5.9 times 10 to the minus 3 at n = 64, exactly 24 over n squared. Accent squares, "
       "the error of the flux of a point charge through the faces against 4 pi, fall from 0.564 at n = 2 to 7.6 "
       "times 10 to the minus 4 at n = 64. A dashed line of slope minus 2, labelled 1 over n squared, runs between "
       "them, parallel to both.")


@figure("f3-08-exr-go-cube", size=(4.2, 2.6), alt=ALT)
def exr_go_cube(c):
    lx = [math.log2(n) for n in NS]
    f = ph.Frame(c, (1, 6), (-4, 1), box=(0, 0, 5.4, 3.4))
    f.axes("n", "\\text{error}", xticks=lx, yticks=[-4, -3, -2, -1, 0, 1], xticklabels=[str(n) for n in NS],
           yticklabels=[f"10^{{{k}}}" for k in range(-4, 2)], over=0.3)
    f.curve(lambda x: math.log10(REF) - 2 * x * math.log10(2), 1, 6, n=2, color="ink", width=style.VECTOR,
            dash="dashed")
    c.label(f(6, math.log10(REF) - 12 * math.log10(2)), "1/n^2", pos="right", gap=4)
    for x, e in zip(lx, DIV_ERR, strict=True):
        f.point(x, math.log10(e), r=2.2)
    w = 0.065
    for x, e in zip(lx, FACE_ERR, strict=True):
        q = f(x, math.log10(e))
        c.polygon([q + (-w, -w), q + (w, -w), q + (w, w), q + (-w, w)], color="accent", width=style.CONSTR,
                  fill="accent")
    c.label(f(lx[0], math.log10(DIV_ERR[0])), "6", pos="right", size="footnotesize", gap=4)
    c.label(f(lx[-1], math.log10(DIV_ERR[-1])), "5.9\\times 10^{-3}", pos="above right", size="footnotesize",
            gap=3)
    c.label(f(lx[0], math.log10(FACE_ERR[0])), f"{FACE_ERR[0]:.3f}", pos="right", color="accent",
            size="footnotesize", gap=5)
    c.label(f(lx[-1], math.log10(FACE_ERR[-1])), "7.6\\times 10^{-4}", pos="below left", color="accent",
            size="footnotesize", gap=4)
    c.text(f(lx[2], math.log10(DIV_ERR[2])), "divergence sum", pos="above right", size="footnotesize", gap=4)
    c.text(f(lx[3], math.log10(FACE_ERR[3])), "faces, point charge", pos="below left", color="accent",
           size="footnotesize", gap=5)
