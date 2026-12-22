"""F3, Chapter 8, fig:ith-can-flux. The position field r on the surface of a closed can, and its normal part.

A closed cylinder of the radius a = 3.3 cm and the height h = 12.2 cm, to scale, stands on z = 0 with its axis on the
z axis and the origin O at the centre of the bottom; it is drawn in a parallel view from a little above (circles
become ellipses), with the back half of the bottom rim dashed and the top in the accent. Arrows of r go from O to two
points on the right side, at z = 0.38 h and 0.78 h, where they leave the side at an angle; there the outward normal
n-hat is horizontal, and the dashed line from the axis to the lower point, the normal part of r, has the length a.
An arrow of r goes from O to a point of the top, where n-hat = z-hat (accent); another lies in the bottom face, where
n-hat = -z-hat. The labels give r.n-hat = a on the side, h on the top and 0 on the bottom; the height h is marked on
the left. With a = 0.033 m and h = 0.122 m the program finds by quadrature of r.n-hat the side flux 2 pi a^2 h =
8.348e-4 m^3, the top flux pi a^2 h = 4.174e-4 m^3, the bottom flux 0 and the total 1.2522e-3 m^3, whose third is the
volume pi a^2 h (all asserted).
"""

import math

import numpy as np

from phb.figlib import figure, style, tint

A_M, H_M = 0.033, 0.122                                     # the can of the example (m)
A, H = 3.3, 12.2                                            # the same in cm, for the drawing
E = 0.32                                                    # the squash of the circles in the view

# the flux of r out of each face, by the midpoint rule on a grid of the face (r.n is checked point by point)
NQ = 200
phi = (np.arange(NQ) + 0.5) / NQ * 2 * math.pi
zz = (np.arange(NQ) + 0.5) / NQ * H_M
P, Z = np.meshgrid(phi, zz, indexing="ij")
rn_side = (A_M * np.cos(P)) * np.cos(P) + (A_M * np.sin(P)) * np.sin(P) + Z * 0.0
SIDE = float(rn_side.sum() * (2 * math.pi * A_M / NQ) * (H_M / NQ))
rho = (np.arange(NQ) + 0.5) / NQ * A_M
RR, PP = np.meshgrid(rho, phi, indexing="ij")
dA = RR * (A_M / NQ) * (2 * math.pi / NQ)
TOP = float((np.full_like(RR, H_M) * dA).sum())             # r.n = z = h on the top
BOTTOM = float((-np.zeros_like(RR) * dA).sum())             # r.n = -z = 0 on the bottom
TOTAL = SIDE + TOP + BOTTOM
assert np.allclose(rn_side, A_M)
assert f"{SIDE:.3e}" == "8.348e-04" and f"{2 * math.pi * A_M ** 2 * H_M:.3e}" == "8.348e-04"
assert f"{TOP:.3e}" == "4.174e-04" and f"{math.pi * A_M ** 2 * H_M:.3e}" == "4.174e-04" and BOTTOM == 0.0
assert f"{TOTAL:.4e}" == "1.2522e-03" and abs(TOTAL / 3 - math.pi * A_M ** 2 * H_M) < 1e-12


def ob(x, y, z):
    return np.array([x, z + E * y])


ALT = ("A tall closed can standing upright, drawn from a little above, with the origin O at the centre of its "
       "bottom; its radius a and its height h, marked on the left, are to scale. Thin arrows of the position vector r "
       "go from O to two points on the right side, which they reach at a slant; at each point the outward normal "
       "points straight out to the right, and a dashed line from the axis to the lower point, of length a, is the "
       "part of r along the normal: r dot n = a on the side. An arrow of r goes from O up to a point of the top, "
       "drawn in the accent colour, where the normal points up and r dot n = h. A short arrow of r lies in the "
       "bottom face, where the normal points down and r dot n = 0, because r lies in the face.")


@figure("f3-08-can-flux", size=(3.7, 3.5), alt=ALT)
def can_flux(c):
    t = np.linspace(0, 2 * math.pi, 145)
    rim = np.stack([A * np.cos(t), A * np.sin(t)], axis=1)
    body = [ob(A, 0, 0), ob(A, 0, H)] + [ob(A * math.cos(s), A * math.sin(s), H) for s in np.linspace(0, math.pi, 49)]
    body += [ob(-A, 0, 0)] + [ob(A * math.cos(s), A * math.sin(s), 0) for s in np.linspace(math.pi, 2 * math.pi, 49)]
    c.polygon(body, fill=tint("muted", 0.92), color=None, layer=0)
    c.polygon([ob(x, y, H) for x, y in rim], fill=tint("accent", 0.72), color="accent", width=style.CURVE, layer=1)
    front = [ob(A * math.cos(s), A * math.sin(s), 0) for s in np.linspace(math.pi, 2 * math.pi, 73)]
    back = [ob(A * math.cos(s), A * math.sin(s), 0) for s in np.linspace(0, math.pi, 73)]
    c.path(front, color="ink", width=style.VECTOR)
    c.path(back, color="muted", width=style.CONSTR, dash="dashed")
    for x in (-A, A):
        c.path([ob(x, 0, 0), ob(x, 0, H)], color="ink", width=style.VECTOR)
    o = ob(0, 0, 0)
    c.point(o, r=1.5)
    c.label(o, "O", pos="below", gap=3)
    nl = 2.4                                                 # the drawn length of a unit normal
    for k, zf in enumerate((0.38, 0.78)):
        p = (A, 0.0, zf * H)
        c.arrow(o, ob(*p), color="ink", width=style.CTRL)
        c.arrow(ob(*p), ob(A + nl, 0, zf * H), color="ink", width=style.VECTOR)
        if k == 0:
            c.path([ob(0, 0, zf * H), ob(*p)], color="ink", width=style.CTRL, dash="dashed")
            c.label(ob(0.25 * A, 0, zf * H), "a", pos="above", gap=2)
            c.label(ob(A + nl, 0, zf * H), "\\mathbf{r}\\cdot\\hat{\\mathbf{n}} = a", pos="right", gap=2)
        else:
            c.label(ob(A + nl, 0, zf * H), "\\hat{\\mathbf{n}}", pos="right", gap=2)
    c.label(0.74 * ob(A, 0, 0.78 * H), "\\mathbf{r}", pos="left", gap=2)
    q = (-1.2, -1.6, H)
    c.arrow(o, ob(*q), color="ink", width=style.CTRL)
    c.arrow(ob(*q), ob(q[0], q[1], H + nl), color="accent", width=style.VECTOR)
    c.label(ob(q[0], q[1], H + nl), "\\mathbf{r}\\cdot\\hat{\\mathbf{n}} = h", pos="above", color="accent", gap=2)
    b = (-2.1, -2.1, 0.0)
    c.arrow(o, ob(*b), color="ink", width=style.VECTOR)
    c.arrow(ob(*b), ob(b[0], b[1], -nl), color="ink", width=style.VECTOR)
    c.text(ob(b[0], b[1], -nl), "$\\mathbf{r}\\cdot\\hat{\\mathbf{n}} = 0$ ($\\mathbf{r}$ in the face)", pos="below",
           gap=2)
    xd = -A - 1.4
    c.path([ob(xd, 0, 0), ob(xd, 0, H)], color="muted", width=style.CTRL, arrow="<->")
    c.label(ob(xd, 0, H / 2), "h", pos="left", gap=2)
