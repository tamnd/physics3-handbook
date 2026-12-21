"""F3, Chapter 4, fig:mul-cylindrical-element. The volume element of cylindrical coordinates.

The element is the curved box s <= s' <= s + ds, phi <= phi' <= phi + dphi, z <= z' <= z + dz with s = 2, phi = 50
degrees, z = 1.4 and ds = 0.6, dphi = 20 degrees, dz = 0.55 (units of the drawing). Its sides are ds along the radius,
s dphi = 0.70 along the arc and dz upright. Its exact volume (s + ds/2) ds dphi dz differs from s ds dphi dz by the
factor 1 + ds/(2s), which goes to 1 as ds shrinks (asserted). The polar element under it on the floor is dashed, and
dashed uprights join the two. The camera is the one of chapter 1: x toward the lower left, y to the right, z up.
"""

import math

import numpy as np

from phb.figlib import figure, style, tint

S, PHI, Z = 2.0, 50.0, 1.4
DS, DPHI, DZ = 0.6, 20.0, 0.55
dp = math.radians(DPHI)
EXACT = (S + DS / 2) * DS * dp * DZ
assert round(S * dp, 2) == 0.70 and abs(EXACT / (S * DS * dp * DZ) - (1 + DS / (2 * S))) < 1e-12


def cyl(s, phi, z):
    a = math.radians(phi)
    return np.array([s * math.cos(a), s * math.sin(a), z])


def arc(s, z, n=16):
    return [cyl(s, p, z) for p in np.linspace(PHI, PHI + DPHI, n)]


ALT = ("Three axes in space, x toward the lower left, y to the right and z up. On the floor a thin line goes out from "
       "the origin at the angle phi from the x axis, to the distance s. Above its end, at the height z, sits a "
       "small curved box in the accent: its sides are d s along the radius, s d phi along the arc of the circle "
       "round the z axis, and d z upright. Directly under it on the floor the polar element, a dashed outline of the "
       "same shape, is joined to the box by dashed upright lines.")


@figure("f3-04-cylindrical-element", size=(3.9, 2.9), view=(35, 22), alt=ALT)
def cylindrical(c):
    o = np.zeros(3)
    for v, name, pos in (((3.0, 0, 0), "x", "below left"), ((0, 3.3, 0), "y", "right"), ((0, 0, 2.8), "z", "above")):
        c.arrow3(o, v, color="ink", width=style.AXIS)
        c.label(v, name, pos=pos, gap=1.5)
    c.segment(o, cyl(S, PHI, 0), color="ink", width=style.CTRL)
    c.label(cyl(S * 0.55, PHI, 0), "s", pos="above", gap=1.5)
    c.path([cyl(0.75, p, 0) for p in np.linspace(0, PHI, 30)], color="ink", width=style.CTRL)
    c.label(cyl(0.75, PHI / 2, 0), "\\varphi", pos="below", gap=2)
    floor = arc(S, 0) + arc(S + DS, 0)[::-1]
    c.polygon(floor, fill=tint("accent", 0.88), color="accent", width=style.CTRL, dash="dashed", layer=1)
    for s in (S, S + DS):
        for p in (PHI, PHI + DPHI):
            c.segment(cyl(s, p, 0), cyl(s, p, Z), color="muted", width=style.CTRL, dash="dashed")
    c.segment(o + (0, 0, Z), cyl(S, PHI, Z), color="muted", width=style.CTRL, dash="dashed")
    c.label((0, 0, Z), "z", pos="left", gap=2)
    k, ed = 0.55, dict(edge=None, opacity=1.0)
    lo_i, lo_o, hi_i, hi_o = arc(S, Z), arc(S + DS, Z), arc(S, Z + DZ), arc(S + DS, Z + DZ)
    for a, b in ((lo_i, hi_i), (lo_o, hi_o)):                       # the inner and the outer curved faces
        for i in range(len(a) - 1):
            c.polygon3([a[i], a[i + 1], b[i + 1], b[i]], fill="accent", k=k, **ed)
    for a, b in ((lo_i, lo_o), (hi_i, hi_o)):                       # the bottom and the top
        for i in range(len(a) - 1):
            c.polygon3([a[i], a[i + 1], b[i + 1], b[i]], fill="accent", k=k + 0.15, **ed)
    for j in (0, -1):                                               # the two flat ends
        c.polygon3([lo_i[j], lo_o[j], hi_o[j], hi_i[j]], fill="accent", k=k - 0.1, **ed)
    for a in (lo_i, lo_o, hi_i, hi_o):
        for i in range(len(a) - 1):
            c.segment3(a[i], a[i + 1], color="accent", width=style.VECTOR)
    for j in (0, -1):
        for p, q in ((lo_i[j], lo_o[j]), (hi_i[j], hi_o[j]), (lo_i[j], hi_i[j]), (lo_o[j], hi_o[j])):
            c.segment3(p, q, color="accent", width=style.VECTOR)
    c.label((lo_o[-1] + hi_o[-1]) / 2, "\\mathrm{d}z", pos="right", gap=2)
    c.label((hi_i[-1] + hi_o[-1]) / 2, "\\mathrm{d}s", pos="above right", gap=2)
    c.label(hi_i[len(hi_i) // 2], "s\\,\\mathrm{d}\\varphi", pos="above", gap=2)
