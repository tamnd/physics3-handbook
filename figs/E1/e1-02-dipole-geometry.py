"""E1, Chapter 2, fig:efl-dipole-geometry. A dipole: +q at z = d/2 and -q at z = -d/2, with the moment p from -q to
+q. (a) On the axis at z = 2.5d: E+ (up, kq/(2d)^2) is larger than E- (down, kq/(3d)^2); the sum points along p.
(b) On the bisector at y = 2d: E+ and E- have the same size; their parts along y cancel and their parts along z add
to a field against p. Computed with k = 1, d = 1."""

import numpy as np

from _e1_02 import charge, field

from phb.figlib import WIDE, figure

ALT = ("Two panels with a dipole drawn upright: a positive charge above a negative charge, a distance d apart, and "
       "an arrow p from the negative to the positive charge. In the first panel, at a point on the axis above the "
       "dipole, a long arrow points up and a shorter arrow points down; their sum points up, along p. In the second "
       "panel, at a point to the right on the bisector, one arrow points away from the positive charge and one "
       "toward the negative charge; their sum points straight down, against p.")

QP, QM = (1.0, (0.0, 0.5)), (-1.0, (0.0, -0.5))


def dipole(c):
    c.segment((0, -0.5), (0, 0.5), color="muted", width=0.5)
    c.arrow((0.0, -0.32), (0.0, 0.32), color="ink", width=1.0)
    c.label((0.0, 0.0), r"\mathbf{p}", pos="left", gap=3)
    charge(c, QP[1], 1, r=0.13, label="+q", pos="left")
    charge(c, QM[1], -1, r=0.13, label="-q", pos="left")


@figure("e1-02-dipole-geometry", size=(WIDE, 2.6), panels=2, alt=ALT)
def geometry(a, b):
    s = 4.0
    a.view(-1.4, 1.6, -0.9, 4.0)
    dipole(a)
    p = np.array([0.0, 2.5])
    ep, em = s * field([QP], p), s * field([QM], p)
    assert abs(ep[1] - s / 4) < 1e-12 and abs(em[1] + s / 9) < 1e-12
    a.segment((0, 0.5), p, color="muted", width=0.4, dash="dashed")
    a.arrow(p, p + ep, label=r"\mathbf{E}_+", pos="left")
    a.arrow(p, p + em, label=r"\mathbf{E}_-", pos="left")
    a.arrow(p + np.array([0.3, 0]), p + np.array([0.3, 0]) + ep + em, color="accent", width=1.2,
            label=r"\mathbf{E}", pos="right")
    a.point(p, label="P", pos="below right")
    a.brace((0.95, 2.5), (0.95, 0.0), label="z")
    s = 5.0
    b.view(-0.9, 3.6, -2.0, 1.6)
    dipole(b)
    p = np.array([2.0, 0.0])
    ep, em = s * field([QP], p), s * field([QM], p)
    assert abs((ep + em)[0]) < 1e-12 and (ep + em)[1] < 0
    b.segment((0, 0.5), p, color="muted", width=0.4, dash="dashed")
    b.segment((0, -0.5), p, color="muted", width=0.4, dash="dashed")
    b.segment((0, 0), p, color="muted", width=0.4, dash="dotted")
    b.arrow(p, p + ep, label=r"\mathbf{E}_+", pos="right")
    b.arrow(p, p + em, label=r"\mathbf{E}_-", pos="below")
    b.arrow(p, p + ep + em, color="accent", width=1.2, label=r"\mathbf{E}", pos="right")
    b.point(p, label="P", pos="above right")
    b.brace((0.0, 0.15), (2.0, 0.15), label="y")
