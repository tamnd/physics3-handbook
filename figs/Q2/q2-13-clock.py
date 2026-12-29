"""Q2, Chapter 13, fig:tdp-clock. A fountain of caesium atoms, and the fringe in the middle of its pattern.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_13 import near  # noqa: E402

G, H = 9.81, 0.31
WAIT = 2 * math.sqrt(2 * H / G)
assert near(WAIT, 0.50, 2)
ALT = ("Picture a: a cloud of atoms flies up along a dashed line, through a box marked microwaves, reaches a height of 31 centimetres above the box and falls back "
       "through it. Below the box an arrow points up on the left and down on the right. Picture b: the probability of state 2 against the difference of the frequency from minus 3 to 3 hertz. "
       "It has tops with the height 1 at minus 2, 0 and 2 and falls to 0 at the odd numbers. A double arrow at one half shows a width of 1 hertz.")


@figure("q2-13-clock", size=(FULL, 2.9), panels=2, share=False, ratios=(2, 3), alt=ALT)
def clock(a, b):
    top = 3.1  # one unit of the picture is 10 cm
    a.region([(-1.15, -0.5), (1.15, -0.5), (1.15, 0), (-1.15, 0)], color="accent", k=0.8, edge="accent")
    a.text((1.15, -0.25), "microwaves", pos="right", color="accent", gap=4)
    way = [(0.45 * t, top - (top + 1.1) * t * t) for t in [-1 + k / 20 for k in range(41)]]
    a.path(way, color="ink", width=style.VECTOR, dash="dashed")
    for s, (p, q) in ((-1, (0, 3)), (1, (37, 40))):
        a.arrow(way[p], way[q], color="ink", width=style.CURVE)
    for x, y in ((-0.45, -1.4), (-0.56, -1.3), (-0.34, -1.32), (-0.5, -1.22), (-0.4, -1.5), (-0.55, -1.47), (-0.32, -1.45)):
        a.point((x, y), color="ink", r=1.2)
    a.text((-0.65, -1.4), "atoms", pos="left", gap=4)
    ph.dimension(a, (0.9, top), (0.9, 0), r"31\,\mathrm{cm}")
    a.segment((0.05, top), (0.95, top), color="muted", width=style.CONSTR)
    a.view(-1.9, 2.9, -1.7, 3.3)
    f = ph.Frame(b, (-3, 3), (0, 1.1), box=(0, 0, 5.2, 3.2))
    f.axes(r"f - f_0", "P_2", "Hz", "", xticks=range(-3, 4), yticks=(0, 0.5, 1), over=(0.2, 0.15))
    f.curve(lambda x: math.cos(math.pi * x * 0.5) ** 2, color="ink", n=240)
    b.arrow(f(-0.5, 0.5), f(0.5, 0.5), color="accent", width=style.VECTOR, both=True)
    b.label(f(0, 0.5), r"1\,\mathrm{Hz}", pos="below", color="accent", gap=4)
    a.caption, b.caption = "the fountain", "the middle fringe"
