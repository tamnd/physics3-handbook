"""F4, Chapter 9, fig:lgd-coords. Spherical coordinates and the sphere r = a.

The camera of the F3 figures (azimuth 35, elevation 22 degrees): x toward the lower left, y to the right, z up. The
sphere r = a = 1.3 is a thin wire frame (meridians every 45 degrees, the equator), the near side solid and the far side
dashed. The point P is at r = 3.6, theta = 42 degrees, phi = 55 degrees; the line from the centre to P is r, its foot
in the xy plane is joined to the centre and to P (dashed). The arcs mark theta (from z to the line OP, at the
radius 0.8) and phi (from the x axis to the foot line, in the xy plane, at 0.8); P lies outside the outline of the
sphere on the page. The label a sits outside the
outline of the sphere, at -40 degrees on the page.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style

A, RP, TP, PP, RA = 1.3, 3.6, 42.0, 55.0, 0.8
AZ, EL = 35.0, 22.0


def sph(r, t, p):
    t, p = math.radians(t), math.radians(p)
    return np.array([r * math.sin(t) * math.cos(p), r * math.sin(t) * math.sin(p), r * math.cos(t)])


ALT = ("Three axes from a centre: x toward the lower left, y to the right and z up, and a thin wire sphere of radius "
       "a round the centre. A line of length r goes from the centre out past the sphere to the point P. The angle "
       "theta is marked between the z axis and this line. A dashed line drops from P to the xy plane, and the angle "
       "phi is marked in that plane between the x axis and the line from the centre to the foot.")


@figure("f4-09-coords", size=(WIDE, 2.9), view=(AZ, EL), alt=ALT)
def coords(c):
    a, e = math.radians(AZ), math.radians(EL)
    eye = np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])

    def wire(pts):
        for p, q in zip(pts[:-1], pts[1:]):
            if (p + q) @ eye > 0:
                c.segment3(p, q, color="muted", width=style.CONSTR)
            else:
                c.path([p, q], color="light", width=style.CONSTR, dash="dashed", layer=0)

    c.circle((0, 0), A, color="muted", width=style.CONSTR, layer=0)
    for p in range(0, 360, 45):
        wire([sph(A, t, p) for t in np.linspace(0, 180, 73)])
    wire([sph(A, 90, p) for p in np.linspace(0, 360, 145)])
    o = np.zeros(3)
    for v, name, pos in (((2.6, 0, 0), "x", "below left"), ((0, 2.9, 0), "y", "right"), ((0, 0, 3.3), "z", "above")):
        c.arrow3(o, np.array(v, float), color="ink", width=style.AXIS)
        c.label(v, name, pos=pos, gap=1.5)
    p = sph(RP, TP, PP)
    foot = np.array([p[0], p[1], 0.0])
    c.segment3(o, p, color="accent", width=style.VECTOR)
    c.segment3(o, foot, color="muted", width=style.CONSTR)
    c.segment3(foot, p, color="muted", width=style.CONSTR, dash="dashed")
    th = np.linspace(0, TP, 24)
    for u, v in zip(th[:-1], th[1:]):
        c.segment3(sph(RA, u, PP), sph(RA, v, PP), color="ink", width=style.CTRL)
    ph = np.linspace(0, PP, 24)
    for u, v in zip(ph[:-1], ph[1:]):
        c.segment3(sph(RA, 90, u), sph(RA, 90, v), color="ink", width=style.CTRL)
    c.point(p, "P", pos="above right", r=1.8)
    c.label(p * 0.6, "r", pos="right", gap=2.5, halo=True, color="accent")
    c.label(sph(RA + 0.3, TP / 2, PP), "\\theta", pos="center", halo=True)
    c.label(sph(RA, 90, PP / 2), "\\varphi", pos="below", gap=10, halo=True)
    c.label((A * math.cos(math.radians(-40)), A * math.sin(math.radians(-40))), "a", pos="below right", gap=2)
