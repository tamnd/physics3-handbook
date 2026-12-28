"""Q2, Chapter 1, fig:wfn-ex-density. A probability density in three steps, 0.10, 0.30 and 0.15 per nanometre over 1, 2
and 2 nm. Asserted: the area is 1 and the two probabilities of the exercise are 0.30.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

STEPS = [(0, 1, 0.10), (1, 3, 0.30), (3, 5, 0.15)]


def prob(lo, hi):
    return sum(h * max(0, min(hi, b) - max(lo, a)) for a, b, h in STEPS)


assert abs(prob(0, 5) - 1) < 1e-12 and abs(prob(1, 2) - 0.3) < 1e-12 and abs(prob(2.5, 4) - 0.3) < 1e-12
ALT = ("A step curve, the probability density against x from 0 to 5 nm. It has the height 0.10 per nanometre from 0 "
       "to 1 nm, 0.30 from 1 to 3 nm and 0.15 from 3 to 5 nm, and it is zero outside.")


@figure("q2-01-ex-density", size=(WIDE, 2.2), alt=ALT)
def ex_density(c):
    g = ph.Frame(c, (0, 6), (0, 0.35), box=(0, 0, 8.0, 3.4))
    for a, b, h in STEPS:
        c.region([g(a, 0), g(a, h), g(b, h), g(b, 0)], color="accent")
    g.axes("x", r"|\Psi|^2", "nm", r"\mathrm{nm}^{-1}", xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 0.1, 0.2, 0.3])
    c.path([g(0, 0.1), g(1, 0.1), g(1, 0.3), g(3, 0.3), g(3, 0.15), g(5, 0.15), g(5, 0)], color="accent",
           width=style.CURVE)
