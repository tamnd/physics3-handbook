"""F3, Chapter 3, fig:itg-power-tails. The powers x^-p for p = 1/2, 1 and 2, and their areas from 1 to X.

(a) The three curves from x = 1 to 10 on linear axes, with the area under each. (b) The areas of eq:itg-power against
log10 X, X from 1 to 1000: 2(sqrt X - 1), ln X and 1 - 1/X. The table of the text gives them at X = 10, 100 and 1000
(asserted). The curve of p = 1/2 leaves the top of the graph at the area 8 (X = 25); it reaches 61.2 at X = 1000.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

PS = (0.5, 1.0, 2.0)
NAMES = ("p = 0.5", "p = 1", "p = 2")


def area(p: float, X: float) -> float:
    return math.log(X) if p == 1 else (X ** (1 - p) - 1) / (1 - p)


TABLE = {0.5: (4.32, 18.0, 61.2), 1.0: (2.30, 4.61, 6.91), 2.0: (0.900, 0.990, 0.999)}
for p, row in TABLE.items():
    assert np.allclose([area(p, X) for X in (10, 100, 1000)], row, rtol=6e-3)

ALT = ("Two graphs. (a) Three curves against x from 1 to 10, each starting at 1 at x = 1: x to the minus one half "
       "falls slowly, one over x falls faster, and x to the minus 2 falls fastest. The area under each is shaded, the "
       "three areas nested. (b) The area from 1 to X against X on a log scale from 1 to 1000. The area for p = 0.5 "
       "climbs steeply and leaves the top of the graph near X = 25. The area for p = 1 climbs along a straight line on "
       "this scale, to about 6.9 at 1000. The area for p = 2 rises to a dashed level line at 1 and stays under it.")


@figure("f3-03-power-tails", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def tails(a, b):
    f = ph.Frame(a, (0, 12.5), (0, 1.05), box=(0, 0, 2.3, 1.8))
    f.axes("x", "x^{-p}", "", "", xticks=[0, 1, 5, 10], yticks=[0, 0.5, 1.0], grid=False)
    for k, p in enumerate(PS):
        pts = f.fn(lambda x, p=p: x ** -p, 1, 10)
        a.path([f(1, 0), *pts, f(10, 0)], color=None, closed=True, fill=tint(f"series{k + 1}", 0.82), layer=0)
    for k, p in enumerate(PS):
        f.curve(lambda x, p=p: x ** -p, 1, 10, color=f"series{k + 1}")
        a.label(f(10, (0.36, 0.2, 0.06)[k]), NAMES[k], pos="right", color=f"series{k + 1}")
    a.caption = "the curves"

    g = ph.Frame(b, (0, 3), (0, 8), box=(0, 0, 2.3, 1.8))
    g.axes("X", "", "", "", xticks=[0, 1, 2, 3], xticklabels=["1", "10", "100", "1000"], yticks=[0, 2, 4, 6, 8],
           grid=False)
    b.segment(g(0, 1), g(3, 1), color="muted", width=style.CTRL, dash="dashed")
    tops = {0.5: math.log10(25.0), 1.0: 3.0, 2.0: 3.0}
    for k, p in enumerate(PS):
        g.curve(lambda u, p=p: area(p, 10 ** u), 0, tops[p], color=f"series{k + 1}", label=NAMES[k],
                at=(0.75, 0.8, 0.8)[k], pos=("left", "above left", "above")[k])
    b.caption = "the area from 1 to X"
