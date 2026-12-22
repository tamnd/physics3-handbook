"""F3, Chapter 14, fig:fsr-exr-shifted-square. The square wave moved a quarter period earlier.

The odd square wave s(t) of @eq:fsr-square-series (grey, dashed) and the same wave moved earlier by T/4,
u(t) = s(t + T/4) (accent). The moved wave is even: u(-t) = u(t) (asserted).
"""

import numpy as np
from _f3_14 import square

from phb.figlib import figure, style
from phb.figlib import physics as ph

T = np.linspace(-1, 1, 4001)
U = square(T + 0.25)
assert np.allclose(square(np.array([0.1, 0.3, 0.6, 0.85]) + 0.25), square(-np.array([0.1, 0.3, 0.6, 0.85]) + 0.25))

ALT = ("A graph of two square waves against time from minus one to one period. The first, grey and dashed, is plus "
       "A from 0 to half a period and minus A from half a period to one. The second, in the accent colour, is the "
       "same wave moved a quarter of a period to the left: it is plus A from minus a quarter to plus a quarter of "
       "a period, symmetric about t = 0. An arrow shows the shift of T/4.")


def steps(c, f, shift, **kw):
    edges = [e for e in np.arange(-1.5, 1.51, 0.5) - shift if -1 <= e <= 1]
    xs = [-1.0] + edges + [1.0]
    for x0, x1 in zip(xs[:-1], xs[1:]):
        y = float(square(np.array([(x0 + x1) / 2 + shift]))[0])
        c.path([f(x0, y), f(x1, y)], **kw)
    for e in edges:
        c.path([f(e, -1), f(e, 1)], **{**kw, "width": style.CTRL})


@figure("f3-14-exr-shifted-square", size=(3.6, 1.8), alt=ALT)
def shifted(c):
    f = ph.Frame(c, (-1.1, 1.1), (-1.4, 1.5), box=(0, 0, 3.0, 1.4))
    f.axes("", "", xticks=(-1, -0.5, 0, 0.5, 1), yticks=(-1, 0, 1), yticklabels=("-A", "0", "A"),
           xticklabels=("-T", "-T/2", "0", "T/2", "T"), xat=-1.4, yat=-1.1)
    c.label(f(1.1, -1.4) + (0.2, 0), r"t", pos="right", gap=2)
    steps(c, f, 0.0, color="muted", width=style.VECTOR, dash="dashed")
    steps(c, f, 0.25, color="accent", width=style.VECTOR)
    c.arrow(f(0.5, 1.3), f(0.25, 1.3), color="ink", width=style.CTRL, label=r"T/4", pos="above", at=0.5)
