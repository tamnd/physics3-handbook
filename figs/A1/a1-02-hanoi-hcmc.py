"""A1, Chapter 2, fig:ems-hanoi-hcmc. A cut through the Earth along a meridian, north up, with Hanoi (21.0285 N) and
Ho Chi Minh City (10.8231 N) at their true latitudes and the Sun of 20 March 2027 to the left, at the declination
-0.2541 degree of the noon row of skychart. The sticks are much enlarged. The angles of the Sun from the zenith are
those of the shortest shadows of the example, 0.390 m and 0.196 m for a stick of 1.000 m: 21.31 and 11.09 degrees,
and their difference 10.22 degrees is the angle at the centre. (The Sun of the formulas, without refraction, gives
21.28 and 11.08 degrees and 10.20 degrees between the verticals; the rounding of the shadows to the mm makes the
difference.) The parallels of the two cities are 1129 km apart on the GRS80 meridian. Not to scale.
"""

import math

import numpy as np

import _a1_02 as k
from phb.figlib import WIDE, figure, style

LAT_H, LON_H = k.PLACES["Hanoi"]
LAT_S, LON_S = k.PLACES["Ho Chi Minh City"]
NOON = {r["date"]: r for r in k.days()}["2027-03-20"]
DEC = float(NOON["noon_dec_deg"])
assert round(DEC, 4) == -0.2541


def shortest(lat: float, lon: float) -> tuple[float, float]:
    """The clock time (minutes) and the length (m, stick of 1 m) of the shortest shadow of 20 March 2027, to 5 s."""
    best = None
    for i in range(11 * 720, 13 * 720):
        t = i / 12
        alt, _ = k.sun_altaz(k.jd(2027, 3, 20, 0, t), lat, lon)
        s = 1 / math.tan(math.radians(alt))
        if best is None or s < best[1]:
            best = (t, s)
    return best


def clock(t: float) -> str:
    return f"{int(t // 60):02d}:{int(t % 60):02d}"


T_H, S_H = shortest(LAT_H, LON_H)
T_S, S_S = shortest(LAT_S, LON_S)
assert (clock(T_H), clock(T_S)) == ("12:04", "12:01") and (round(S_H, 3), round(S_S, 3)) == (0.390, 0.196)
# the angles from the zenith of the shadows to the mm, as in the example and the caption
Z_H, Z_S = (math.degrees(math.atan(s)) for s in (0.390, 0.196))
assert (round(Z_H, 2), round(Z_S, 2), round(Z_H - Z_S, 2)) == (21.31, 11.09, 10.22)
# the geometry of the drawing: the true latitudes and the declination agree within 0.03 degree
assert abs((LAT_H - DEC) - Z_H) < 0.03 and abs((LAT_S - DEC) - Z_S) < 0.03 and abs(LAT_H - LAT_S - 10.22) < 0.03

# the arc of the GRS80 meridian between the two parallels
A_EQ, F = 6378.137, 1 / 298.257222101
E2 = F * (2 - F)


def merid(phi: float, n: int = 4000) -> float:
    """The length in km of the meridian from the equator to the latitude phi (degrees), by the midpoint rule."""
    h = math.radians(phi) / n
    return sum(A_EQ * (1 - E2) / (1 - E2 * math.sin((i + 0.5) * h) ** 2) ** 1.5 * h for i in range(n))


assert round(merid(LAT_H) - merid(LAT_S)) == 1129

ALT = ("A cut through the Earth along a meridian, with north up, not to scale. The centre of the Earth is on the "
       "right, and a dashed line from it to the left is the equator. On the curved surface at the left stand two "
       "sticks, much enlarged: Ho Chi Minh City lower and Hanoi higher, further north. Dashed lines from the centre "
       "of the Earth through the sticks are the verticals of the two cities. Parallel rays of the Sun come from the "
       "left. At the top of each stick the ray makes an angle with the vertical: 21.31 degrees in Hanoi, where the "
       "local noon is 12:04, and 11.09 degrees in Ho Chi Minh City, where it is 12:01. The two verticals meet at the "
       "centre of the Earth at 10.22 degrees. The arc of the surface between the two cities is 1129 kilometres.")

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


@figure("a1-02-hanoi-hcmc", size=(WIDE, 2.0), alt=ALT)
def hanoi_hcmc(c):
    c.view(XL - 0.05, 0.5, -0.62, 1.95)
    o = np.zeros(2)
    sun = np.array([-math.cos(math.radians(DEC)), math.sin(math.radians(DEC))])   # toward the Sun
    # the Earth, the equator and the centre
    c.arc(o, R, 180 - 34, 180 + 8, color="ink", width=style.CURVE)
    c.segment(o, (-R, 0), color="muted", width=0.5, dash="dashed")
    c.text((-2.15, 0), "equator", pos="below", gap=2.5, color="mutedtext")
    c.point(o, r=2.2)
    c.text(o, "centre of the Earth", pos="below left", gap=2.5)
    # a ray of the Sun that meets the ground near the equator
    p0 = R * up(3.0)
    c.path([p0 + (p0[0] - XL) * sun / abs(sun[0]), p0], color="accent", width=0.8, arrow="->")
    c.text((XL, p0[1]), "parallel rays of the Sun", pos="below right", gap=2.5, color="accent")
    for lat, z, t, name, where in ((LAT_H, Z_H, T_H, "Hanoi", "in"), (LAT_S, Z_S, T_S, "Ho Chi Minh City", "out")):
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
        c.angle(top, top + v, top + sun, r=34 if where == "in" else 50)
        d = 1.2 if where == "in" else 1.65
        mid = math.radians(180 - (lat + DEC) / 2)
        c.text(top + d * np.array([math.cos(mid), math.sin(mid)]), f"{z:.2f}°", pos="center", halo=True)
        # the name and the local noon
        if where == "in":
            q = 2.4 * up(lat + 5.5)
            c.text(q, f"{name}, noon {clock(t)}", pos="right", gap=0)
        else:
            c.text(foot + (-0.06, -0.12), f"{name}, noon {clock(t)}", pos="left", gap=2)
    # the angle at the centre and the arc between the parallels
    c.angle(o, R * up(LAT_H), R * up(LAT_S), r=48)
    m = (LAT_H + LAT_S) / 2
    c.text(1.75 * up(m), f"{Z_H - Z_S:.2f}°", pos="center")
    c.arc(o, R - 0.13, 180 - LAT_H, 180 - LAT_S, color="muted", width=0.5, arrow="<->")
    c.text(2.42 * up(m), "1129 km", pos="center")
    k.not_to_scale(c, (XL, -0.45), pos="right")
