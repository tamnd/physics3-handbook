"""F6, Chapter 4, fig:bay-update. A gamma prior of a Poisson mean and its posterior after 20 counts.

The prior is the gamma density of shape 16 and rate 4, of mean 4 and standard deviation 1 (dashed). The 20 counts of
UpdateCounts in examples/F6/posterior add up to 122, so the posterior is the gamma density of shape 138 and rate 24,
of mean 5.75 and standard deviation 0.49 (accent). The dotted line marks the true mean 6 of the simulation. The prior
keeps the weight 4 / 24, one sixth, in the posterior mean. The moving figure bay-update draws the same curves for
any prior mean and any number of counts.
"""
import math

from _f6_04 import gamma_pdf

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

COUNTS = [5, 5, 6, 8, 5, 4, 5, 7, 9, 4, 7, 7, 6, 7, 10, 5, 5, 4, 6, 7]
A, B = 16 + sum(COUNTS), 4 + len(COUNTS)
assert sum(COUNTS) == 122 and (A, B) == (138, 24)
assert round(A / B, 2) == 5.75 and round(math.sqrt(A) / B, 2) == 0.49 and abs(4 / B - 1 / 6) < 1e-12

ALT = ("A graph of probability density from 0 to 1 against the mean mu from 0 to 12. A dashed bell-shaped curve, "
       "the prior, peaks near 4 with a height of 0.4. A taller and narrower solid curve, the posterior after 20 "
       "counts, peaks near 5.7 with a height of 0.8. A dotted vertical line marks the true mean 6, just to the right "
       "of the peak of the posterior.")


@figure("f6-04-update", size=(FULL, 2.0), aspect="auto", alt=ALT)
def update(c):
    f = ph.Frame(c, (0, 12), (0, 1), box=(0, 0, 4.6, 1.6))
    f.axes("\\mu", "\\text{density}", "", "", xticks=[0, 2, 4, 6, 8, 10, 12], yticks=[0, 0.5, 1], grid=False,
           over=0.1)
    c.segment(f(6, 0), f(6, 0.95), color="ink", width=style.CTRL, dash="dotted")
    f.curve(lambda m: float(gamma_pdf(m, 16, 4)), 0.05, 12, color="ink", width=style.CTRL, dash="dashed", n=300)
    f.curve(lambda m: float(gamma_pdf(m, A, B)), 0.05, 12, color="accent", n=600)
    c.label(f(2.6, 0.36), "\\text{prior}", pos="left", size="footnotesize")
    c.label(f(6.6, 0.7), "\\text{posterior}", pos="right", size="footnotesize", color="accent")
    c.label(f(6, 0.95), "6", pos="above", size="footnotesize")
