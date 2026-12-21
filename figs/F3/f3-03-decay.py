"""F3, Chapter 3, fig:itg-decay. The rate of the decays, e^(-t/tau)/tau, with the half-life and the mean life.

The area from 0 to t_half = tau ln 2 = 0.693 tau is one half (asserted); the mean life tau is to the right of it.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

TH = math.log(2)
assert abs(1 - math.exp(-TH) - 0.5) < 1e-12 and abs(TH - 0.693) < 5e-4

ALT = ("A graph of the fraction of the nuclei that decay per unit time against the time t, from 0 to 5 tau. The "
       "curve starts at 1 over tau and falls as an exponential toward zero. The area under it from 0 to the "
       "half-life, 0.693 tau, is shaded dark and labelled 50 percent; the rest, out to the right, is shaded light. "
       "A dashed line marks the half-life, and a second dashed line, further right at tau, marks the mean life.")


@figure("f3-03-decay", size=(WIDE, 2.2), alt=ALT)
def decay(c):
    f = ph.Frame(c, (0, 5), (0, 1.1), box=(0, 0, 3.0, 1.6))
    f.axes("t", "", "", "", xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 1],
           xticklabels=["0", "\\tau", "2\\tau", "3\\tau", "4\\tau", "5\\tau"], yticklabels=["0", "1/\\tau"],
           grid=False)
    rate = lambda t: math.exp(-t)  # noqa: E731
    c.region([f(0, 0), *f.fn(rate, 0, TH, 60), f(TH, 0)], k=style.REGION_STRONG)
    c.region([f(TH, 0), *f.fn(rate, TH, 5), f(5, 0)])
    f.curve(rate, 0, 5)
    c.label(f(TH / 2, 0.3), "50\\%")
    for t, s, p in ((TH, "t_{1/2}", "above left"), (1.0, "\\text{mean}", "above right")):
        c.helper(f(t, 0), f(t, 1.0))
        c.label(f(t, 1.0), s, pos=p)
