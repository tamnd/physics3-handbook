"""M1, Chapter 7, fig:sticky-loss-vs-mass-ratio. The fraction m2/(m1 + m2) of the kinetic energy lost in a perfectly
inelastic collision with body 2 at rest (eq:sticky-energy-ratio), against m2/m1 on a log scale from 0.01 to 100. Marked:
equal masses (one half) and the cars of ex:sticky-cars (1500/1200, 5/9)."""

import math

from _m1_07 import Frame

from phb.figlib import FULL, figure, style


def frac(r):
    return r / (1 + r)


assert abs(frac(1500 / 1200) - 5 / 9) < 1e-12

ALT = ("A graph of the lost fraction of the kinetic energy against the mass ratio m2 over m1, on a log scale from "
       "0.01 to 100. An S-shaped curve rises from near 0 on the left to near 1 on the right. It passes 0.5 at equal "
       "masses and 0.56 at the mass ratio 1.25 of the two cars of the example.")


@figure("m1-07-sticky-loss-vs-mass-ratio", size=(FULL, 2.3), alt=ALT)
def loss(c):
    f = Frame(c, (-2, 2), (0, 1), (0, 0, 8.0, 2.8))
    xs = (-2, -1, 0, 1, 2)
    f.axes(xlabel=r"m_2/m_1", ylabel=r"\text{fraction lost}", xticks=xs,
           xticklabels=["0.01", "0.1", "1", "10", "100"], yticks=(0.25, 0.5, 0.75, 1.0), xat=0, yat=-2, over=0.3)
    c.curve(f.fn(lambda u: frac(10 ** u), -2, 2), color="accent")
    for r, lab, pos in ((1.0, r"\frac{1}{2}", "above left"), (1.25, r"\frac{5}{9}", "below right")):
        p = f(math.log10(r), frac(r))
        c.point(p, r=2.0)
        c.label(p, lab, pos=pos, size="footnotesize", halo=True)
    c.text(f(-1.4, 0.85), "fly hits a car", pos="center", size="footnotesize", color="mutedtext")
    c.text(f(1.35, 0.6), "bullet hits a block", pos="center", size="footnotesize", color="mutedtext")
    c.segment(f(-1.4, 0.78), f(-1.75, 0.04), color="muted", width=style.CONSTR)
    c.segment(f(1.35, 0.67), f(1.7, 0.96), color="muted", width=style.CONSTR)
