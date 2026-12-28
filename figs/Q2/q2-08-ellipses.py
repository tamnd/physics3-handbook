"""Q2, Chapter 8, fig:hyd-ellipses. A circle and an ellipse with the same energy, and an orbit that does not close.
"""

import math

from phb.figlib import FULL, figure, style

EXC, GAMMA, TURNS = 0.75, 0.94, 5
ALT = ("a: a circle around a dot, and a red ellipse of the same length as the diameter of the circle, with the dot close to its right end. "
       "b: a red curve like a flower: a narrow ellipse whose far end moves on by about 23 degrees in each round, so that after five rounds five long loops lie side by side.")


def orbit(phi, turn=1.0, p=1 - EXC ** 2):
    r = p / (1 + EXC * math.cos(turn * phi))
    return r * math.cos(phi), r * math.sin(phi)


@figure("q2-08-ellipses", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def ellipses(a, b):
    for c in (a, b):
        c.view(-1.95, 1.95, -1.9, 1.9)
    a.circle((0, 0), 1, color="ink", width=style.CURVE)
    ell = [orbit(math.radians(t)) for t in range(0, 361)]
    assert abs((max(x for x, _ in ell) - min(x for x, _ in ell)) - 2) < 1e-6
    a.path(ell, color="accent", width=style.CURVE)
    rose = [orbit(math.radians(t), GAMMA) for t in range(-191, int(360 / GAMMA * TURNS) - 190)]
    b.path(rose, color="accent", width=style.VECTOR)
    for c in (a, b):
        c.point((0, 0), color="ink", r=2.6)
    a.caption, b.caption = "a pure $1/r^2$", "a little more pull close in"
