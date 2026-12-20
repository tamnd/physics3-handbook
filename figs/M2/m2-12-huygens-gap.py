"""M2, Chapter 12, fig:itf-huygens-gap. Huygens' construction. (a) Each point of a plane wavefront (a row of dots) is
the source of a small wavelet; after a time t each wavelet is a half circle of radius v t, and the new wavefront is
the line that touches them all (their envelope, the accent), v t ahead. (b) A wall with a gap: only the points in the
gap send wavelets forward. Their envelope is flat across the gap and bends round each edge as a quarter circle about
the edge, so the wave moves into the space behind the wall on both sides. Not to scale for any one wave."""

import math

import numpy as np

from phb.figlib import FULL, figure, style

ALT = ("Two panels. Left: a straight horizontal wavefront with seven dots on it. Each dot has a grey half circle of "
       "the same radius, and a red straight line above touches the tops of all the half circles: the new "
       "wavefront. An arrow shows that the wave moves up. Right: a wall with a gap. A plane wave arrives from below. "
       "Five dots in the gap send grey half circles forward, and the red envelope is flat across the gap and curves "
       "down round each edge of the gap into the space behind the wall.")

RW = 0.75      # the radius v t of the wavelets


@figure("m2-12-huygens-gap", size=(FULL, 2.1), panels=2, alt=ALT)
def huygens(a, b):
    xs = np.linspace(-1.5, 1.5, 7)
    a.path([(-1.75, 0), (1.75, 0)], color="ink", width=style.VECTOR)
    for x in xs:
        a.arc((x, 0), RW, 0, 180, color="muted", width=style.CONSTR)
        a.point((x, 0), color="ink", r=1.9)
    a.path([(-1.75, RW), (1.75, RW)], color="accent", width=style.CURVE)
    a.arrow((1.95, 0.05), (1.95, RW - 0.05), color="ink", width=style.VECTOR, label="vt", pos="right", at=0.5)
    a.text((-1.75, 0), "wavefront", pos="below right", gap=3)
    a.text((-1.75, RW), "new wavefront", pos="above right", color="accent", gap=3)
    a.caption = "a free wavefront"
    h = 0.5 * 0.9         # half of the gap
    for x0, x1 in ((-2.0, -h), (h, 2.0)):
        b.path([(x0, -0.14), (x1, -0.14), (x1, 0.0), (x0, 0.0)], color="ink", width=style.VECTOR, closed=True,
               fill="light")
    for y in (-0.35, -0.7):
        b.path([(-1.9, y), (1.9, y)], color="muted", width=style.CTRL)
    b.arrow((-1.6, -0.68), (-1.6, -0.37), color="muted", width=style.CTRL)
    for x in np.linspace(-h, h, 5):
        b.arc((x, 0), RW, 0, 180, color="muted", width=style.CONSTR)
        b.point((x, 0), color="ink", r=1.9)
    env = [*[(h + RW * math.cos(t), RW * math.sin(t)) for t in np.radians(np.linspace(0, 90, 40))],
           *[(-h + RW * math.cos(t), RW * math.sin(t)) for t in np.radians(np.linspace(90, 180, 40))]]
    b.path(env, color="accent", width=style.CURVE)
    b.text((1.95, 0.0), "wall", pos="above left", gap=3)
    b.caption = "a gap in a wall"
