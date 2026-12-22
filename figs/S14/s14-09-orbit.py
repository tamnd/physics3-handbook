"""S14, Chapter 9, fig:wgt-orbit (not to scale). (a) Balls thrown sideways from the top of a very high tower, at 0.6,
0.8, 0.9 and 1.0 times the speed of a circular orbit at the top of the tower (radius 1.3 Earth radii): each path is an
arc of a Kepler ellipse with its far point at the tower (r = p / (1 - e cos t) from the top, p = r0 f^2, e = 1 - f^2,
GM = 1), drawn until it reaches the ground; the fastest is a circle. (b) The space station on a circular orbit, with
its velocity (open arrow, along the orbit) and its acceleration (thin arrow, toward the centre of the Earth).
"""

import math

import numpy as np
from _s14_02a import open_arrow
from _s14_03a import acc_arrow
from _s14_08a import earth

from phb.figlib import figure, style

R0 = 1.3
SPEEDS = [0.6, 0.8, 0.9, 1.0]

ALT = ("Two panels. (a) A round Earth with a very tall tower on top. From the top of the tower four paths curve to "
       "the right and down. The three slower ones end on the ground, each farther round the Earth than the one "
       "before; the fastest goes all the way round the Earth as a circle. (b) The round Earth with a circle around "
       "it, marked orbit. On the circle, at the top, a small station with an open arrow along the circle to the "
       "right, marked v, and a thin arrow down toward the centre of the Earth, marked a.")


def path(f, n=400):
    """The path of a ball thrown sideways at f times the circular speed from the top of the tower."""
    p, e = R0 * f * f, 1 - f * f
    pts = []
    for t in np.linspace(0.0, 2 * math.pi, n):
        r = p / (1 - e * math.cos(t))
        if r < 1.0:
            break
        pts.append((r * math.sin(t), r * math.cos(t)))
    return pts


@figure("s14-09-orbit", size=(5.3, 2.6), panels=2, share=True, alt=ALT)
def orbit(a, b):
    for c in (a, b):
        c.view(-1.45, 1.45, -1.35, 1.45)
    earth(a, (0.0, 0.0), r=1.0)
    a.path([(-0.03, 0.99), (-0.03, R0), (0.03, R0), (0.03, 0.99)], color="ink", width=style.CTRL, closed=True,
           fill="muted!60")
    for f in SPEEDS:
        a.path(path(f), color="accent", width=style.CURVE)

    earth(b, (0.0, 0.0), r=1.0)
    r = 1.2
    b.circle((0.0, 0.0), r, color="accent", width=style.CURVE)
    b.text((r * math.cos(math.radians(215)), r * math.sin(math.radians(215))), "orbit", pos="below left", gap=2)
    b.rounded_rect(-0.07, r - 0.035, 0.07, r + 0.035, 0.01, color="ink", width=style.CTRL, fill="muted!45")
    b.path([(-0.16, r), (0.16, r)], color="ink", width=style.CTRL)
    open_arrow(b, (0.17, r), (0.75, r), color="ink", w=0.03, head=0.11)
    b.label((0.75, r), r"\mathbf{v}", pos="right", gap=2)
    acc_arrow(b, (0.0, r - 0.06), (0.0, r - 0.5), label=r"\mathbf{a}", pos="right")
    b.point((0.0, 0.0), r=1.6)
