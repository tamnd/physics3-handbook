"""E1, Chapter 8, fig:bsv-curl-fields. (a) The rigid rotation F = (-y, x): arrows on a grid, and the same paddle wheel
drawn at three places on a circle, turned with the flow (its blades turn by the angle it has gone round). The curl
from central differences is 2 at every test point (assert). (b) F = (-y, x)/(x^2 + y^2), the shape of the field of a
long wire: arrows (capped near the centre), and the wheel at three places with the same blade directions: it goes
round but does not turn. The curl is 0 at the test points away from the origin (assert)."""

import math

import numpy as np
from _e1_08 import paddle

from phb.figlib import FULL, figure, style


def rigid(x, y):
    return np.array([-y, x])


def vortex(x, y):
    return np.array([-y, x]) / (x * x + y * y)


def curl(f, x, y, h=1e-5):
    return (f(x + h, y)[1] - f(x - h, y)[1]) / (2 * h) - (f(x, y + h)[0] - f(x, y - h)[0]) / (2 * h)


for p in ((0.3, -0.7), (1.1, 0.4), (-0.8, 0.9)):
    assert abs(curl(rigid, *p) - 2) < 1e-6 and abs(curl(vortex, *p)) < 1e-5
G = np.arange(-1.5, 1.51, 0.5)
WH = [math.radians(a) for a in (-20, 50, 120)]

ALT = ("(a) Arrows that go round the centre counterclockwise and grow longer outward, as in a turning wheel. A small "
       "paddle wheel is drawn at three places on a dashed circle; its blades turn as it goes round. (b) Arrows that "
       "go round the centre counterclockwise and grow shorter outward. The same paddle wheel at three places on a "
       "dashed circle keeps its blades in the same directions: it goes round but does not turn.")


def panel(c, f, scale, cap, turn):
    c.view(-1.85, 1.85, -1.85, 1.85)
    for x in G:
        for y in G:
            if abs(x) < 1e-9 and abs(y) < 1e-9:
                continue
            v = f(x, y) * scale
            n = float(np.linalg.norm(v))
            if n > cap:
                v = v * cap / n
            c.arrow((x - v[0] / 2, y - v[1] / 2), (x + v[0] / 2, y + v[1] / 2), color="accent", width=style.CTRL)
    c.circle((0, 0), 1.25, color="muted", width=style.CTRL, dash="dashed")
    for a in WH:
        p = (1.25 * math.cos(a), 1.25 * math.sin(a))
        paddle(c, p, r=0.2, turn=20 + (math.degrees(a) if turn else 0.0), spin=1 if turn else None)
    c.point((0, 0), color="ink", r=1.2)


@figure("e1-08-curl-fields", size=(FULL, 2.6), panels=2, alt=ALT)
def curlfields(a, b):
    panel(a, rigid, 0.22, 0.45, True)
    a.caption = r"$(-y, x)$: the wheel turns"
    panel(b, vortex, 0.2, 0.42, False)
    b.caption = r"$(-y, x)/r^2$: the wheel does not turn"
