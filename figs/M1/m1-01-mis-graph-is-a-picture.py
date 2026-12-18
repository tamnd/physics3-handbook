"""M1, Chapter 1, fig:mis-graph-is-a-picture. A ride over a hill and its graph, for mis:graph-is-a-picture.

(a) The profile of the road, height exaggerated: flat for 100 m, up a hill 30 m high over 200 m, down over 150 m, flat
for 150 m. (b) The distance s along the road against the time, with the speeds 6 m/s on the flat, 3 m/s up the hill,
12 m/s down the hill and 8 m/s on the last flat part (the road is taken as long as its horizontal length).
"""

import math

from _m1_01 import Frame, ball

from phb.figlib import WIDE, figure, style

PARTS = [(100.0, 6.0), (200.0, 3.0), (150.0, 12.0), (150.0, 8.0)]
L = sum(d for d, _ in PARTS)
TT = sum(d / v for d, v in PARTS)
assert L == 600.0 and abs(TT - 114.58) < 0.01


def hill(x):
    if 100 <= x <= 300:
        return 15 * (1 - math.cos(math.pi * (x - 100) / 200))
    if 300 < x <= 450:
        return 15 * (1 + math.cos(math.pi * (x - 300) / 150))
    return 0.0


def dist(t):
    s = 0.0
    for d, v in PARTS:
        if t <= d / v:
            return s + v * t
        s, t = s + d, t - d / v
    return s


ALT = ("Two panels. Top: the side view of a road that is flat, rises over a hill and falls back, then is flat again, "
       "with a dot for a cyclist on the way up. Bottom: a graph of the distance along the road against the time from 0 to 115 "
       "seconds. It rises at each point: a medium slope on the flat part, a small slope up the hill, a large slope down "
       "the hill and a medium slope at the end. It does not look like the hill.")


@figure("m1-01-mis-graph-is-a-picture", size=(WIDE, 3.6), alt=ALT)
def picture(c):
    fh = Frame(c, (0, 600), (0, 30), (0, 6.6, 9.0, 8.6))
    c.curve(fh.fn(hill, 0, 600, 300), color="ink", width=style.CURVE)
    ball(c, fh(200, hill(200) + 2.4), 0.14)
    c.label(fh(0, 30), "(a)", pos="left", math=False, gap=3)
    fs = Frame(c, (0, 120), (0, 650), (0, 0, 9.0, 5.2))
    fs.axes(ylabel="s\\,(\\mathrm{m})", xticks=[20, 40, 60, 80, 100], yticks=[200, 400, 600])
    c.curve(fs.fn(dist, 0, TT, 400), color="accent", width=style.CURVE)
    c.label(fs(0, 650), "(b)", pos="left", math=False, gap=12)
    t = 0.0
    for d, v in PARTS:
        tm = t + d / v / 2
        c.label(fs(tm, dist(tm)), f"{v:g}\\,\\mathrm{{m/s}}", pos={6.0: "below right", 3.0: "above left", 8.0: "above left"}.get(v, "right"), gap=2.5)
        t += d / v
