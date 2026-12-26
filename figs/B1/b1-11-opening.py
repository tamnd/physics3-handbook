"""B1, Chapter 11, fig:wth-opening, the opening. Left: a sketch of the sky over Hanoi at 13:00 local time on 5 July
2024, flat-based cumulus clouds over a row of houses, with a height scale; the reported base of the clouds that half
hour at Noi Bai was 1250 m (FEW 1250). Right: the temperature T and the dew point Td of the METAR reports of the day
(data/B1/hanoi-weather through _b1_11) against the local hour. At 13:00, T = 34 °C and Td = 24 °C; the rule of
eq:wth-cloud-base gives 125 m/K x 10 K = 1250 m."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_11 import cloud_base, hours, local_span

DAY = local_span("2024-07-05T00:00", "2024-07-05T23:59")
H = hours(DAY, "2024-07-05T00:00")
NOON = [r for r in DAY if r["local"].hour == 13 and r["local"].minute == 0][0]
assert (NOON["T"], NOON["Td"], NOON["cover"], NOON["base"]) == (34, 24, "FEW", 1250)
assert cloud_base(NOON["T"], NOON["Td"]) == 1250
assert max(r["T"] for r in DAY) == 35 and min(r["T"] for r in DAY) == 26 and len(DAY) == 48

K = 1 / 400                       # drawing units per metre of height
BASE = 1250 * K

ALT = ("Two panels. Left: a sketch of a row of houses and tower blocks on the ground, with three puffy clouds above "
       "them. The clouds have bumpy tops and flat bottoms, all at the same height. A height scale on the left runs "
       "from 0 to 1500 m, and a dashed line along the flat bottoms is labelled cloud base, 1250 m. Right: a graph of "
       "temperature in degrees Celsius against the local hour of 5 July 2024, from 0 to 24 hours. The temperature "
       "T rises from 26 in the early morning to 35 in the early afternoon and falls to about 30 by evening. The dew "
       "point stays between 24 and 27 all day. A dashed vertical line marks 13 hours, where T is 34 and the dew "
       "point is 24.")


def cloud(c, x0, x1, bumps):
    """A cumulus with a flat base at BASE from x0 to x1, its top the highest of the circles (cx, r) on the base."""
    top = []
    n = 60
    for k in range(n + 1):
        x = x0 + (x1 - x0) * k / n
        y = BASE
        for cx, r in bumps:
            if abs(x - cx) < r:
                y = max(y, BASE + math.sqrt(r * r - (x - cx) ** 2))
        top.append((x, y))
    c.region([(x0, BASE), (x1, BASE)] + top[::-1], color="muted", k=0.85, edge="ink", width=0.6)


@figure("b1-11-opening", size=(5.3, 2.5), panels=2, cols=2, ratios=(1.0, 1.15), share=False, aspect="equal",
        alt=ALT)
def opening(a, b):
    a.segment((0.0, 0.0), (6.0, 0.0), color="ink", width=0.8)
    x = 0.9
    for w, h in ((0.35, 0.16), (0.25, 0.1), (0.3, 0.24), (0.4, 0.12), (0.22, 0.3), (0.45, 0.14), (0.3, 0.2),
                 (0.35, 0.1), (0.3, 0.18), (0.4, 0.12), (0.3, 0.22)):
        a.region([(x, 0.0), (x + w, 0.0), (x + w, h), (x, h)], color="ink", k=0.55)
        x += w + 0.08
    cloud(a, 0.9, 2.5, ((1.25, 0.32), (1.7, 0.62), (2.15, 0.36)))
    cloud(a, 2.9, 3.9, ((3.2, 0.3), (3.55, 0.4)))
    cloud(a, 4.3, 5.9, ((4.65, 0.35), (5.1, 0.7), (5.55, 0.38)))
    a.segment((0.6, BASE), (6.0, BASE), color="accent", width=0.8, dash="dashed")
    a.text((3.4, BASE), "cloud base, 1250 m", pos="below", halo=True)
    a.polyline([(0.0, 0.0), (0.0, 1500 * K)], color="ink", width=0.6)
    for z in (0, 500, 1000, 1500):
        a.polyline([(-0.08, z * K), (0.0, z * K)], color="ink", width=0.6)
        a.text((-0.08, z * K), f"{z} m", pos="left")
    a.view(-0.9, 6.0, -0.15, 4.0)
    a.caption = "the sky at 13:00"
    f = ph.Frame(b, (0, 24), (20, 38), box=(0, 0, 5.0, 3.6))
    f.axes("t", "T", "h", "°C", xticks=[0, 6, 12, 18, 24], yticks=[20, 25, 30, 35], grid=False)
    b.segment(f(13, 20), f(13, 38), color="light", width=0.6, dash="dashed")
    f.curve((H, [r["T"] for r in DAY]), color="accent", width=1.1)
    f.curve((H, [r["Td"] for r in DAY]), color="ink", width=1.0)
    b.label(f(3.5, 27.2), "T", pos="above")
    b.label(f(8, 24.4), r"T_\mathrm{d}", pos="below")
    b.point(f(13, 34), r=1.5)
    b.point(f(13, 24), r=1.5)
    b.caption = "5 July 2024, Hanoi"
