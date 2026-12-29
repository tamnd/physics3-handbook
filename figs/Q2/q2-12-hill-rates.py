"""Q2, Chapter 12, fig:vwk-hill-rates. The transmission of a smooth hill, exact and by two rules.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_12b import HB, KE, near  # noqa: E402

U0, A = 2.0, 0.3  # eV, nm: U = U0 / cosh(x/A)^2


def exact(e):
    k = math.sqrt(e / HB)
    s, c = math.sinh(math.pi * k * A) ** 2, math.cosh(math.pi / 2 * math.sqrt(4 * U0 * A * A / HB - 1)) ** 2
    return s / (s + c)


def big_g(e):
    return 2 * math.pi * A * KE * (math.sqrt(U0) - math.sqrt(e))


assert near(big_g(1), 4.0, 0.01) and near(exact(1), 0.0257, 2e-4) and near(1 / (1 + math.exp(big_g(1))), 0.0180, 2e-4) and near(exact(2), 0.59, 0.005)
ALT = ("Picture a: a smooth hill, 2 electronvolts high, that is 0.5 nanometres wide at half of its height. Picture b: the transmission against the "
       "energy from 0 to 4 electronvolts. The black curve stays near zero up to 1, is 0.59 at 2 and close to 1 from 3 on. The red curve lies "
       "a little below it, with one half at 2. The dashed curve rises more and more steeply and reaches 1 at 2.")


@figure("q2-12-hill-rates", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def rates(a, b):
    f = ph.Frame(a, (-1, 1), (0, 2.4), box=(0, 0, 3.6, 3.3))
    f.axes("x", "U", "nm", "eV", xticks=(-1, -0.5, 0, 0.5, 1), yticks=(0, 1, 2), over=(0.2, 0.15))
    a.path([f(-1 + i / 50, U0 / math.cosh((-1 + i / 50) / A) ** 2) for i in range(101)], color="ink", width=style.CURVE)
    g = ph.Frame(b, (0, 4), (0, 1.1), box=(0, 0, 4.6, 3.3))
    g.axes("E", "T", "eV", "", xticks=range(5), yticks=(0, 0.5, 1), over=(0.2, 0.15))
    es = [0.02 * i for i in range(1, 201)]
    b.segment(g(2, 0), g(2, 1.1), color="ink", width=style.CTRL, dash="dotted")
    b.path([g(e, math.exp(-big_g(e))) for e in es if e <= 2], color="ink", width=style.VECTOR, dash="dashed")
    b.path([g(e, exact(e)) for e in es], color="ink", width=style.CURVE)
    b.curve([g(e, 1 / (1 + math.exp(big_g(e)))) for e in es])
    a.caption, b.caption = "the hill", "the transmission"
