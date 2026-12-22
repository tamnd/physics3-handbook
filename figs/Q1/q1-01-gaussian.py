"""Q1, Chapter 1, fig:cri-gaussian. The Boltzmann distribution of one quadratic variable, for a stiff and a soft term.

p(q) = sqrt(a / (pi k T)) exp(-a q^2 / k T), drawn with k T = 1 for a = 4 (stiff) and a = 0.5 (soft). The marks sit
at a q^2 = k T / 2. The program checks that both distributions are normalised and that the mean of a q^2 is k T / 2
for both.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

KT = 1.0
TERMS = ((4.0, "series1", r"\text{stiff}", (-0.45, 0.95)), (0.5, "series2", r"\text{soft}", (-1.75, 0.2)))


def p(q: float, a: float) -> float:
    return math.sqrt(a / (math.pi * KT)) * math.exp(-a * q * q / KT)


QS = np.linspace(-12, 12, 240001)
DQ = QS[1] - QS[0]
for a, *_ in TERMS:
    ps = np.array([p(q, a) for q in QS])
    assert abs(ps.sum() * DQ - 1) < 1e-9
    assert abs((a * QS ** 2 * ps).sum() * DQ - KT / 2) < 1e-9

ALT = ("Two bell-shaped curves of the probability of a variable q against q, centred on zero. The tall narrow "
       "curve is for a stiff term and the low wide curve for a soft term. On each curve two marks show where the"
       " energy a q squared equals one half k T.")


@figure("q1-01-gaussian", size=(WIDE, 2.1), alt=ALT)
def gaussian(c):
    g = ph.Frame(c, (-3, 3), (0, 1.2), box=(0, 0, 6.0, 2.6))
    g.axes("q", r"p(q)", "", "", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[0, 0.5, 1], yat=-3)
    for a, col, name, at in TERMS:
        g.curve(lambda q, a=a: p(q, a), -3, 3, color=col)
        c.label(g(*at), name, pos="left", color=col)
        q0 = math.sqrt(KT / (2 * a))
        for s in (-1, 1):
            c.segment(g(s * q0, 0), g(s * q0, p(q0, a)), color=col, width=style.CTRL, dash="dashed")
    q0 = math.sqrt(KT / 8)
    c.label(g(q0, p(q0, 4.0)), r"aq^2 = k_\mathrm{B}T/2", pos="right", size="footnotesize")
