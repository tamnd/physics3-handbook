"""E1, Chapter 5, fig:cap-shapes. Three capacitors. Left: two parallel plates of area A at the distance d, in a side
view, with +Q on the upper plate, -Q on the lower and the uniform field between. Middle: a lone sphere of radius R.
Right: a coaxial cable end on, a wire of radius a with +Q inside a tube of radius b with -Q, and the radial field
between them."""

import math

import numpy as np

from phb.figlib import FULL, figure, tint
from phb.figlib import physics as ph

ALT = ("Three drawings. Left: two horizontal plates, the upper one with plus signs and the lower one with minus "
       "signs, arrows of the field pointing down between them, the gap d and the area A marked. Middle: a sphere "
       "with plus signs and its radius R. Right: the end of a coaxial cable, a small tinted disc, the wire, at "
       "the centre of a ring, the tube, with minus signs on the inner side of the ring. Arrows of the field point "
       "out from the disc to the ring. Two radius lines mark the radius a of the disc and the radius b of the "
       "ring.")


@figure("e1-05-shapes", size=(FULL, 1.6), alt=ALT)
def shapes(c):
    c.view(-0.4, 7.4, -0.55, 1.75)
    # parallel plates
    x0, x1, yt, yb = 0.0, 1.8, 1.1, 0.2
    c.segment((x0, yt), (x1, yt), color="accent", width=2.2)
    c.segment((x0, yb), (x1, yb), color="ink", width=2.2)
    for x in np.linspace(0.15, 1.65, 6):
        c.label((x, yt), "+", pos="above", gap=1.5, color="accent", size="footnotesize", tick=True)
        c.label((x, yb), "-", pos="below", gap=1.5, size="footnotesize", tick=True)
    for x in (0.3, 0.9, 1.5):
        c.arrow((x, yt - 0.1), (x, yb + 0.1), color="ink", width=0.6)
    ph.dimension(c, (x1 + 0.25, yb), (x1 + 0.25, yt), "d")
    c.label((x0, yt + 0.35), "A", pos="right")
    # a lone sphere
    ctr, r = np.array([3.4, 0.65]), 0.7
    c.circle(ctr, r, color="ink", width=1.2, fill=tint("muted", 0.9))
    for k in range(12):
        t = 2 * math.pi * (k + 0.5) / 12
        c.label(ctr + (r - 0.12) * np.array([math.cos(t), math.sin(t)]), "+", pos="center", gap=0,
                color="accent", size="footnotesize", tick=True)
    c.segment(ctr, ctr + r * np.array([math.cos(0.6), math.sin(0.6)]), color="ink", width=0.6)
    c.label(ctr + 0.4 * r * np.array([math.cos(0.6), math.sin(0.6)]), "R", pos="below right", gap=1)
    # a coaxial cable end on
    ctr, a, b = np.array([6.0, 0.65]), 0.2, 0.75
    c.circle(ctr, b, color="ink", width=2.0)
    c.circle(ctr, a, color="accent", width=1.0, fill=tint("accent", 0.75))
    for k in range(8):
        t = 2 * math.pi * (k + 0.25) / 8
        u = np.array([math.cos(t), math.sin(t)])
        c.arrow(ctr + (a + 0.08) * u, ctr + (b - 0.1) * u, color="ink", width=0.6)
        t = 2 * math.pi * (k + 0.75) / 8
        u = np.array([math.cos(t), math.sin(t)])
        c.label(ctr + (b - 0.11) * u, "-", pos="center", gap=0, size="footnotesize", tick=True)
    c.segment(ctr, ctr + np.array([b, 0.0]), color="ink", width=0.6)
    c.label(ctr + np.array([0.62 * b, 0.0]), "b", pos="below", gap=1)
    c.segment(ctr, ctr + np.array([-a, 0.0]), color="ink", width=0.6)
    t = 2 * math.pi * 15 / 32                # between the arrows at 146 and 191 degrees
    c.label(ctr + 0.33 * np.array([math.cos(t), math.sin(t)]), "a", pos="center")
