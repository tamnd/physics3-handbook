"""F6, Chapter 1, fig:prb-all-pass. The probability that all of 20 trials pass, against the inefficiency.

If each trial fails with the probability d = 1 - eps, all 20 pass with (1 - d)^20. That probability falls to 0.05 at
d = 0.139, the 95 percent upper limit on the inefficiency after 20 passes in 20; the rule of three gives 3/20 = 0.15.
"""
import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

N = 20
D95 = 1 - 0.05 ** (1 / N)
assert round(D95, 3) == 0.139 and round((1 - 0.15) ** N, 3) == 0.039
assert round(0.95 ** 20, 2) == 0.36

ALT = ("A graph of the probability that all 20 trials pass, from 0 to 1, against the inefficiency, from 0 to 0.3. "
       "The curve starts at 1 and falls, steeply at first, to near 0 at 0.3. A dashed horizontal line at 0.05 meets "
       "it at 0.139, marked by a dot and a dotted line down to the axis. A tick at 0.15 is labelled 3 over n.")


@figure("f6-01-all-pass", size=(FULL, 2.3), aspect="auto", alt=ALT)
def allpass(c):
    f = ph.Frame(c, (0, 0.3), (0, 1), box=(0, 0, 4.4, 1.8))
    f.axes("1 - \\varepsilon", "P(\\text{all 20 pass})", "", "", xticks=[0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3],
           yticks=[0, 0.25, 0.5, 0.75, 1], grid=False, over=0.1)
    f.curve(lambda d: (1 - d) ** N, color="accent")
    c.segment(f(0, 0.05), f(0.3, 0.05), color="ink", width=style.CTRL, dash="dashed")
    c.text(f(0.3, 0.05), "0.05", pos="above left")
    c.segment(f(D95, 0), f(D95, 0.05), color="ink", width=style.CONSTR, dash="dotted")
    f.point(D95, 0.05, r=2.0, color="accent")
    c.segment(f(D95, 0.05) + (-0.01, 0.04), f(D95, 0.05) + (-0.05, 0.28), color="accent", width=style.CONSTR)
    c.label(f(D95, 0.05) + (-0.05, 0.28), "0.139", pos="above left", color="accent")
    c.label(f(0.15, 0.0) + (0, 0.42), "3/n", pos="above", size="footnotesize")
    c.segment(f(0.15, 0) + (0, 0.05), f(0.15, 0) + (0, 0.42), color="ink", width=style.CONSTR)
