"""M2, Chapter 4, fig:cpl-spring-pendulums. Three systems with the same equations eq:cpl-equations. (a) Two equal
pendulums from a ceiling, joined by a weak spring between their threads. (b) Two bottles on threads from one slack
string between two posts. (c) The model of both: two blocks, the outer springs k = mg/L and the coupling spring
k_c."""

import numpy as np

from _m2_04 import blocks, bottle, pendulum, sag
from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("Three parts. Part a: two pendulums hang side by side from a ceiling, and a small spring joins their threads "
       "partway down. Part b: two posts with a slack string between their tops, and two bottles hanging on threads "
       "from the string. Part c: two blocks of mass m between two walls, joined by three springs. The outer springs "
       "are labelled k, with k equal to m g over L, and the middle spring is labelled k c.")


@figure("m2-04-spring-pendulums", size=(FULL, 3.1), alt=ALT)
def spring_pendulums(c):
    c.view(0, 10.6, 0, 6.2)
    # (a) two pendulums and a spring
    yc = 5.8
    ph.ceiling(c, 0.7, 4.1, yc)
    L = 3.0
    p1, p2 = (1.6, yc), (3.2, yc)
    pendulum(c, p1, 0.0, L, r=0.17, label="m")
    pendulum(c, p2, 0.0, L, r=0.17, label="m")
    ys = yc - 1.4
    ph.spring(c, (p1[0], ys), (p2[0], ys), coils=5, width=0.18, label=r"k_\mathrm{c}")
    c.label((p2[0], yc - 1.9), "L", pos="right")
    c.text((0.2, 5.95), "(a)", pos="right")
    # (b) two bottles on a slack string between two posts
    x0, x1, yb = 5.6, 10.0, 2.3
    for x in (x0, x1):
        c.path([(x, yb), (x, 5.6)], color="ink", width=1.0)
    ph.ground(c, x0 - 0.3, x1 + 0.3, yb)
    s = sag((x0, 5.6), (x1, 5.6), 0.3)
    c.path(s, color="ink", width=0.6)
    for x in (7.0, 8.6):
        y = float(np.interp(x, s[:, 0], s[:, 1]))
        end = (x, y - 1.75)
        c.path([(x, y), end], color="ink", width=0.6)
        bottle(c, end, h=0.6, w=0.28)
    c.text((5.1, 5.95), "(b)", pos="right")
    # (c) the model
    blocks(c, 2.2, 8.4, 0.3, 0.0, 0.0, w=0.6, h=0.5, springs=("k", r"k_\mathrm{c}", "k"), coils=6, eq=False)
    c.label((9.5, 0.6), r"k = mg/L", pos="center")
    c.text((0.2, 1.4), "(c)", pos="right")
