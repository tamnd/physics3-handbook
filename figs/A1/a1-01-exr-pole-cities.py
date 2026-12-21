"""A1, Chapter 1, fig:sky-exr-pole-cities. The meridian of the sky at Singapore (1.35 N), Da Nang (16.05 N) and Tokyo
(35.68 N), seen from the west as in fig:sky-circumpolar, with the horizon level. The pole P stands at the latitude
above the north point N, and the shaded caps about P and P' hold the stars that never set and never rise
(exr:sky-pole-cities). The latitudes are those of the exercise; the caps are bounded by the paths through N and S.
"""

import math

import numpy as np

import _a1_01 as k
from phb.figlib import FULL, figure

CITIES = ((1.35, "Singapore", "1.35°"), (16.05, "Đà Nẵng", "16.05°"), (35.68, "Tokyo", "35.68°"))
for lat, _, _ in CITIES:
    # the cap about P reaches down to the north point: its lowest star touches the horizon
    assert abs(k.altaz(180.0, 90.0 - lat, lat)[0]) < 1e-9 and abs(k.altaz(0.0, lat - 90.0, lat)[0]) < 1e-9

ALT = ("Three circles, each the meridian of the sky seen from the west, with a level horizon through the centre, "
       "the north point N on the left, the south point S on the right and the zenith Z at the top. The pole P stands "
       "above N at the latitude: 1.35 degrees at Singapore, 16.05 degrees at Da Nang and 35.68 degrees at Tokyo. "
       "A shaded cap round P, down to N, holds the stars that never set, and a shaded cap round P', up to S, the "
       "stars that never rise. The caps are slivers at Singapore and grow with the latitude.")


def arc(a0, a1, n=60):
    t = np.radians(np.linspace(a0, a1, n))
    return np.stack([np.cos(t), np.sin(t)], axis=1)


def panel(c, lat):
    f = math.radians(lat)
    P = np.array([-math.cos(f), math.sin(f)])
    c.region(arc(180 - 2 * lat, 180), color="accent", k=0.75)
    c.region(arc(-2 * lat, 0), color="accent", k=0.75)
    c.circle((0, 0), 1.0, color="ink", width=0.8)
    k.horizon(c, -1.0, 1.0, 0.0, depth=0.1, gap=0.12)            # hatches inside the circle, clear of N
    c.path([(-1.2, 0.0), (1.2, 0.0)], color="ink", width=k.HORIZON)
    c.segment(-P, P, color="ink", width=0.5)
    if lat > 5:
        c.arc((0, 0), 0.3, 180 - lat, 180, color="ink", width=0.5)
        if lat > 25:
            t = math.radians(180 - lat / 2)
            c.label(0.3 * np.array([math.cos(t), math.sin(t)]), r"\phi", pos=180 - lat / 2, gap=1.5, halo=True)
        else:                        # a thin angle: the label goes above the axis, by the end of the arc
            t = math.radians(180 - lat)
            c.label(0.3 * np.array([math.cos(t), math.sin(t)]), r"\phi", pos=90 - lat, gap=2, halo=True)
    c.point(P, r=1.5)
    c.label(P, "P", pos="above left", gap=2)
    c.point(-P, r=1.5)
    c.label(-P, "P'", pos="below right", gap=2)
    c.text((-1.0, 0), "N", pos="below left", gap=2)
    c.text((1.0, 0), "S", pos="above right", gap=2)
    c.text((0, 1.0), "Z", pos="above", gap=2)


@figure("a1-01-exr-pole-cities", size=(FULL, 2.0), panels=3, alt=ALT)
def pole_cities(a, b, c):
    for cv, (lat, city, words) in zip((a, b, c), CITIES):
        panel(cv, lat)
        cv.caption = f"{city}, {words} N"
