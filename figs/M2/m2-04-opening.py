"""M2, Chapter 4, fig:cpl-opening. Two equal pendulums (bottles on threads of 1 m) hang from one slack string tied
between the backs of two chairs. Pendulum 1 starts with a swing and pendulum 2 at rest. Below the floor, the swing
of each pendulum is drawn with time going down, as a trail of sand from a leaking bob on a floor that moves at a
steady speed: x1(t) and x2(t) of eq:cpl-beats with the coupling ratio 1/12, so that one beat period holds about 12
swings. The trails run for one beat period T_b."""

import math

import numpy as np

from _m2_04 import bottle, chair, motion, pendulum_modes, sag
from phb.figlib import FULL, figure

ALT = ("Two chairs stand back to back at the two sides, and a slack string hangs between the tops of their backs. "
       "Two bottles hang on equal threads from the string. Bottle 1 is pulled aside, and bottle 2 hangs straight. "
       "Under each bottle a wavy trail runs down the page, with time going down. The trail of bottle 1 starts wide, "
       "narrows to a line halfway down, and grows wide again at the bottom. The trail of bottle 2 starts as a line, "
       "is widest halfway down, and is a line again at the bottom. A brace beside the trails marks one beat period.")

EPS = 1 / 12


@figure("m2-04-opening", size=(FULL, 3.4), alt=ALT)
def opening(c):
    c.view(0, 10.6, 0, 6.8)
    floor = 3.95
    c.path([(0.2, floor), (10.4, floor)], color="ink", width=0.6)
    top1 = chair(c, 0.9, floor, h=2.6, w=0.6, facing=1)
    top2 = chair(c, 9.7, floor, h=2.6, w=0.6, facing=-1)
    s = sag(top1, top2, 0.35)
    c.path(s, color="ink", width=0.6)
    L = 1.25
    xs = (3.9, 6.6)
    for i, x in enumerate(xs):
        y = float(np.interp(x, s[:, 0], s[:, 1]))
        dx = 0.42 if i == 0 else 0.0
        ang = math.degrees(math.asin(dx / L))
        end = (x + dx, y - math.sqrt(L * L - dx * dx))
        c.path([(x, y), end], color="ink", width=0.6)
        bottle(c, end, h=0.55, w=0.26, angle=ang)
        c.label((end[0] + 0.28, end[1] - 0.3), str(i + 1), pos="right")
    # the trails, one beat period from y0 down to y1
    w1, w2 = pendulum_modes(1.0, EPS)
    Tb = 2 * math.pi / (w2 - w1)
    t = np.linspace(0, Tb, 2400)
    x1, x2 = motion(t, 1.0, 0.0, w1, w2)
    y0, y1, amp = 3.6, 0.35, 0.85
    ys = y0 + (y1 - y0) * t / Tb
    for x, d in zip(xs, (x1, x2), strict=True):
        c.path([(x, y0 + 0.1), (x, y1 - 0.1)], color="muted", width=0.4, dash="dotted")
        c.path(np.stack([x + amp * d, ys], axis=1), color="ink", width=0.6)
    c.arrow((2.4, y0), (2.4, y1), color="ink", width=0.6, label="t", pos="left", at=0.5)
    c.brace((8.0, y0), (8.0, y1), r"T_\mathrm{b}")
