"""F4, Chapter 6, fig:pde-backward. The heat equation run backwards is ill-posed.

On 0 <= x <= L with the ends held at 0, the data now are u = sin(pi x/L) + 1e-4 sin(10 pi x/L): a tiny ripple on a
smooth hump. Run back by s = D t/L^2 = 0.01, each mode n grows by exp(n^2 pi^2 s): the hump by 1.10373 and the
ripple by exp(pi^2) = 19333.7 (asserted). (a) The data now (accent); the ripple cannot be seen. (b) Back by
s = 0.01: with the ripple (accent), the amplitude of the ripple 1.9334; without it (dashed), the smooth hump 1.1037.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X = np.linspace(0.0, 1.0, 801)
EPS, S = 1e-4, 0.01
G1, G10 = math.exp(math.pi ** 2 * S), math.exp(100 * math.pi ** 2 * S)
assert round(G1, 5) == 1.10373 and round(G10, 1) == 19333.7 and round(EPS * G10, 4) == 1.9334
NOW = np.sin(math.pi * X) + EPS * np.sin(10 * math.pi * X)
assert -1.8 < float((G1 * np.sin(math.pi * X) + EPS * G10 * np.sin(10 * math.pi * X)).min())
BACK = G1 * np.sin(math.pi * X) + EPS * G10 * np.sin(10 * math.pi * X)
SMOOTH = G1 * np.sin(math.pi * X)

ALT = ("(a) A smooth single hump of height 1 across a bar, the profile now; it looks perfect. (b) The profile an "
       "earlier time back, computed from the data. Without the tiny ripple it is a slightly taller smooth hump, "
       "dashed. With the ripple it is a wild coloured wave of ten half waves that swings from about minus 1.7 "
       "to about 3.")


@figure("f4-06-backward", size=(FULL, 1.8), panels=2, share=False, alt=ALT)
def backward(a, b):
    for p, cap in ((a, "the data now"), (b, "run back by s = 0.01")):
        f = ph.Frame(p, (0, 1), (-1.8, 3.2), box=(0, 0, 2.2, 1.6))
        f.axes("x/L", "u", xticks=[0, 0.5, 1], yticks=[-1, 0, 1, 2, 3], grid=False)
        p.path([f(0, 0), f(1, 0)], color="ink", width=style.CTRL)
        p.caption = cap
        if p is a:
            f.curve((X, NOW), color="accent", width=style.CURVE)
        else:
            f.curve((X, SMOOTH), color="ink", width=style.VECTOR, dash="dashed")
            f.curve((X, BACK), color="accent", width=style.CURVE)
