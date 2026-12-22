"""A1, Chapter 2, fig:ems-exr-two-cities, for exr:ems-two-shadows. A cut through the Earth along the meridian of
Hà Giang (22.82 N) and Cần Thơ (10.05 N), north up, the sticks much enlarged, not to scale. Parallel rays of the noon
Sun come from the left and meet the tops of the sticks at the angles z_1 and z_2 from the vertical; the verticals
meet at the centre of the Earth at z_1 - z_2. The figure shows only the symbols and the given 1414 km, not the
answers. The cities are at their true latitudes, and the Sun at the declination that the shadows of the exercise
(0.425 m and 0.181 m for a stick of 1.000 m) imply, about -0.2 degree, a day near the March equinox.
"""

import math

import numpy as np

import _a1_02 as k
from phb.figlib import WIDE, figure, style

LAT_1, LAT_2 = 22.82, 10.05            # Hà Giang and Cần Thơ, as in the exercise
Z_1, Z_2 = (math.degrees(math.atan(s)) for s in (0.425, 0.181))
DEC = LAT_1 - Z_1
# the data of the exercise agree with one Sun: the two cities give the same declination, near the equinox
assert abs((LAT_2 - Z_2) - DEC) < 0.02 and abs(DEC) < 0.5
assert abs(k.PLACES["Ha Giang"][0] - LAT_1) < 0.01

# the arc of the GRS80 meridian between the two parallels, 1414 km
A_EQ, F = 6378.137, 1 / 298.257222101
E2 = F * (2 - F)


def merid(phi: float, n: int = 4000) -> float:
    """The length in km of the meridian from the equator to the latitude phi (degrees), by the midpoint rule."""
    h = math.radians(phi) / n
    return sum(A_EQ * (1 - E2) / (1 - E2 * math.sin((i + 0.5) * h) ** 2) ** 1.5 * h for i in range(n))


assert abs(merid(LAT_1) - merid(LAT_2) - 1414) < 1.5

ALT = ("A cut through the Earth along the meridian of Hà Giang and Cần Thơ, with north up, not to scale. The centre "
       "of the Earth is on the right, and a dashed line from it to the left is the equator. On the curved surface at "
       "the left stand two sticks, much enlarged: Cần Thơ lower and Hà Giang higher, further north. Dashed lines from "
       "the centre of the Earth through the sticks are the verticals of the two cities. Parallel rays of the noon Sun "
       "come from the left and pass the tops of the sticks, each casting a short shadow on the ground to the north. "
       "At the top of the stick in Hà Giang the ray makes the angle z 1 with the vertical, and in Cần Thơ the angle "
       "z 2. The two verticals meet at the centre of the Earth at the angle z 1 minus z 2. The arc of the surface "
       "between the two cities is 1414 kilometres.")

R = 3.0          # the radius of the Earth in the drawing
LS = 0.55        # the length of a stick, much enlarged
XL = -5.45       # the left end of the rays


def up(lat: float) -> np.ndarray:
    """The unit vertical of the latitude lat, in a cut with north up and the Sun to the left."""
    a = math.radians(lat)
    return np.array([-math.cos(a), math.sin(a)])


def ground_hit(p: np.ndarray, u: np.ndarray) -> np.ndarray:
    """The first point where the ray p + s u (s > 0) meets the surface of the Earth."""
    b, cc = float(p @ u), float(p @ p) - R * R
    return p + (-b - math.sqrt(b * b - cc)) * u


@figure("a1-02-exr-two-cities", size=(WIDE, 2.05), alt=ALT)
def exr_two_cities(c):
    c.view(XL - 0.05, 0.5, -0.62, 2.02)
    o = np.zeros(2)
    sun = np.array([-math.cos(math.radians(DEC)), math.sin(math.radians(DEC))])   # toward the Sun
    # the Earth, the equator and the centre
    c.arc(o, R, 180 - 36, 180 + 8, color="ink", width=style.CURVE)
    c.segment(o, (-R, 0), color="muted", width=0.5, dash="dashed")
    c.text((-2.15, 0), "equator", pos="below", gap=2.5, color="mutedtext")
    c.point(o, r=2.2)
    c.text(o, "centre of the Earth", pos="below left", gap=2.5)
    # a ray of the Sun that meets the ground near the equator
    p0 = R * up(3.0)
    c.path([p0 + (p0[0] - XL) * sun / abs(sun[0]), p0], color="accent", width=0.8, arrow="->")
    c.text((XL, p0[1]), "parallel rays of the noon Sun", pos="below right", gap=2.5, color="accent")
    for lat, z, name, where in ((LAT_1, "z_1", "Hà Giang", "in"), (LAT_2, "z_2", "Cần Thơ", "out")):
        v = up(lat)
        foot, top = R * v, (R + LS) * v
        far = top + (2.0 if where == "out" else 1.4) * v
        # the vertical through the centre, the stick and its shadow on the ground
        c.segment(o, far, color="ink", width=0.5, dash="dashed")
        c.segment(foot, top, color="ink", width=1.6)
        hit = ground_hit(top, -sun)
        a_hit = math.degrees(math.atan2(hit[1], hit[0]))
        c.arc(o, R, a_hit, 180 - lat, color="muted", width=2.4)
        # the ray past the top of the stick, and the angle from the zenith
        c.path([top + (top[0] - XL) * sun / abs(sun[0]), hit], color="accent", width=0.8, arrow="->")
        c.angle(top, top + v, top + sun, r=26 if where == "in" else 40)
        d = 0.8 if where == "in" else 1.2
        mid = math.radians(180 - (lat + DEC) / 2)
        c.label(top + d * np.array([math.cos(mid), math.sin(mid)]), z, pos="center", halo=True)
        # the name
        if where == "in":
            c.text(2.4 * up(lat + 5.5), name, pos="right", gap=0)
        else:
            c.text(foot + (-0.06, -0.12), name, pos="left", gap=2)
    # the angle at the centre and the arc between the parallels
    c.angle(o, R * up(LAT_1), R * up(LAT_2), r=48)
    m = (LAT_1 + LAT_2) / 2
    c.label(1.75 * up(m), r"z_1 - z_2", pos="center")
    c.arc(o, R - 0.13, 180 - LAT_1, 180 - LAT_2, color="muted", width=0.5, arrow="<->")
    c.text(2.42 * up(m), "1414 km", pos="center")
    k.not_to_scale(c, (XL, -0.45), pos="right")
