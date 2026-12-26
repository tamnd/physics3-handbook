"""Q1, Chapter 11, fig:dbw-two-slit. A model of the density of electrons on a screen behind two slits, in units of
the drawing: each slit alone gives the hump |psi_j|^2 = exp(-((x -+ 0.5)/1.0)^2), and the two waves differ in phase
by 2 pi x/0.35, so that with both slits open the density is |psi_1|^2 + |psi_2|^2 + 2 |psi_1| |psi_2| cos(2 pi
x/0.35), fringes 0.35 apart. (a) One slit at a time: the two humps, dashed. (b) Both slits open: the fringes.
(c) Both open with a detector that records the slit of each electron: the sum of the two humps. The program checks
that the fringe pattern and the sum carry the same total and that the dark fringe nearest the middle falls below 1
percent of the peak.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Three panels of the probability density against the position on the screen, with the same axes. Panel a, "
       "one slit at a time: two broad humps, one for each slit, side by side and overlapping, drawn as dashed "
       "curves. Panel b, both slits: a curve with many narrow peaks under a broad envelope, falling nearly to zero "
       "between the peaks near the middle. Panel c, both slits with a which-path detector: one smooth broad curve, "
       "the sum of the two humps of panel a, with no fringes.")

S = 0.35


def p1(x):
    return math.exp(-((x - 0.5) / 1.0) ** 2)


def p2(x):
    return math.exp(-((x + 0.5) / 1.0) ** 2)


def both(x):
    return p1(x) + p2(x) + 2 * math.sqrt(p1(x) * p2(x)) * math.cos(2 * math.pi * x / S)


def mixed(x):
    return p1(x) + p2(x)


XS = [-3 + 6 * i / 3000 for i in range(3001)]
assert abs(sum(both(x) for x in XS) - sum(mixed(x) for x in XS)) < 0.01 * sum(mixed(x) for x in XS)
assert both(S / 2) < 0.01 * both(0)


def frame(c):
    g = ph.Frame(c, (-3, 3), (0, 3.2), box=(0, 0, 1.9, 1.7))
    g.axes("x", "P", xticks=(-3, 0, 3), yticks=(0,), xticklabels=("", "0", ""), yticklabels=("0",), grid=False)
    return g


@figure("q1-11-two-slit", size=(FULL, 2.1), panels=3, share=True, alt=ALT)
def two_slit(a, b, c):
    g = frame(a)
    g.curve(p1, -3, 3, color="accent", dash="dashed", n=200)
    g.curve(p2, -3, 3, color="ink", dash="dashed", n=200)
    a.caption = "one slit at a time"
    h = frame(b)
    h.curve(both, -3, 3, color="accent", n=1200)
    b.caption = "both slits"
    k = frame(c)
    k.curve(mixed, -3, 3, color="accent", n=200)
    c.caption = "which-path detector"
