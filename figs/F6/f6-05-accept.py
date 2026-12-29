"""F6, Chapter 5, fig:mcm-accept. The acceptance rate and the length of the jumps.

(a) A Metropolis chain on a standard normal target with a Gaussian step of width s: the acceptance rate (accent dots,
from 200 000 steps for each s) on the curve (2/pi) arctan(2/s), and the mean squared jump (black dots, with a line
to guide the eye), largest near s = 2.4, where the rate is 0.44. (b) The rate in d dimensions with the step 2.38/sqrt d,
from 100 000 steps: it falls from 0.355 in two dimensions toward 0.234 (dashed), the limit of Roberts, Gelman and
Gilks. Both from sims/F6/mcmc/out.
"""
import math

import numpy as np

from _f6_05 import accept, table

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

A = table("accept.csv")
D = table("dims.csv")
assert np.abs(A["rate"] - [accept(s) for s in A["s"]]).max() < 0.003
assert A["s"][int(np.argmax(A["jump"]))] == 2.4 and abs(D["rate"][0] - 0.355) < 5e-4

ALT = ("Two graphs. (a) Against the step width s from 0.1 to 30 on a logarithmic axis, from 0 to 1: a falling "
       "curve of the acceptance rate, from near 1 at small s to near 0.04 at s = 30, with coloured dots on it, and "
       "black dots of the mean squared jump that rise to a peak of 0.74 near s = 2.4 and fall on both sides. "
       "(b) The acceptance rate, from 0.2 to 0.4, against the dimension from 2 to 100 on a logarithmic axis: dots "
       "fall from 0.355 toward a dashed line at 0.234.")


@figure("f6-05-accept", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def accept_fig(a, b):
    f = ph.Frame(a, (-1, math.log10(30)), (0, 1), box=(0, 0, 2.3, 1.7))
    f.axes("s", "", "", "", xticks=[-1, 0, 1], xticklabels=["0.1", "1", "10"], yticks=[0, 0.5, 1], grid=False,
           over=0.1)
    f.curve(lambda u: accept(10 ** u), color="accent", width=style.VECTOR)
    ls = np.log10(A["s"])
    a.path(f.pts(ls, A["jump"]), color="ink", width=style.GRID, dash="dashed")
    for u, r, j in zip(ls, A["rate"], A["jump"]):
        f.point(float(u), float(r), r=1.5, color="accent")
        f.point(float(u), float(j), r=1.5, color="ink")
    a.text(f(-0.95, 0.47), "acceptance", pos="right", size="footnotesize", color="accent")
    a.text(f(-0.95, 0.39), "rate", pos="right", size="footnotesize", color="accent")
    a.text(f(0.45, 0.82), "mean squared jump", pos="right", size="footnotesize")
    a.caption = "one dimension"
    g = ph.Frame(b, (math.log10(2), 2), (0.2, 0.4), box=(0, 0, 2.3, 1.7))
    g.axes("d", "\\text{acceptance}", "", "", xticks=[math.log10(2), 1, 2], xticklabels=["2", "10", "100"],
           yticks=[0.2, 0.3, 0.4], grid=False, over=0.1)
    b.segment(g(math.log10(2), 0.234), g(2, 0.234), color="muted", width=style.CTRL, dash="dashed")
    for d, r in zip(D["d"], D["rate"]):
        g.point(math.log10(d), float(r), r=1.6, color="accent")
    b.caption = "$d$ dimensions, step $2.38/\\sqrt{d}$"
