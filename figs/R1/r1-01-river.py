"""R1, Chapter 1, fig:gal-river. Two boats at 2 m/s relative to the water, on a river that flows to the right at
1 m/s. (a) 100 m upstream at 1 m/s over the bank and back at 3 m/s: 133.3 s. (b) 100 m straight across and back,
heading upstream so that the speed across is sqrt(2^2 - 1^2) = 1.73 m/s: 115.5 s. In still water both take 100 s.
The moving figure gal-river sets the speed of the river.
"""

import math

from _r1_01 import boat_across, boat_along

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

U, W, D = 2.0, 1.0, 100.0
S = 0.016                         # drawing units per metre
K = 0.35                          # drawing units per m/s of the triangle of velocities
ACROSS = math.sqrt(U ** 2 - W ** 2)
assert round(ACROSS, 2) == 1.73
assert round(boat_along(D, U, W), 1) == 133.3 and round(boat_across(D, U, W), 1) == 115.5

ALT = ("Two drawings of a river between two banks, flowing to the right at 1 metre per second. In the first a boat "
       "goes 100 metres upstream at 1 metre per second over the bank and comes back at 3 metres per second; the "
       "trip takes 133.3 seconds. In the second a boat crosses 100 metres to the far bank and back. A small "
       "triangle of arrows shows that it heads upstream at 2 metres per second through the water, the river adds 1 "
       "metre per second, and the boat moves straight across at 1.73 metres per second; the trip takes 115.5 "
       "seconds.")


def river(c):
    h = D * S
    c.polygon([(0, 0), (4.0, 0), (4.0, h), (0, h)], color=None, fill=tint("series1", 0.85))
    for y in (0.0, h):
        c.segment((0, y), (4.0, y), color="ink", width=ph.PART)
    c.arrow((0.15, h - 0.2), (0.75, h - 0.2), color="series1", width=style.VECTOR)
    c.label((0.75, h - 0.2), r"1\ \mathrm{m/s}", pos="right", color="series1")
    return h


def boat(c, p, angle):
    x, y = p
    a = math.radians(angle)
    u, n = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
    pts = [(x + 0.16 * u[0], y + 0.16 * u[1]), (x - 0.1 * u[0] + 0.06 * n[0], y - 0.1 * u[1] + 0.06 * n[1]),
           (x - 0.1 * u[0] - 0.06 * n[0], y - 0.1 * u[1] - 0.06 * n[1])]
    c.polygon(pts, color="ink", width=ph.PART, fill="white")


@figure("r1-01-river", size=(FULL, 2.0), panels=2, alt=ALT)
def boats(a, b):
    h = river(a)
    x0, x1 = 3.5, 3.5 - D * S
    a.arrow((x0, 0.95), (x1, 0.95), color="series2", width=1.1)
    a.label(((x0 + x1) / 2, 0.95), r"1\ \mathrm{m/s}", pos="above", color="series2")
    a.arrow((x1, 0.55), (x0, 0.55), color="series2", width=1.1)
    a.label(((x0 + x1) / 2, 0.55), r"3\ \mathrm{m/s}", pos="below", color="series2")
    boat(a, (x0 + 0.15, 0.75), 180)
    ph.dimension(a, (x0, -0.2), (x1, -0.2), r"100\ \mathrm{m}", offset=0.0)
    a.label(((x0 + x1) / 2, -0.7), r"133.3\ \mathrm{s}", pos="below")
    a.caption = "along the river"
    h = river(b)
    x = 2.4
    b.arrow((x - 0.1, 0.05), (x - 0.1, h - 0.05), color="series2", width=1.1)
    b.arrow((x + 0.1, h - 0.05), (x + 0.1, 0.05), color="series2", width=1.1)
    b.label((x + 0.1, h / 2), r"1.73\ \mathrm{m/s}", pos="right", color="series2")
    boat(b, (x - 0.4, 0.25), 120)
    o = (1.0, 0.25)
    head = (o[0] - K * W, o[1] + K * ACROSS)
    b.arrow(o, head, color="ink", width=style.VECTOR)
    b.label(((o[0] + head[0]) / 2, (o[1] + head[1]) / 2), r"2\ \mathrm{m/s}", pos="left")
    b.arrow(head, (o[0], head[1]), color="series1", width=style.VECTOR)
    b.arrow(o, (o[0], head[1]), color="series2", width=style.VECTOR)
    ph.dimension(b, (4.2, h), (4.2, 0), r"100\ \mathrm{m}", offset=0.0)
    b.label((x, -0.7), r"115.5\ \mathrm{s}", pos="below")
    b.caption = "across the river"
