"""F3, Chapter 9, fig:crv-opening. The field of the Earth as the field of a small magnet at its centre.

The meridian plane of the Earth (radius 1, the North Pole up). The moment of the magnet points to the south, so outside
the Earth the field runs from the southern half to the northern half. Field lines r = L cos^2(latitude) for L = 1.49,
2.1 and 3.2 on the right and 1.49 and 2.1 on the left; L = 1/cos^2(35 deg) = 1.490 (asserted) is the line that meets the
surface at 35 degrees. At the latitudes 0, 35 and 65 degrees north on the right side the field at the surface is
drawn from eq:crv-dipole-field with the moment along -z, as an arrow that ends at the place: the down part
2 B0 sin(lat) along -r and the north part B0 cos(lat) along -theta, with their sum (accent), at the scale 0.32 per B0.
The local horizontal is a dashed tangent at each place, and dotted radii with arcs at the centre mark the latitudes.
The tilt below the horizontal is atan(2 tan(lat)): 0, 54.5 and 76.9 degrees (asserted).
"""

import math

import numpy as np
from _f3_09 import dipole_line, polar

from phb.figlib import FULL, figure, style, tint

LATS = (0.0, 35.0, 65.0)
K = 0.32                                   # the length of an arrow per B0
TILT = [math.degrees(math.atan(2 * math.tan(math.radians(l)))) for l in LATS]
assert [round(t, 1) for t in TILT] == [0.0, 54.5, 76.9]
L35 = 1 / math.cos(math.radians(35.0)) ** 2
assert round(L35, 3) == 1.490

ALT = ("The Earth seen edge on as a shaded disc, with the North Pole at the top and a short arrow at its centre "
       "pointing down, to the south: the small magnet. Curved field lines leave the southern half of the Earth, arch "
       "out to both sides and come back into the northern half. Dotted radii mark three places on the right side: "
       "the equator, 35 degrees north and 65 degrees north. At each place the field is an arrow that ends at the "
       "place, drawn with its two parts: B r along the radius, pointing into the Earth, and B theta along the "
       "surface, pointing north. A dashed line at each place shows the horizontal. On the equator the field is "
       "horizontal; at 35 degrees it tilts down by about 55 degrees, along the field line that meets the surface "
       "there, and at 65 degrees it points steeply down.")


@figure("f3-09-opening", size=(FULL, 2.65), alt=ALT)
def opening(c):
    c.view(-2.55, 3.75, -1.5, 1.65)
    c.circle((0, 0), 1.0, color="ink", width=style.VECTOR, fill=tint("ink", 0.92))
    c.segment((0, -1.0), (0, 1.0), color="muted", width=style.CONSTR, dash="dotted")
    c.arrow((0, 0.22), (0, -0.22), color="ink", width=style.CURVE)
    c.label((0, 1.0), "N", pos="above", math=False, gap=1.5)
    for L in (L35, 2.1, 3.2):
        xy = dipole_line(L, r_min=1.0)
        for sgn in (1, -1):
            if sgn < 0 and L > 2.5:
                continue
            q = xy * np.array([sgn, 1.0])
            c.path(q, color="muted", width=style.CTRL)
            mid = len(q) // 2
            c.path([q[mid + 2], q[mid - 2]], color="muted", width=style.CTRL, arrow="->")
    for lat, r in zip(LATS, (None, 0.32, 0.5)):
        a = math.radians(lat)
        p = np.array([math.cos(a), math.sin(a)])
        c.segment((0, 0), p, color="muted", width=style.CONSTR, dash="dotted")
        if r:
            c.arc((0, 0), r, 0.0, lat, color="ink", width=style.CTRL)
    c.label(polar(0.45, 15.0), "35^\\circ", pos="center")
    c.label(polar(0.64, 46.0), "65^\\circ", pos="center")
    for lat in LATS:
        a = math.radians(lat)
        p = np.array([math.cos(a), math.sin(a)])
        up = p.copy()
        north = np.array([-math.sin(a), math.cos(a)])
        down_part = -2 * K * math.sin(a) * up
        north_part = K * math.cos(a) * north
        b = down_part + north_part
        c.segment(p - 0.45 * north, p + 0.3 * north, color="muted", width=style.CONSTR, dash="dashed")
        if lat > 0:
            c.arrow(p - down_part, p, color="ink", width=style.VECTOR)
            c.segment(p - b, p - down_part, color="muted", width=style.CONSTR, dash="dotted")
            c.segment(p - b, p - north_part, color="muted", width=style.CONSTR, dash="dotted")
        c.arrow(p - north_part, p, color="ink", width=style.VECTOR)
        c.arrow(p - b, p, color="accent", width=style.CURVE)
        c.point(p, r=1.4)
        if lat == 35.0:
            c.label(p - north_part, "B_\\theta", pos="below", gap=2)
            c.label(p - down_part, "B_r", pos="above", gap=2)
            c.label(p - b, "\\mathbf{B}", pos="right", color="accent", gap=2)
    c.label((1.0, 0.0), "0^\\circ", pos="below left", gap=3)
