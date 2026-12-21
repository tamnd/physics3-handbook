"""F3, Chapter 7, fig:lsi-normal. The normal of a surface and its two choices.

(a) A flat surface seen edge on in a uniform field F that goes up and to the right at 60 degrees to the surface. With
the normal n_1 up, F . n_1 > 0 and the flux is positive; with n_2 = -n_1 down, it is negative, of the same size
(asserted). (b) A closed surface seen in cut, with the outward normal at eight points, in the same field: on the left
part the field goes in (F . n < 0), on the right part it goes out (F . n > 0).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style

F = np.array([math.cos(math.radians(60)), math.sin(math.radians(60))])
assert F @ np.array([0, 1]) > 0 and abs(F @ np.array([0, 1]) + F @ np.array([0, -1])) < 1e-15

ALT = ("(a) A flat surface seen edge on as a horizontal segment, with parallel arrows of a field going up and to the "
       "right through it. A normal arrow n1 points up from the surface and another, n2, points down. (b) A closed "
       "curve like an egg, a closed surface seen in cut, with eight short arrows that point out of it at right angles. "
       "The same field arrows pass through it: they go in on the lower left and come out on the upper right.")


def blob(t):
    r = 1.0 + 0.18 * math.cos(2 * t) + 0.08 * math.sin(3 * t)
    return np.array([1.2 * r * math.cos(t), 0.85 * r * math.sin(t)])


@figure("f3-07-normal", size=(FULL, 2.0), panels=2, alt=ALT)
def normal(a, b):
    a.view(-1.5, 1.5, -1.1, 1.1)
    for x0 in np.arange(-1.4, 0.81, 0.45):
        p = np.array([x0, -0.9])
        a.path([p, p + 2.0 * F], color="muted", width=style.CONSTR, arrow="->")
    a.path([(-1.0, 0), (1.0, 0)], color="ink", width=2.0)
    a.path([(0.25, 0), (0.25, 0.65)], color="accent", width=style.VECTOR, arrow="->")
    a.path([(-0.25, 0), (-0.25, -0.65)], color="ink", width=style.VECTOR, arrow="->")
    a.label((0.25, 0.65), r"\hat{\mathbf{n}}_1", pos="right", color="accent", gap=2)
    a.label((-0.25, -0.65), r"\hat{\mathbf{n}}_2", pos="left", gap=2)
    a.label((-1.3, 0.85), r"\mathbf{F}", pos="center")
    a.caption = "two choices"

    b.view(-1.9, 1.9, -1.3, 1.3)
    for x0 in np.arange(-2.2, 0.61, 0.5):
        p = np.array([x0, -1.25])
        b.path([p, p + 2.7 * F], color="muted", width=style.CONSTR, arrow="->")
    ts = np.linspace(0, 2 * math.pi, 241)
    b.path([blob(t) for t in ts], color="ink", width=style.CURVE, closed=True)
    for k in range(8):
        t = 2 * math.pi * k / 8 + 0.2
        p = blob(t)
        d = blob(t + 1e-4) - blob(t - 1e-4)
        n = np.array([d[1], -d[0]]) / math.hypot(*d)
        b.path([p, p + 0.38 * n], color="accent" if n @ F > 0 else "ink", width=style.VECTOR, arrow="->")
    b.label(blob(0.2 + math.pi / 4) * 1.3, r"\hat{\mathbf{n}}", pos="above right", color="accent", gap=1)
    b.caption = "outward on a closed surface"
