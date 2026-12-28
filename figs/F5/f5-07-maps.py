"""F5, Chapter 7, fig:ham-maps. A square of states carried round the oscillator by three methods.

The oscillator H = (p^2 + q^2)/2. A square of side 0.4 centred at q = 1, p = 0 is carried by 21 steps of h = 0.3,
6.3 in time, about one period. Each method is linear on the oscillator, so the square stays a parallelogram, and its
four corners carry it. It is drawn as tinted regions after 0, 3, 6, ..., 21 steps; the first one has an ink edge. The
dashed circle of radius 1 is the exact path of its centre. (a) Euler's method, q and p from -2.9 to 2.9: the area grows
by the factor 1 + h^2 = 1.09 a step, from 0.16 to 0.16 x 6.11 = 0.977. (b) Symplectic Euler and (c) the leapfrog, q and
p from -1.5 to 1.5: the area stays 0.16 to every printed digit.
"""

import math

from _f5_07 import area, euler, leapfrog, oscillator, symplectic_euler

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

H, N, EVERY = 0.3, 21, 3
SQUARE = [(0.8, -0.2), (1.2, -0.2), (1.2, 0.2), (0.8, 0.2)]


def carry(method):
    """The corners of the square after 0, EVERY, 2 EVERY, ..., N steps."""
    out = [list(SQUARE)]
    pts = [([q], [p]) for q, p in SQUARE]
    for k in range(1, N + 1):
        for q, p in pts:
            method(oscillator, q, p, H)
        if k % EVERY == 0:
            out.append([(q[0], p[0]) for q, p in pts])
    return out


RUNS = {name: carry(m) for name, m in (("euler", euler), ("symplectic", symplectic_euler), ("leapfrog", leapfrog))}
assert f"{area(SQUARE):.2f}" == "0.16" and len(RUNS["euler"]) == 8
assert f"{area(RUNS['euler'][-1]) / area(SQUARE):.2f}" == "6.11" and f"{1.09 ** 21:.2f}" == "6.11"
assert all(abs(area(s) - 0.16) < 1e-12 for k in ("symplectic", "leapfrog") for s in RUNS[k])

ALT = ("Three panels of the phase plane, q across and p up, each with a dashed circle of radius 1 about the origin. "
       "A small square with a black edge sits on the right of each circle at q = 1. Seven more tinted four-sided "
       "patches follow it clockwise round the origin, one every 45 degrees or so. Left, on a larger scale from -2.9 "
       "to 2.9: the patches move outwards along a spiral and grow, the last one near q = 2.5, about two and a half "
       "times as wide as the first. Middle, from -1.5 to 1.5: the patches keep their size and are sheared into "
       "slanted shapes, following a slightly tilted oval close to the circle. Right, on the same scale: the patches "
       "keep their size and follow the circle closely, the last one almost on top of the first.")


def panel(c, name, span, caption):
    g = ph.Frame(c, (-span, span), (-span, span), box=(0, 0, 1.55, 1.55))
    t = [-2, 0, 2] if span > 2 else [-1, 0, 1]
    g.axes("q", "p", "", "", xticks=t, yticks=t, grid=False, xat=-span, yat=-span)
    circle = [(math.cos(k * math.pi / 64), math.sin(k * math.pi / 64)) for k in range(128)]
    c.path(g.pts([x for x, _ in circle], [y for _, y in circle]), color="ink", width=style.CONSTR, dash="dashed",
           closed=True)
    for i, s in enumerate(RUNS[name]):
        c.region(g.pts([q for q, _ in s], [p for _, p in s]), edge="ink" if i == 0 else "accent",
                 width=style.CTRL)
    c.caption = caption


@figure("f5-07-maps", size=(FULL, 2.1), panels=3, share=False, alt=ALT)
def maps_fig(a, b, c):
    panel(a, "euler", 2.9, "Euler")
    panel(b, "symplectic", 1.5, "symplectic Euler")
    panel(c, "leapfrog", 1.5, "leapfrog")
