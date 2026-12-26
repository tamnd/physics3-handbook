"""Q2, Chapter 1, fig:wfn-states. The densities of three normalized states: a box of width a, the two-sided exponential
e^(-|x|/b) and the Gaussian of eq:wfn-gaussian. Shaded: half the box (0.500), |x| < b (1 - e^-2 = 0.865) and |x| < s
(0.683), asserted.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Three panels, each a probability density against x with the area 1. Panel a: a flat density of the height 1 "
       "over a between 0 and a, with the left half shaded and marked 0.500. Panel b: a sharp peak of the height 1 "
       "over b that falls on both sides, with the part from minus b to b shaded and marked 0.865. Panel c: a bell "
       "with the part from minus s to s shaded and marked 0.683.")
assert (f"{1 - math.exp(-2):.3f}", f"{math.erf(1 / math.sqrt(2)):.3f}") == ("0.865", "0.683")


@figure("q2-01-states", size=(FULL, 1.95), panels=3, share=True, alt=ALT)
def states(a, b, d):
    g = ph.Frame(a, (-0.5, 1.6), (0, 1.25), box=(0, 0, 4.0, 2.9))
    a.region([g(0, 0), g(0, 1), g(0.5, 1), g(0.5, 0)], color="accent", k=0.75)
    g.axes("x", r"|\Psi|^2", "", "", xticks=[], yticks=[])
    a.path([g(-0.5, 0), g(0, 0), g(0, 1), g(1, 1), g(1, 0), g(1.6, 0)], color="accent", width=style.CURVE)
    a.label(g(0.25, 0.5), "0.500", pos="center", size="footnotesize")
    a.label(g(0, 0), "0", pos="below", size="footnotesize")
    a.label(g(1, 0), "a", pos="below", size="footnotesize")
    a.label(g(-0.02, 1), "1/a", pos="left", size="footnotesize", gap=2)
    for c, f, m, top, name, val in ((b, lambda x: math.exp(-2 * abs(x)), 2.6, 1.0, "b", "0.865"),
                                    (d, lambda x: math.exp(-x * x / 2) * 0.8, 3.2, 0.8, "s", "0.683")):
        g = ph.Frame(c, (-m, m), (0, 1.25), box=(0, 0, 4.0, 2.9))
        c.region([g(-1, 0)] + [g(-1 + k / 50, f(-1 + k / 50)) for k in range(101)] + [g(1, 0)], color="accent", k=0.75)
        g.axes("x", r"|\Psi|^2", "", "", xticks=[], yticks=[])
        g.curve(f, n=401, color="accent")
        c.label(g(0, 0.14 if c is b else 0.3), val, pos="center", size="footnotesize")
        c.label(g(-1, 0), "-" + name, pos="below", size="footnotesize")
        c.label(g(1, 0), name, pos="below", size="footnotesize")
    a.caption, b.caption, d.caption = "a box", "an exponential", "a Gaussian"
