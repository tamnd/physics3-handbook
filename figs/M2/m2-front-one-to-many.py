"""M2, front matter, fig:m2-one-to-many. The plan of the book in four drawings: one mass on a spring (Part I), two
coupled masses in their second normal mode (Chapter 4), a chain of five beads in its third mode (Chapter 5), and the
string that the chain becomes when the number of beads grows (Chapter 6), in the same third mode.

The beads of the chain sit at x_j = j L/(N + 1), j = 1 to N, with N = 5 and L = 6. In mode n their displacements are
sin(n pi x_j/L), so for n = 3 they are 1, 0, -1, 0, 1 times the amplitude, on the curve of the string mode. The
program checks this.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Four small drawings in a row. The first is one block on a spring fixed to a wall. The second is two blocks "
       "joined by three springs between two walls, with arrows that show the blocks moving in opposite directions. "
       "The third is a string with five beads, fixed at both ends, bent into one and a half waves; a dashed sine "
       "curve passes through the beads. The fourth is a smooth string in the same shape.")

L, N, MODE, AMP = 6.0, 5, 3, 0.8
XJ = [j * L / (N + 1) for j in range(1, N + 1)]
YJ = [AMP * math.sin(MODE * math.pi * x / L) for x in XJ]
assert np.allclose(np.array(YJ) / AMP, [1, 0, -1, 0, 1], atol=1e-12)
VIEW = (-0.45, L + 0.45, -1.25, 1.25)


@figure("m2-front-one-to-many", size=(FULL, 1.25), panels=4, share=True, alt=ALT)
def one_to_many(a, b, c, d):
    # (a) one mass on a spring
    ph.wall(a, 0.0, -0.55, 0.55, side="left")
    ph.spring(a, (0.0, 0.0), (3.4, 0.0), coils=7, width=0.35)
    ph.block(a, (4.0, 0.0), w=1.2, h=0.9, label="m")
    ph.ground(a, 0.0, 5.0, -0.45)
    a.caption = "$N = 1$"
    a.view(*VIEW)
    # (b) two masses, second mode: they move in opposite directions
    ph.wall(b, 0.0, -0.55, 0.55, side="left")
    ph.wall(b, L, -0.55, 0.55, side="right")
    ph.spring(b, (0.0, 0.0), (1.4, 0.0), coils=4, width=0.35)
    ph.block(b, (1.9, 0.0), w=1.0, h=0.9)
    ph.spring(b, (2.4, 0.0), (3.6, 0.0), coils=4, width=0.35)
    ph.block(b, (4.1, 0.0), w=1.0, h=0.9)
    ph.spring(b, (4.6, 0.0), (L, 0.0), coils=4, width=0.35)
    ph.ground(b, 0.0, L, -0.45)
    b.arrow((1.9, 0.75), (1.1, 0.75), color="accent", width=style.VECTOR)
    b.arrow((4.1, 0.75), (4.9, 0.75), color="accent", width=style.VECTOR)
    b.caption = "$N = 2$"
    b.view(*VIEW)
    # (c) a chain of five beads in mode 3
    xs = np.linspace(0, L, 241)
    c.path(list(zip(xs, AMP * np.sin(MODE * math.pi * xs / L))), color="muted", width=style.CONSTR, dash="dashed")
    c.path([(0.0, 0.0)] + list(zip(XJ, YJ)) + [(L, 0.0)], color="ink", width=style.VECTOR)
    for x, y in zip(XJ, YJ):
        ph.ball(c, (x, y), r=0.2, fill="accent", k=0.3)
    for x in (0.0, L):
        c.point((x, 0.0), r=2.2)
    c.caption = "$N = 5$"
    c.view(*VIEW)
    # (d) the string, the limit of many beads
    d.path(list(zip(xs, AMP * np.sin(MODE * math.pi * xs / L))), color="accent", width=style.CURVE)
    for x in (0.0, L):
        d.point((x, 0.0), r=2.2)
    d.caption = "$N \\to \\infty$"
    d.view(*VIEW)
