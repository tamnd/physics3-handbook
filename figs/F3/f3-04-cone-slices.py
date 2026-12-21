"""F3, Chapter 4, fig:mul-cone-slices. A solid cone on its apex, cut into discs, and its centre of mass.

The cone of the example, h = 0.30 m and R = 0.10 m, so h = 3R, with the apex at z = 0 and the base at z = h, is cut
into 7 discs of the thickness dz = h/7. The quarter that faces the camera is cut away, so that the axis shows as the
edge where the two cut faces meet, and each disc shows as a strip on the faces. The disc from z = 4h/7 to 5h/7 is in
the accent; its radius is Rz/h. The volume pi R^2 h/3 = 3.14e-3 m^3 and the height of the centre of mass 3h/4 =
0.225 m are sums of the discs pi (Rz/h)^2 dz, done by Gauss-Legendre quadrature (asserted). The centre of mass is the
accent dot on the axis, above the middle height h/2 (dashed); neither lies on the edge of a disc.
"""

import math

import numpy as np

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

H_M, R_M = 0.30, 0.10
XG, WG = np.polynomial.legendre.leggauss(16)
ZS, WZ = H_M / 2 * (XG + 1), H_M / 2 * WG
AREA = math.pi * (R_M * ZS / H_M) ** 2
VOL = float(np.sum(WZ * AREA))
ZCM = float(np.sum(WZ * ZS * AREA)) / VOL
assert abs(VOL - math.pi * R_M ** 2 * H_M / 3) < 1e-15 and f"{VOL:.2e}" == "3.14e-03"
assert abs(ZCM - 0.75 * H_M) < 1e-12 and round(ZCM, 3) == 0.225

R, H, K, J = 1.0, 3.0, 7, 4                            # drawing units: radius, height, discs, the disc of the accent
LEVELS = [H * k / K for k in range(K + 1)]
assert all(abs(z - H / 2) > 0.05 * H and abs(z - 0.75 * H) > 0.03 * H for z in LEVELS)
Z0, Z1 = LEVELS[J], LEVELS[J + 1]
AZ, EL = 45.0, 20.0
CUT = (0.0, 90.0)                                      # the quarter cut away, in degrees of phi
SIL = math.degrees(math.acos(R / H * math.tan(math.radians(EL))))
VIS = [(AZ - SIL, CUT[0]), (CUT[1], AZ + SIL)]          # the parts of the outer surface that the camera sees

ALT = ("A solid cone standing on its apex, with its round base at the top. A quarter of it, the one in front, is "
       "cut away, so the axis shows as the upright edge where two flat cut faces meet. Lines across the faces and "
       "round the outside cut the cone into seven discs, small near the apex and wide near the base. One disc, a "
       "little above the middle, is in the accent; its radius is labelled R z over h and its thickness d z. "
       "Dimension lines at the side mark its height z and the height h of the cone. A dashed line across the faces "
       "marks the middle height h over 2, and an accent dot on the axis, higher up, marks the centre of mass at 3 h "
       "over 4.")


def pt(r, phi, z):
    a = math.radians(phi)
    return np.array([r * math.cos(a), r * math.sin(a), z])


def rim(z, p0, p1, n=24):
    return [pt(R * z / H, p, z) for p in np.linspace(p0, p1, n)]


@figure("f3-04-cone-slices", size=(3.6, 3.45), view=(AZ, EL), alt=ALT)
def cone(c):
    o, top = np.zeros(3), np.array([0, 0, H])
    for p0, p1 in VIS:                                                     # the outer surface
        c.path([o] + rim(H, p0, p1), color=None, closed=True, fill=tint("muted", 0.72), layer=0)
        c.path(rim(Z1, p0, p1) + rim(Z0, p0, p1)[::-1], color=None, closed=True, fill=tint("accent", 0.45),
               layer=0)
    c.path([top] + rim(H, CUT[1], CUT[0] + 360, 90), color=None, closed=True, fill=tint("muted", 0.86), layer=0)
    for phi in CUT:                                                        # the two cut faces
        c.path([o, pt(R, phi, H), top], color=None, closed=True, fill=tint("muted", 0.93), layer=0)
        c.path([(0, 0, Z0), pt(R * Z0 / H, phi, Z0), pt(R * Z1 / H, phi, Z1), (0, 0, Z1)], color=None, closed=True,
               fill=tint("accent", 0.6), layer=0)
    for z in LEVELS[1:-1]:                                                 # the edges of the discs
        col = "accent" if z in (Z0, Z1) else "muted"
        for phi in CUT:
            c.segment((0, 0, z), pt(R * z / H, phi, z), color=col, width=style.CONSTR)
        for p0, p1 in VIS:
            c.path(rim(z, p0, p1), color=col, width=style.CONSTR)
    c.path(rim(H, CUT[1], CUT[0] + 360, 90), color="ink", width=style.VECTOR)
    for p0, p1 in VIS:
        c.path(rim(H, p0, p1), color="ink", width=style.VECTOR)
    for p in (VIS[0][0], CUT[0], CUT[1], VIS[1][1]):
        c.segment(o, pt(R, p, H), color="ink", width=style.VECTOR)
    for phi in CUT:
        c.segment(top, pt(R, phi, H), color="ink", width=style.CTRL)
    c.segment(o, top, color="ink", width=style.VECTOR)
    c.label((top + pt(R, CUT[1], H)) / 2, "R", pos="above", gap=1.5)
    ymid = c.P((0, 0, H / 2))[1]
    left = c.P(pt(R, VIS[0][0], H))[0] - 0.1
    c.helper((left, ymid), (c.P(pt(R / 2, CUT[1], H / 2))[0], ymid))
    c.label((left, ymid), "h/2", pos="left", gap=2)
    c.point(c.P((0, 0, 0.75 * H)), r=2.2, color="accent")
    c.label(c.P((0, 0, 0.75 * H)), "3h/4", pos=-20, gap=3)
    c.label(c.P(pt(R * Z1 / H, CUT[0], Z1)) * 0.5 + c.P((0, 0, Z1)) * 0.5, "Rz/h", pos="above", gap=1.5)
    c.label(c.P(pt(R * (Z0 + Z1) / 2 / H, VIS[0][0], (Z0 + Z1) / 2)), "\\mathrm{d}z", pos="left", gap=3)
    xr = c.P(pt(R, VIS[1][1], H))[0] + 0.35
    y0, yz, yh = 0.0, c.P((0, 0, Z0))[1], c.P(top)[1]
    ph.dimension(c, (xr, yz), (xr, y0), "z", ext=False)
    ph.dimension(c, (xr + 0.5, yh), (xr + 0.5, y0), "h", ext=False)
    c.construction((0.12, y0), (xr + 0.65, y0))
    c.construction((c.P(pt(R * Z0 / H, VIS[1][1], Z0))[0] + 0.1, yz), (xr + 0.15, yz))
    c.construction((c.P(pt(R, VIS[1][1], H))[0] + 0.1, yh), (xr + 0.65, yh))
