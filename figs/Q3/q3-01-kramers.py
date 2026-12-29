"""Q3, Chapter 1, fig:sym-kramers. Levels of a spin 3/2 and of a spin 1 in the electric field of a crystal and in a magnetic field.
Model: D(Sz^2 - S(S+1)/3) + E(Sx^2 - Sy^2) + b Sz with E = 0.2 D.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q3_01 import near  # noqa: E402

RHOMB = 0.2


def odd(d, b):
    out = []
    for s in (1, -1):
        p, q = d + 1.5 * s * b, -d - 0.5 * s * b
        m, r = (p + q) / 2, math.hypot((p - q) / 2, math.sqrt(3) * RHOMB * d)
        out += [m - r, m + r]
    return sorted(out)


def even(d, b):
    r = math.hypot(RHOMB * d, b)
    return sorted((-2 * d / 3, d / 3 - r, d / 3 + r))


for d in (0.3, 1.0):                           # the pairs stay together without a magnetic field, the three states do not
    v = odd(d, 0)
    assert near(v[0], v[1], 9) and near(v[2], v[3], 9) and near(v[2] - v[0], 2 * d * math.sqrt(1 + 3 * RHOMB ** 2), 9)
    assert min(q - p for p, q in zip(even(d, 0), even(d, 0)[1:], strict=False)) > 0.3 * d
ALT = ("Two graphs of energies. A thin upright line divides each graph into a left half for the electric field and a right half for the magnetic field. Picture a: four states "
       "start together. In the left half they part into two thick lines. Behind the upright line each thick line opens into two thin ones. "
       "Picture b: three states start together and part into three lines in the left half. In the right half the lines only bend.")


@figure("q3-01-kramers", size=(FULL, 2.7), panels=2, share=False, alt=ALT)
def kramers(a, b):
    for c, law, n, lim, words in ((a, odd, 4, 1.7, "odd: spin 3/2"), (b, even, 3, 1.7, "even: spin 1")):
        f = ph.Frame(c, (0, 2), (-lim, lim), box=(0, 0, 4.4, 3.4))
        c.path([f(0, -lim), f(2, -lim)], color="ink", width=style.AXIS)
        c.arrow(f(0, -lim), (f(0, lim)[0], f(0, lim)[1] + 0.25), color="ink", width=style.AXIS)
        c.label((f(0, lim)[0], f(0, lim)[1] + 0.25), "E", pos="right", gap=4)
        c.segment(f(1, -lim), f(1, lim), color="muted", width=style.CTRL)
        for i in range(n):
            f.curve(lambda x, i=i: law(x, 0)[i], 0, 1, n=2, color="ink")
            f.curve(lambda x, i=i: law(1, 0.45 * (x - 1))[i], 1, 2, n=60, color="accent")
        if n == 4:
            for i in (0, 2):
                f.curve(lambda x, i=i: law(x, 0)[i], 0, 1, n=2, color="ink", width=1.8 * style.CURVE)
        c.text(f(0.5, -lim), "electric field", pos="below", size="footnotesize", gap=5)
        c.text(f(1.5, -lim), "and magnetic", pos="below", size="footnotesize", gap=5)
        c.caption = words
