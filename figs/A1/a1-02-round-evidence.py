"""A1, Chapter 2, fig:ems-round-evidence. Three pieces of evidence for a round Earth. (a) The umbra of the Earth and
three Moons that meet its edge from three directions: the part of each Moon inside the umbra is bounded by an arc of
the same circle, 2.7 times as wide as the Moon (the ratio of fig:ems-opening). (b) A boat 15 km from an eye 2.0 m
above the sea, seen from the side: the line of sight touches the sea at the horizon, d = sqrt(2 R h) = 5.05 km
(@eq:ems-horizon), and passes (D - d)^2/(2 R) = 7.8 m above the water at the boat (ex:ems-boat, R the mean radius
6371.0088 km). The horizontal scale is 1 unit to 10 km and the heights are enlarged 300 times. (c) A map of the sky
to the north, west on the left and east on the right: the celestial pole stands at the latitude above the north
point, 9.2 degrees at Ca Mau and 22.8 degrees at Ha Giang (@eq:sky-pole-altitude, the latitudes of _a1_01.PLACES).
"""

import math

import numpy as np

import _a1_02 as k
from phb.figlib import figure, tint

# (b) the numbers of ex:ems-boat
R_M = k.R_E * 1000.0          # the mean radius of the Earth, m
H_EYE = 2.0                   # the height of the eye, m
D_BOAT = 15e3                 # the distance of the boat, m
D_HOR = math.sqrt(2 * R_M * H_EYE)
HIDDEN = (D_BOAT - D_HOR) ** 2 / (2 * R_M)
assert round(D_HOR / 1e3, 2) == 5.05 and round(HIDDEN, 1) == 7.8
ENLARGE = 300                 # the heights are drawn 300 times larger than the distances
SX = 1e-4                     # units of the drawing per metre along the sea (1 unit = 10 km)
SY = SX * ENLARGE             # units per metre of height
BOAT_TOP = 9.0                # the top of the mast above the water, m: only its top shows
HULL = 2.5                    # the height of the hull, m

# (c) the altitude of the pole is the latitude
LAT_CM, LAT_HG = k.PLACES["Ca Mau"][0], k.PLACES["Ha Giang"][0]
assert round(LAT_CM, 1) == 9.2 and round(LAT_HG, 1) == 22.8

# (a) the umbra and the Moon at the ratio of the text
RU = 1.0
RMOON = RU / 2.7
MOONS = (150.0, 35.0, -95.0)  # the directions, from the centre of the umbra, of the three Moons
DEPTH = (0.55, 0.3, 0.75)     # how far the edge of the umbra reaches into each Moon, in radii of the Moon

ALT = ("Three panels of evidence that the Earth is round. Panel (a): the shadow of the Earth, the umbra, drawn as a "
       "grey disc, with three Moons at its edge, one at the upper left, one at the right and one below, each partly "
       "inside it. The part inside is shaded, and its edge is in each case an arc of the same circle, 2.7 times as "
       "wide as the Moon. Panel (b): the sea seen from the side, curving down from the beach. An eye 2.0 metres "
       "above the sea looks along a line that touches the sea at the horizon, 5.05 kilometres away, and passes a "
       "boat 15 kilometres away 7.8 metres above the water, so only the top of its mast shows. The heights are "
       "enlarged 300 times; the drawing is not to scale. Panel (c): the sky to the north, with west on the left and "
       "east on the right. The celestial pole stands 9.2 degrees above the north point seen from Ca Mau, and 22.8 "
       "degrees seen from Ha Giang: its altitude is the latitude.")


def disc(p, r, n=180):
    a = np.linspace(0, 2 * math.pi, n, endpoint=False)
    return np.stack([p[0] + r * np.cos(a), p[1] + r * np.sin(a)], axis=1)


def clip(poly, cen, r):
    """The part of the convex polygon poly inside the circle (cen, r) (Sutherland and Hodgman, the circle as a
    polygon of many sides)."""
    out = list(map(np.asarray, poly))
    edge = disc(cen, r, 360)
    for i in range(len(edge)):
        a, b = edge[i], edge[(i + 1) % len(edge)]

        def side(p):
            return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])

        src, out = out, []
        for j in range(len(src)):
            p, q = src[j], src[(j + 1) % len(src)]
            sp, sq = side(p), side(q)
            if sp >= 0:
                out.append(p)
            if sp * sq < 0:
                out.append(p + (q - p) * sp / (sp - sq))
        if not out:
            return []
    return out


def sea(x):
    """The height of the sea in metres below the level of the beach at the distance x in metres from the eye."""
    return -x * x / (2 * R_M)


def P(x, h):
    """The point of panel (b) at the distance x (m) and the height h (m)."""
    return np.array([x * SX, h * SY])


