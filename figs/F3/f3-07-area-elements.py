"""F3, Chapter 7, fig:lsi-area-elements. The area elements of a cylinder and of a sphere, with their normals.

(a) The side of a cylinder of radius s = 1 and height 2 (wire frame): the patch between phi and phi + d phi and between
z and z + dz has the sides s d phi and dz, the area s d phi dz, and the outward normal s_hat. (b) A sphere of radius
r = 1: the patch between theta and theta + d theta and between phi and phi + d phi has the sides r d theta and
r sin(theta) d phi, the area r^2 sin(theta) d theta d phi, and the outward normal r_hat. Here phi = 88 to 112 degrees (d phi = 24 degrees),
dz = 0.4 and d theta = 20 degrees. The area of the sphere patch by quadrature equals r^2 d phi (cos theta - cos(theta +
d theta)) (asserted).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style

AZ, EL = 30.0, 20.0
P0, DP = math.radians(88), math.radians(24)
Z0, DZ = 0.4, 0.4
T0, DT = math.radians(50), math.radians(20)
XG, WG = np.polynomial.legendre.leggauss(8)
area = sum(wg * DT / 2 * math.sin(T0 + DT / 2 * (xg + 1)) for xg, wg in zip(XG, WG)) * DP
assert abs(area - DP * (math.cos(T0) - math.cos(T0 + DT))) < 1e-14

ALT = ("(a) A cylinder drawn as a wire frame, with a small curved patch on its side in the accent colour. The patch "
       "has the sides s d phi round the cylinder and d z up it, and an arrow s hat points straight out from the axis "
       "at its middle. (b) A sphere drawn as a wire frame, with a small patch in the accent colour between two "
       "circles of latitude and two meridians. Its sides are r d theta along the meridian and r sin theta d phi "
       "along the circle, and an arrow r hat points straight out from the centre at its middle.")


def cyl(p, z):
    return np.array([math.cos(p), math.sin(p), z])


def sph(t, p):
    return np.array([math.sin(t) * math.cos(p), math.sin(t) * math.sin(p), math.cos(t)])


def wire(c, pts, eye):
    for p, q in zip(pts[:-1], pts[1:]):
        if (p + q) @ eye > -0.05:
            c.segment3(p, q, color="muted", width=style.CONSTR)
        else:
            c.segment3(p, q, color="light", width=style.CONSTR, dash="dashed")


def patch(c, f, us, vs):
    for i in range(len(us) - 1):
        for j in range(len(vs) - 1):
            c.polygon3([f(us[i], vs[j]), f(us[i + 1], vs[j]), f(us[i + 1], vs[j + 1]), f(us[i], vs[j + 1])],
                       fill="accent", k=0.6, opacity=1.0, edge=None)
    for u in (us[0], us[-1]):
        for j in range(len(vs) - 1):
            c.segment3(f(u, vs[j]), f(u, vs[j + 1]), color="accent", width=style.VECTOR)
    for v in (vs[0], vs[-1]):
        for i in range(len(us) - 1):
            c.segment3(f(us[i], v), f(us[i + 1], v), color="accent", width=style.VECTOR)


@figure("f3-07-area-elements", size=(FULL, 2.5), panels=2, view=(AZ, EL), alt=ALT)
def area_elements(a, b):
    ar, er = math.radians(AZ), math.radians(EL)
    eye = np.array([math.cos(er) * math.cos(ar), math.cos(er) * math.sin(ar), math.sin(er)])
    eye_h = np.array([eye[0], eye[1], 0.0])
    ps = np.linspace(0, 2 * math.pi, 97)
    for z in (0.0, 2.0):
        wire(a, [cyl(p, z) for p in ps], eye_h)
    for p in np.arange(0, 2 * math.pi, math.pi / 4):
        if cyl(p, 0) @ eye_h > -0.05:
            a.segment3(cyl(p, 0), cyl(p, 2), color="muted", width=style.CONSTR)
    a.segment3((0, 0, -0.2), (0, 0, 2.4), color="ink", width=style.AXIS, dash="dashed")
    patch(a, cyl, np.linspace(P0, P0 + DP, 7), np.linspace(Z0, Z0 + DZ, 3))
    m = cyl(P0 + DP / 2, Z0 + DZ / 2)
    a.arrow3(m, m + 0.7 * np.array([m[0], m[1], 0]), color="accent", width=style.VECTOR)
    a.label(m + 0.7 * np.array([m[0], m[1], 0]), r"\hat{\mathbf{s}}", pos="right", color="accent", gap=2)
    a.label(cyl(P0 + DP / 2, Z0), r"s\,\mathrm{d}\varphi", pos="below", gap=3, size="footnotesize")
    a.label(cyl(P0 + DP, Z0 + DZ / 2), r"\mathrm{d}z", pos="right", gap=3, size="footnotesize")
    a.caption = "a cylinder"

    for p in np.arange(0, 2 * math.pi, math.pi / 4):
        wire(b, [sph(t, p) for t in np.linspace(0, math.pi, 49)], eye)
    for t in (math.pi / 4, math.pi / 2, 3 * math.pi / 4):
        wire(b, [sph(t, p) for p in ps], eye)
    b.circle((0, 0), 1.0, color="muted", width=style.CONSTR, layer=0)
    patch(b, sph, np.linspace(T0, T0 + DT, 5), np.linspace(P0, P0 + DP, 7))
    m = sph(T0 + DT / 2, P0 + DP / 2)
    b.arrow3(m, 1.7 * m, color="accent", width=style.VECTOR)
    b.label(1.7 * m, r"\hat{\mathbf{r}}", pos="above right", color="accent", gap=2)
    b.label(sph(T0 + DT / 2, P0), r"r\,\mathrm{d}\theta", pos="left", gap=3, size="footnotesize")
    b.label(sph(T0 + DT, P0 + DP / 2), r"r\sin\theta\,\mathrm{d}\varphi", pos="below", gap=3, size="footnotesize")
    b.caption = "a sphere"
