"""Q2, Chapter 8, fig:hyd-two-ends. The state with l = 1 and no node beside its two ends.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def u(r):
    return r * r * math.exp(-r / 2)


ALT = ("Two graphs of the function u against rho. a: from 0 to 1.6. The function starts flat and rises to 1.15. A dashed curve starts in "
       "the same way and rises faster, so it leaves the picture at 1.1. b: from 0 to 30 on a logarithmic scale from 0.0001 to 10. The function rises to a round "
       "top at 4 and then falls along a line that gets straighter. A dashed straight line comes down from the upper left and meets it at the right end.")
assert 1.14 < u(1.6) < 1.16 and abs(u(30) - 900 * math.exp(-15)) < 1e-12


@figure("q2-08-two-ends", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def ends(a, b):
    g = ph.Frame(a, (0, 1.6), (0, 1.2), box=(0, 0, 4.8, 4.0))
    g.axes(r"\rho", "u", "", "", xticks=[0, 0.5, 1, 1.5], yticks=[0.5, 1], over=(0.2, 0.25))
    a.path([g(x / 200, u(x / 200)) for x in range(321)], color="accent", width=style.CURVE)
    a.path([g(x / 200, (x / 200) ** 2) for x in range(220)], color="ink", width=style.VECTOR, dash="dashed")
    a.label(g(0.95, 0.9), r"\rho^2", pos="above left", size="footnotesize", gap=2)
    a.label(g(1.25, u(1.25)), "u", pos="below right", size="footnotesize", color="accent", gap=2)
    h = ph.Frame(b, (0, 30), (-4, 1), box=(0, 0, 4.8, 4.0))
    h.axes(r"\rho", "u", "", "", xticks=[0, 10, 20, 30], yticks=[-4, -2, 0], yticklabels=["10^{-4}", "10^{-2}", "1"], over=(0.2, 0.25))
    b.path([h(x / 20, math.log10(u(x / 20))) for x in range(1, 601) if u(x / 20) > 1.2e-4], color="accent", width=style.CURVE)
    line = [(x, math.log10(900) - x / 2 / math.log(10)) for x in (9.1, 30)]
    b.path([h(*p) for p in line], color="ink", width=style.VECTOR, dash="dashed")
    b.label(h(17.5, math.log10(900) - 17.5 / 2 / math.log(10)), r"e^{-\kappa\rho}", pos="above right", size="footnotesize", gap=2)
    b.label(h(11, math.log10(u(11))), "u", pos="below left", size="footnotesize", color="accent", gap=2)
    a.caption, b.caption = "close to the proton", "far away"
