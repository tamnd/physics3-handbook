"""E1, Chapter 2, fig:efl-plane. (a) An infinite plane with charge density sigma > 0, seen edge on: the field lines
leave it at right angles on both sides, evenly spaced at every distance, so E = sigma/2eps0 does not change with the
distance. (b) Two parallel planes with +sigma and -sigma: the fields add between them to sigma/eps0 and cancel
outside."""

import numpy as np

from phb.figlib import WIDE, figure

ALT = ("Two panels. In the first, a positively charged plane is seen edge on as a vertical line; evenly spaced "
       "arrows leave it at right angles to the left and to the right, all of the same length. In the second, two "
       "parallel planes, positive on the left and negative on the right, have evenly spaced arrows from the positive "
       "to the negative plane between them, twice as close as in the first panel, and no arrows outside.")


@figure("e1-02-plane", size=(WIDE, 2.2), panels=2, alt=ALT)
def plane(a, b):
    ys = np.linspace(-1.6, 1.6, 7)
    a.view(-2.2, 2.2, -2.1, 2.1)
    a.segment((0, -2.0), (0, 2.0), color="accent", width=2.4)
    for y in ys:
        a.path([(0.05, y), (2.0, y)], color="ink", width=0.6)
        a.path([(-0.05, y), (-2.0, y)], color="ink", width=0.6)
        a.arrow((1.0, y), (1.15, y), width=0.6)
        a.arrow((-1.0, y), (-1.15, y), width=0.6)
    a.label((1.1, 1.6), r"\sigma/2\varepsilon_0", pos="above", gap=4)
    a.label((-1.1, 1.6), r"\sigma/2\varepsilon_0", pos="above", gap=4)
    a.label((0, -2.0), r"+\sigma", pos="below", gap=2)
    # sigma/eps0 between the planes is twice sigma/2eps0: twice as many lines, 14, at half the spacing of (a)
    yb = np.linspace(-1.6 - 0.4 / 3, 1.6 + 0.4 / 3, 14)
    assert abs((yb[1] - yb[0]) - (ys[1] - ys[0]) / 2) < 1e-12
    b.view(-2.2, 2.2, -2.1, 2.1)
    b.segment((-0.8, -2.0), (-0.8, 2.0), color="accent", width=2.4)
    b.segment((0.8, -2.0), (0.8, 2.0), color="ink", width=2.4)
    for y in yb:
        b.path([(-0.75, y), (0.75, y)], color="ink", width=0.6)
        b.arrow((-0.05, y), (0.1, y), width=0.6)
    b.label((-0.8, -2.0), r"+\sigma", pos="below", gap=2)
    b.label((0.8, -2.0), r"-\sigma", pos="below", gap=2)
    b.label((0.0, yb[-1]), r"\sigma/\varepsilon_0", pos="above", gap=4)
    b.label((-1.5, 0.0), r"\mathbf{E} = 0", pos="center", gap=0)
    b.label((1.5, 0.0), r"\mathbf{E} = 0", pos="center", gap=0)
