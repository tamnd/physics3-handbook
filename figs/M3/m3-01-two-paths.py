"""M3, Chapter 1, fig:cns-two-paths. Two paths of a rolling coin of radius 11.6 mm from A to B, 0.30 m apart, seen
from above. Path 1 is straight; path 2 is the same line with one loop of radius 5.0 cm. The coin, a thin bar seen
from above, starts and ends with the same heading on both paths. It turns 0.30/0.0116/(2 pi) = 4.12 times on path 1
and (0.30 + 2 pi 0.05)/0.0116/(2 pi) = 8.43 times on path 2."""

import math

import numpy as np

from phb.figlib import FULL, figure, style

S = 4.0 / 0.30                       # units of the drawing for one metre
RC, LOOP, AB = 0.0116, 0.050, 0.30
assert abs(AB / RC / (2 * math.pi) - 4.12) < 0.005
assert abs((AB + 2 * math.pi * LOOP) / RC / (2 * math.pi) - 8.43) < 0.005

ALT = ("Two rows, seen from above. In the upper row a straight line runs from A to B, marked path 1, 4.12 turns. "
       "In the lower row the line runs from A toward B but makes one round loop on the way, and is marked path 2, "
       "8.43 turns. A small bar, the coin seen from above, lies along the line at each A and each B.")


def coin(c, p):
    c.path([(p[0] - RC * S, p[1]), (p[0] + RC * S, p[1])], color="ink", width=2.4)


@figure("m3-01-two-paths", size=(0.9 * FULL, 2.2), alt=ALT)
def two_paths(c):
    c.view(-0.5, 5.75, -0.35, 2.45)
    y1, y2 = 2.0, 0.0
    L, r = AB * S, LOOP * S
    c.path([(0, y1), (L, y1)], color="accent", width=style.CURVE)
    c.arrow((L / 2 - 0.2, y1), (L / 2 + 0.2, y1), color="accent", width=style.CURVE)
    x0 = 0.45 * L
    a = np.linspace(-math.pi / 2, 1.5 * math.pi, 120)
    loop = [(x0 + r * math.cos(t), y2 + r + r * math.sin(t)) for t in a]
    c.path([(0, y2)] + loop + [(L, y2)], color="accent", width=style.CURVE)
    c.arrow((x0 + r - 0.01, y2 + r - 0.15), (x0 + r - 0.01, y2 + r + 0.05), color="accent", width=style.CURVE)
    c.arrow((0.75 * L - 0.2, y2), (0.75 * L + 0.2, y2), color="accent", width=style.CURVE)
    for y, name, turns in ((y1, "path 1", "4.12 turns"), (y2, "path 2", "8.43 turns")):
        coin(c, (0, y))
        coin(c, (L, y))
        c.label((0, y), "A", pos="below", gap=4)
        c.label((L, y), "B", pos="below", gap=4)
        c.text((0, y), name, pos="above right", gap=6)
        c.text((L, y), turns, pos="right", gap=16)
