"""S14, Chapter 2, fig:vel-misc-hill. A road over a hill, and the position-time graph of a cyclist on it (made up).

(a) The road rises to the top of a hill and falls on the other side; a cyclist rides from the left. The position x is
measured along the road from the start. (b) The cyclist rides up at 4 m/s for 50 s (200 m) and down at 10 m/s for
20 s (another 200 m): the graph rises the whole time, shallow and then steep. It is not a picture of the hill.
"""

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

UP_V, UP_T, DOWN_V, DOWN_T = 4.0, 50.0, 10.0, 20.0
assert UP_V * UP_T == DOWN_V * DOWN_T == 200.0

ALT = ("Two panels. (a) A side view of a road that rises in a smooth hump and falls again. A simple cyclist stands "
       "at the foot of the hill on the left, with an arrow along the road to the right. (b) A graph of position x "
       "from 0 to 400 metres against time t from 0 to 80 seconds. A straight line rises gently from 0 m at 0 s to "
       "200 m at 50 s, then more steeply to 400 m at 70 s.")


def bike(c, p, s=0.5):
    """A cyclist seen from the side: two wheels, a frame and a stick rider, with the wheels on the point p."""
    x, y = p
    r = 0.22 * s
    for dx in (-0.35 * s, 0.35 * s):
        c.circle((x + dx, y + r), r, color="ink", width=style.CTRL)
    seat, bar = (x - 0.1 * s, y + 0.62 * s), (x + 0.3 * s, y + 0.62 * s)
    c.path([(x - 0.35 * s, y + r), seat, bar, (x + 0.35 * s, y + r)], color="ink", width=style.CTRL)
    c.path([(x - 0.35 * s, y + r), (x + 0.05 * s, y + r), seat], color="ink", width=style.CTRL)
    head = (x + 0.05 * s, y + 1.25 * s)
    c.path([seat, (x + 0.02 * s, y + 1.07 * s), bar], color="ink", width=style.CURVE)
    c.path([seat, (x + 0.05 * s, y + r)], color="ink", width=style.CURVE)
    c.circle(head, 0.11 * s, color="ink", width=style.CTRL, fill="white")


@figure("s14-02-misc-hill", size=(5.1, 2.0), panels=2, share=False, alt=ALT)
def hill(a, b):
    xs = np.linspace(0, 4, 121)
    ys = 1.0 * np.exp(-((xs - 2.0) / 0.8) ** 2)
    a.region([*zip(xs, ys), (4, -0.1), (0, -0.1)], color="muted", k=0.75)
    a.path(np.stack([xs, ys], axis=1), color="ink", width=style.VECTOR)
    bike(a, (0.35, 0.0))
    a.arrow((0.9, 0.12), (1.45, 0.42), color="accent", width=style.VECTOR)
    a.view(-0.1, 4.1, -0.15, 1.5)

    f = ph.Frame(b, (0, 80), (0, 400), box=(0, 0, 3.2, 1.6))
    f.axes("t", "x", "s", "m", xticks=range(0, 81, 20), yticks=range(0, 401, 100), over=0.15)
    b.path([f(0, 0), f(UP_T, UP_V * UP_T), f(UP_T + DOWN_T, 400)], color="accent", width=style.CURVE)
