"""F6, Chapter 4, fig:bay-priors. The posteriors of a Poisson mean under three priors, for 3 counts and for 300.

The priors are flat in mu (solid), flat in the square root of mu, the prior of Jeffreys (dashed), and flat in ln mu
(dotted), as the labels of panel (a) say. They give gamma posteriors of shapes k + 1, k + 1/2 and k. (a) For k = 3 the
means are 4, 3.5 and 3, apart by a quarter of the width of 2. (b) For k = 300 the means are 301, 300.5 and 300, apart
by a thirtieth of the width of 17.3: the curves lie on top of each other.
"""
import numpy as np

from _f6_04 import gamma_pdf, grid, logpoisson, PRIORS

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

SHAPE = {"flat": 1.0, "jeffreys": 0.5, "log": 0.0}
DASH = {"flat": "solid", "jeffreys": "dashed", "log": "dotted"}
for k, lo, hi in ((3, 0, 30), (300, 180, 440)):
    for name, prior in PRIORS.items():
        x, p, dx = grid(lambda mu: logpoisson(k, mu) + prior(mu), lo, hi, 8000)
        assert abs((x * p).sum() * dx - (k + SHAPE[name])) < 1e-3

ALT = ("Two graphs of probability density against the mean mu. (a) For 3 counts, mu from 0 to 12: three skewed "
       "curves, solid, dashed and dotted, peak at 3, 2.5 and 2 with heights of about 0.22, 0.24 and 0.27; they are "
       "clearly apart. (b) For 300 counts, mu from 240 to 360: three bell-shaped curves peak near 300 with a height "
       "of 0.023 and lie almost on top of each other.")


@figure("f6-04-priors", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def priors(a, b):
    f = ph.Frame(a, (0, 12), (0, 0.3), box=(0, 0, 2.3, 1.7))
    f.axes("\\mu", "\\text{density}", "", "", xticks=[0, 3, 6, 9, 12], yticks=[0, 0.1, 0.2, 0.3], grid=False,
           over=0.1)
    for name, s in SHAPE.items():
        f.curve(lambda m: float(gamma_pdf(m, 3 + s)), 0.02, 12, color="accent" if name == "flat" else "ink",
                width=style.CURVE if name == "flat" else style.CTRL, dash=DASH[name])
    a.label(f(1.9, 0.27), "\\ln\\mu", pos="left", size="footnotesize")
    a.label(f(3.2, 0.25), "\\text{Jeffreys}", pos="right", size="footnotesize")
    a.label(f(4.4, 0.19), "\\text{flat}", pos="right", size="footnotesize", color="accent")
    a.caption = "$k = 3$"
    g = ph.Frame(b, (240, 360), (0, 0.03), box=(0, 0, 2.3, 1.7))
    g.axes("\\mu", "", "", "", xticks=[240, 270, 300, 330, 360], yticks=[0, 0.01, 0.02, 0.03], grid=False,
           over=0.1)
    for name, s in SHAPE.items():
        g.curve(lambda m: float(gamma_pdf(m, 300 + s)), 240, 360, color="accent" if name == "flat" else "ink",
                width=style.CURVE if name == "flat" else style.CTRL, dash=DASH[name])
    b.caption = "$k = 300$"