@figure("a1-02-round-evidence", size=(4.8, 2.3), panels=3, ratios=(0.85, 1.65, 1.0), share=False, alt=ALT)
def round_evidence(a, b, c):
    # (a) three Moons at the edge of the umbra
    a.circle((0, 0), RU, color="ink", width=0.6, fill=tint("muted", 0.6))
    for ang, dep in zip(MOONS, DEPTH):
        u = np.array([math.cos(math.radians(ang)), math.sin(math.radians(ang))])
        p = (RU + RMOON - 2 * dep * RMOON) * u
        a.circle(p, RMOON, color=None, fill="white")
        part = clip(disc(p, RMOON), (0.0, 0.0), RU)
        a.path(part, color=None, closed=True, fill=tint("accent", 0.45))
        a.circle(p, RMOON, color="ink", width=0.6)
    a.text((0.05, -0.05), "umbra")
    a.caption = "the shadow on the Moon"

    # (b) the boat beyond the horizon
    xs = np.linspace(0.0, 16.8e3, 120)
    surf = [P(x, sea(x)) for x in xs]
    bottom = P(0, -24.0)[1]
    b.path(surf + [np.array([surf[-1][0], bottom]), np.array([0.0, bottom])], color=None, closed=True,
           fill=tint("muted", 0.85))
    b.path(surf, color="ink", width=0.8)
    k.horizon(b, -0.18, 0.0, 0.0, depth=0.05, gap=0.045)
    b.text(P(3.0e3, -15.0), "sea", color="mutedtext")
    eye = P(0, H_EYE)
    b.segment((0.0, 0.0), eye, color="ink", width=0.6)
    b.point(eye, r=1.6)
    b.text(eye, "eye, $2.0$ m", pos="above left", gap=1.5)
    # the line of sight: tangent to the sea at the horizon
    slope = -D_HOR / R_M
    sight = [eye, P(16.6e3, H_EYE + slope * 16.6e3)]
    b.path(sight, color="accent", width=0.9)
    hor = P(D_HOR, sea(D_HOR))
    assert abs(H_EYE + slope * D_HOR - sea(D_HOR)) < 1e-9
    b.point(hor, r=1.4)
    b.text(hor, "horizon", pos="below left", gap=2.5)
    # the boat: a hull and a mast, standing on the water at 15 km
    w0 = sea(D_BOAT)
    hx = 0.06
    xb = D_BOAT * SX
    b.polygon([(xb - hx, w0 * SY + HULL * SY), (xb + hx, w0 * SY + HULL * SY), (xb + 0.6 * hx, w0 * SY),
               (xb - 0.6 * hx, w0 * SY)], color="ink", width=0.6, fill="white")
    b.segment((xb, (w0 + HULL) * SY), (xb, (w0 + BOAT_TOP) * SY), color="ink", width=0.8)
    cut = H_EYE + slope * D_BOAT                     # the height of the line of sight at the boat
    assert abs((cut - w0) - HIDDEN) < 1e-9 and HIDDEN < BOAT_TOP
    b.text((xb - 0.6 * hx, w0 * SY), "boat", pos="below left", gap=1.5)
    xr = xb + 0.09
    b.brace((xr, cut * SY), (xr, w0 * SY))
    b.text((xr + 0.04, 0.5 * (cut + w0) * SY), "$7.8$ m", pos="right", gap=2)
    # the distances from the eye along the sea, with dotted lines down to the horizon and to the mast
    for x, y, top in ((D_HOR, 0.18, sea(D_HOR)), (D_BOAT, 0.42, w0 + BOAT_TOP)):
        b.path([(0.0, y), (x * SX, y)], color="muted", width=0.4, arrow="<->")
        b.segment((x * SX, y + 0.02), (x * SX, top * SY + 0.03), color="muted", width=0.3, dash="dotted")
    b.label((0.5 * D_HOR * SX, 0.18), r"5.05\ \mathrm{km}", pos="above", gap=1.5)
    b.label((0.5 * D_BOAT * SX, 0.42), r"15\ \mathrm{km}", pos="above", gap=1.5)
    b.segment((0.0, 0.0), (0.0, 0.44), color="muted", width=0.3, dash="dotted")
    b.text(P(8.5e3, -24.0), f"heights enlarged {ENLARGE} times", pos="below", gap=3, color="mutedtext")
    k.not_to_scale(b, P(8.5e3, -24.0) - (0, 0.22), pos="below")
    b.caption = "a boat beyond the horizon"

    # (c) the sky to the north: the pole at the latitude, read on a scale of altitude
    X0, X1 = -15.0, 15.0
    XA = -7.0                                        # the scale of altitude
    k.horizon(c, X0, X1, 0.0, depth=1.4, gap=2.0)
    c.text((0.0, 0.0), "N", pos="below", gap=7)
    c.text((X0 + 2.0, 0.0), "W", pos="below", gap=7, color="mutedtext")
    c.text((X1 - 2.0, 0.0), "E", pos="below", gap=7, color="mutedtext")
    c.path([(XA, 0.0), (XA, 27.0)], color="muted", width=0.4, arrow="->")
    for lat, name in ((LAT_CM, "Cà Mau"), (LAT_HG, "Hà Giang")):
        c.point((0.0, lat), r=2.0)
        c.text((0.0, lat), name, pos="right", gap=3)
        c.segment((XA, lat), (-1.2, lat), color="muted", width=0.3, dash="dotted")
        c.tick((XA, lat), (1, 0), length=4, color="muted")
        c.text((XA, lat), f"{lat:.1f}°", pos="left", gap=3)
    c.text((0.0, 31.0), "the pole of the sky", pos="center", color="mutedtext")
    c.caption = "the pole from two cities"
