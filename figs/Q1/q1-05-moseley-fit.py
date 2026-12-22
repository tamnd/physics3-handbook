"""Q1, Chapter 5, fig:xry-moseley-fit. Moseley's data, data/Q1/moseley1914: the square root of the frequency of the
K-alpha lines (21 elements, dots) and of the L-alpha lines (24 elements, circles) against the atomic number, with the
least-squares line of each series, and dotted lines at the numbers 43, 61, 72 and 75 with no element known in 1914."""

import sys

sys.path.insert(0, "figs/Q1")

from _q1_05 import FIT_K, MK, lsq, moseley_l  # noqa: E402

from phb.figlib import FULL, figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("A plot of the square root of the frequency, in units of 10 to the 8 per square root of a second, from 0 to "
       "25, against the atomic number Z from 10 to 80. Twenty-one dots labelled K alpha rise steeply from Z equal "
       "to 13 to 47, close to a straight line. Twenty-four open circles labelled L alpha rise less steeply from Z "
       "equal to 40 to 79, close to a second straight line. Four vertical dotted lines at Z equal to 43, 61, 72 and "
       "75 are labelled with these numbers.")

ML = moseley_l()
FIT_L = lsq([z for _, z, _ in ML], [q for _, _, q in ML])
assert len(ML) == 24 and (ML[0][1], ML[-1][1]) == (40, 79) and (MK[0][1], MK[-1][1]) == (13, 47)
GAPS = (43, 61, 72, 75)


@figure("q1-05-moseley-fit", size=(FULL, 2.8), alt=ALT)
def moseley_fit(c):
    g = ph.Frame(c, (10, 80), (0, 25), box=(0, 0, 7.0, 3.2))
    g.axes("Z", r"\sqrt{\nu}", "", r"10^{8}\ s^{-1/2}", xticks=list(range(10, 81, 10)),
           yticks=[0, 5, 10, 15, 20, 25])
    for z in GAPS:
        c.segment(g(z, 0), g(z, 23), color="ink", width=style.CTRL, dash="dotted")
        c.label(g(z, 23), str(z), pos="above", gap=1.5)
    a, b = FIT_K[0], FIT_K[1]
    g.curve(lambda x: a + b * x, 12, 48, color="accent", n=2)
    a, b = FIT_L[0], FIT_L[1]
    g.curve(lambda x: a + b * x, 38, 80, color="accent", n=2)
    for _, z, q in MK:
        g.point(z, q, color="ink", r=1.9)
    for _, z, q in ML:
        g.point(z, q, color="ink", hollow=True, r=2.0)
    c.label(g(30, FIT_K[0] + FIT_K[1] * 30), r"\mathrm{K}\alpha", pos="above left", gap=6)
    c.label(g(66, FIT_L[0] + FIT_L[1] * 66), r"\mathrm{L}\alpha", pos="below right", gap=6)
