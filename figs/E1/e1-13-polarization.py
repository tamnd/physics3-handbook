"""E1, Chapter 13, fig:emw-polarization. The path of the tip of E at one point, seen with the wave coming toward you.

E_x = cos(wt), E_y = (E0y/E0x) cos(wt + delta) at z = 0 (signs as in eq:emw-two-components with z = 0: the phase is
-wt). (a) delta = 0, E0y/E0x = 0.6: a line. (b) delta = 90 deg, equal amplitudes: E = (cos wt, sin wt), a circle
gone round against the clock. (c) delta = 60 deg, E0y/E0x = 0.7: an ellipse. (d) Unpolarized: a polarization that
changes at random; drawn as short pieces of ellipses with random shapes and directions, from a fixed seed.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style

T = np.linspace(0, 2 * math.pi, 200)


def tip(ry, delta):
    """The tip of E at z = 0, phase -wt."""
    return np.stack([np.cos(-T), ry * np.cos(-T + delta)], axis=1)


circle = tip(1.0, math.pi / 2)
# against the clock: from (1, 0) the tip goes toward +y
assert circle[5, 1] > 0

rng = np.random.default_rng(13)
pieces = []
for _ in range(9):
    a, ry, d, th = rng.uniform(0.4, 1.0), rng.uniform(0, 1), rng.uniform(0, math.pi), rng.uniform(0, math.pi)
    t = np.linspace(0, rng.uniform(1.0, 2.5), 60) + rng.uniform(0, 6.3)
    p = np.stack([a * np.cos(t), a * ry * np.cos(t + d)], axis=1)
    rot = np.array([[math.cos(th), -math.sin(th)], [math.sin(th), math.cos(th)]])
    pieces.append(p @ rot.T)

ALT = ("Four small square panels, each with an x axis to the right and a y axis up. In the first, the tip of the "
       "field moves back and forth on a straight line through the origin, tilted up to the right. In the second it "
       "goes round a circle, with an arrow that shows the turn against the clock. In the third it goes round a tilted "
       "ellipse. In the fourth, many short curved pieces in all directions show a direction that changes at random.")


def frame(c):
    c.view(-1.35, 1.35, -1.35, 1.35)
    c.arrow((-1.2, 0), (1.25, 0), color="muted", width=style.AXIS)
    c.arrow((0, -1.2), (0, 1.25), color="muted", width=style.AXIS)
    c.label((1.25, 0), "x", pos="below", size="small")
    c.label((0, 1.25), "y", pos="left", size="small")


@figure("e1-13-polarization", size=(FULL, 1.65), panels=4, alt=ALT)
def polarization(a, b, c, d):
    for k in (a, b, c, d):
        frame(k)
    line = tip(0.6, 0.0)
    a.curve(line, color="accent")
    a.arrow((0, 0), (1, 0.6), color="ink", width=style.VECTOR)
    a.label((1, 0.6), "\\mathbf{E}", pos="above")
    a.caption = "linear"
    b.curve(circle, color="accent")
    b.arrow(circle[30], circle[38], color="accent", width=style.CURVE)
    b.arrow((0, 0), circle[25], color="ink", width=style.VECTOR)
    b.caption = "circular"
    ell = tip(0.7, math.pi / 3)
    c.curve(ell, color="accent")
    c.arrow(ell[30], ell[38], color="accent", width=style.CURVE)
    c.caption = "elliptical"
    for p in pieces:
        d.curve(p, color="accent", width=style.VECTOR)
    d.caption = "unpolarized"
