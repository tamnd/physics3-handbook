"""F3, Chapter 14, fig:fsr-square-products. The coefficient b_n of the square wave as an area.

The product s(t) sin(2 pi n t/T) over one period for n = 1, 2 and 3, with A = 1. Its mean times 2 is b_n:
4/pi = 1.273 for n = 1, 0 for n = 2 (the areas cancel), and 4/(3 pi) = 0.424 for n = 3 (two of the three lobes of each
half cancel) (asserted by the midpoint rule).
"""

import math

import numpy as np
from _f3_14 import square

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = np.linspace(0, 1, 1201)
M = (np.arange(6000) + 0.5) / 6000
BN = {n: 2 * np.mean(square(M) * np.sin(2 * math.pi * n * M)) for n in (1, 2, 3)}
assert abs(BN[1] - 4 / math.pi) < 1e-6 and abs(BN[2]) < 1e-9 and abs(BN[3] - 4 / (3 * math.pi)) < 1e-6

ALT = ("Three graphs over one period. In each a dashed square wave in grey, and the product of the square wave "
       "with a sine in the accent colour, with the area under it shaded. (a) For n = 1 the product is two humps "
       "above the axis, and b 1 is 1.27. (b) For n = 2 the product has a lobe above and a lobe below in each "
       "half, which cancel, and b 2 is 0. (c) For n = 3 each half has two lobes above and one below, and b 3 is "
       "0.42.")


def panel(c, n, cap):
    f = ph.Frame(c, (0, 1), (-1.3, 1.3), box=(0, 0, 1.45, 1.5))
    f.axes("", "", xticks=(0, 0.5, 1), yticks=(-1, 0, 1), xat=-1.3)
    c.path([f(0, 0), f(1, 0)], color="muted", width=style.CTRL)
    c.label(f(1, -1.3) + (0.2, 0), r"t/T", pos="right", gap=2)
    y = square(T) * np.sin(2 * math.pi * n * T)
    up = [f(0, 0)] + [f(u, max(v, 0.0)) for u, v in zip(T, y)] + [f(1, 0)]
    down = [f(0, 0)] + [f(u, min(v, 0.0)) for u, v in zip(T, y)] + [f(1, 0)]
    c.region(up, color="accent", k=0.8, edge=None)
    if y.min() < -1e-9:
        c.region(down, color="ink", k=0.85, edge=None)
    c.path([f(0, 1), f(0.5, 1), f(0.5, -1), f(1, -1)], color="muted", width=style.CTRL, dash="dashed")
    f.curve((T, y), color="accent", width=style.VECTOR)
    c.caption = cap


@figure("f3-14-square-products", size=(FULL, 2.1), panels=3, share=False, alt=ALT)
def square_products(a, b, c):
    panel(a, 1, r"$n = 1$: $b_1 = 1.27$")
    panel(b, 2, r"$n = 2$: $b_2 = 0$")
    panel(c, 3, r"$n = 3$: $b_3 = 0.42$")
