"""Q2, Chapter 7, fig:agm-dots. The states of the layer n3 = 1 as dots, and the number of all states below R^2 units.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_07 import below  # noqa: E402

RED = [(i, j) for i in range(1, 13) for j in range(1, 13) if i * i + j * j + 1 <= 100]
assert len(RED) == 67 and round(math.pi * 1000 / 6) == 524
SUMS = sorted({i * i + j * j + k * k for i in range(1, 13) for j in range(1, 13) for k in range(1, 13)})
SUMS = [s for s in SUMS if s <= 144]
ALT = ("Picture a: a square grid with a dot at each crossing, n1 across and n2 up, from 1 to 11. An arc with the radius 10 "
       "cuts off the lower left part. Its 67 dots are red and the others grey. Picture b: a graph of the number of states "
       "against R from 0 to 12. Black stairs rise to 731, and a red curve runs above them to 905.")
assert below(144) == 731 and round(math.pi * 1728 / 6) == 905


@figure("q2-07-dots", size=(FULL, 2.75), panels=2, share=False, alt=ALT)
def dots(a, b):
    g = ph.Frame(a, (0, 11.6), (0, 11.6), box=(0, 0, 4.2, 4.2))
    for i in range(12):
        a.segment(g(i + 0.5, 0.5), g(i + 0.5, 11.5), color="light", width=style.GRID)
        a.segment(g(0.5, i + 0.5), g(11.5, i + 0.5), color="light", width=style.GRID)
    g.axes("n_1", "n_2", "", "", xticks=[0, 2, 4, 6, 8, 10], yticks=[2, 4, 6, 8, 10], over=(0.08, 0.08))
    r = math.sqrt(99)
    a.path([g(r * math.cos(math.radians(t)), r * math.sin(math.radians(t))) for t in range(91)], color="ink", width=style.VECTOR)
    for i in range(1, 12):
        for j in range(1, 12):
            a.point(g(i, j), color="accent" if (i, j) in RED else "muted", r=1.5)
    h = ph.Frame(b, (0, 12), (0, 950), box=(0, 0, 4.4, 4.2))
    h.axes("R", "N", "", "", xticks=[0, 4, 8, 12], yticks=[200, 400, 600, 800], over=(0.1, 0.08))
    stairs, last = [h(0, 0)], 0
    for s in SUMS:
        n = below(s)
        stairs += [h(math.sqrt(s), last), h(math.sqrt(s), n)]
        last = n
    b.path(stairs, color="ink", width=style.VECTOR)
    h.curve(lambda x: math.pi * x ** 3 / 6, n=120, color="accent")
    a.caption, b.caption = "one layer", "all layers"
