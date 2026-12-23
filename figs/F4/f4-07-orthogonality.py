"""F4, Chapter 7, fig:sep-orthogonality. Orthogonality of the sine modes as areas.

On 0 <= x <= L (x in units of L). (a) sin(pi x) sin(2 pi x), (b) sin(2 pi x) sin(3 pi x), (c) sin^2(2 pi x) with the box
of height 1, whose area is L. The areas are found by the trapezium rule on 4001 points: 0, 0 and 1/2 (asserted).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X = np.linspace(0, 1, 4001)
PRODS = [np.sin(math.pi * X) * np.sin(2 * math.pi * X), np.sin(2 * math.pi * X) * np.sin(3 * math.pi * X),
         np.sin(2 * math.pi * X) ** 2]
AREAS = [float(np.sum((p[1:] + p[:-1]) / 2) * (X[1] - X[0])) for p in PRODS]
assert abs(AREAS[0]) < 1e-9 and abs(AREAS[1]) < 1e-9 and abs(AREAS[2] - 0.5) < 1e-9

ALT = ("Three plots of products of sine modes along a rod of length L, with the area between curve and axis shaded. "
       "(a) The product of modes 1 and 2 (highlighted) is a hump above the axis followed by an equal dip below. (b) "
       "The product of modes 2 and 3 has several humps and dips with equal shaded areas above and below. (c) Mode 2 "
       "squared is two humps that never go below the axis; they fill half of a dashed box of height 1.")


@figure("f4-07-orthogonality", size=(FULL, 1.5), panels=3, share=False, alt=ALT)
def orthogonality(a, b, c):
    for p, y in zip((a, b, c), PRODS):
        f = ph.Frame(p, (0, 1), (-0.75, 1.15), box=(0, 0, 1.6, 1.2))
        f.axes("x", None, xticks=[0, 1], xticklabels=["", "L"], yticks=[0, 1] if p is c else [0], grid=False,
               xat=0.0)
        p.region(np.vstack([f.pts([0], [0]), f.pts(X, y), f.pts([1], [0])]), color="accent", k=0.8)
        f.curve((X, y), color="accent", width=style.CURVE)
        if p is c:
            p.path([f(0, 0), f(0, 1), f(1, 1), f(1, 0)], color="ink", width=style.CTRL, dash="dashed")
    a.caption = "modes 1 and 2"
    b.caption = "modes 2 and 3"
    c.caption = "mode 2 squared"
