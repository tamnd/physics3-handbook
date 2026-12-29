"""Q3, Chapter 1, fig:sym-integrals. The functions under three integrals for the two lowest states of a particle on a spring.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q3_01 import near  # noqa: E402

A0 = math.pi ** -0.5


def f00(x):
    return A0 * x * math.exp(-x * x)


def f01(x):
    return A0 * math.sqrt(2) * x * x * math.exp(-x * x)


def f012(x):
    return x * f01(x)


def total(f):
    return sum(f(-8 + i / 100) for i in range(1601)) / 100


assert near(total(f00), 0, 9) and near(total(f012), 0, 9) and near(total(f01), math.sqrt(0.5), 6)
ALT = ("Three pictures of a filled curve against x from minus 3 to 3. Picture a: a grey valley on the left and a red hill of the same shape on the right. Picture b: two "
       "red hills of the same shape, left and right, with zero in the middle. Picture c: a grey valley on the left and a red hill on the right, "
       "both a little further out than in a.")


@figure("q3-01-integrals", size=(FULL, 1.8), panels=3, share=True, alt=ALT)
def integrals(*cs):
    for c, g, words in zip(cs, (f00, f01, f012), ("zero", "not zero", "zero"), strict=True):
        f = ph.Frame(c, (-3, 3), (-0.35, 0.35), box=(0, 0, 3.0, 2.0))
        f.axes("x/x_0", "", xticks=range(-3, 4), yticks=[], grid=False)
        for s in (-1, 1):
            xs = [s * i / 40 for i in range(121)]
            pos = g(s * 0.8) > 0
            c.region([f(0, 0)] + [f(x, g(x)) for x in xs] + [f(3 * s, 0)], color="accent" if pos else "muted", k=0.6, edge=None)
        c.segment(f(-3, 0), f(3, 0), color="ink", width=style.AXIS)
        f.curve(g, n=200, color="ink", width=style.VECTOR)
        c.caption = words
