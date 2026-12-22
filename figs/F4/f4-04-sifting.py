"""F4, Chapter 4, fig:dlt-sifting. The sifting rule as an area.

(a) f(x) = cos x (ink) and the Gaussian pulse delta_eps(x - 1) of eq:dlt-families with eps = 0.3 (accent), against x
from -1 to 3, with the value f(1) = cos 1 = 0.5403 (dot). (b) Their product cos(x) delta_eps(x - 1), shaded; its area
is cos(1) exp(-eps^2/2) = 0.5165 for eps = 0.3 and 0.5376 for eps = 0.1 (both asserted against trapezoid sums).
"""

import math

import numpy as np
from _f4_04 import pulse, running

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X = np.linspace(-1, 3, 4001)
P3 = pulse(X - 1, 0.3)
PROD = np.cos(X) * P3
A3 = running(X, PROD)[-1]
A1 = running(X, np.cos(X) * pulse(X - 1, 0.1))[-1]
assert round(A3, 4) == 0.5165 and round(A1, 4) == 0.5376
assert round(math.cos(1) * math.exp(-0.045), 4) == 0.5165 and round(math.cos(1), 4) == 0.5403

ALT = ("(a) A graph against x from minus 1 to 3: a cosine curve that falls from 1 at x equals 0 and crosses zero "
       "near 1.57, a narrow coloured bell of height about 1.3 centred on x equals 1, and a dot on the cosine at x "
       "equals 1, at the height 0.54. (b) Their product: a narrow shaded bump centred on x equals 1, of height "
       "about 0.7, whose area is 0.5165.")


@figure("f4-04-sifting", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def sifting(a, b):
    f = ph.Frame(a, (-1, 3), (-1.0, 1.45), box=(0, 0, 2.3, 1.6))
    f.axes("x", "", xticks=[-1, 0, 1, 2, 3], yticks=[-1, 0, 1], grid=False, xat=-1.0)
    a.path([f(-1, 0.0), f(3, 0.0)], color="muted", width=style.GRID)
    f.curve((X, np.cos(X)), color="ink", width=style.CURVE)
    f.curve((X, P3), color="accent", width=style.CURVE)
    f.point(1.0, math.cos(1.0), r=1.8)
    a.path([f(1.04, 0.55), f(1.5, 0.66)], color="ink", width=style.CTRL)
    a.label(f(1.5, 0.66), "f(1)", pos="right", size="small")
    a.label(f(-0.4, math.cos(-0.4)), "\\cos x", pos="above", size="small")
    a.label(f(1.25, 1.2), "\\delta_\\varepsilon(x - 1)", pos="right", size="small")
    a.caption = "the function and the pulse"

    g = ph.Frame(b, (-1, 3), (0, 1.0), box=(0, 0, 2.3, 1.6))
    g.axes("x", "", xticks=[-1, 0, 1, 2, 3], yticks=[0, 0.5, 1], grid=False)
    m = (X > 0) & (X < 2)
    b.region([g(x, y) for x, y in zip(X[m], PROD[m])] + [g(2.0, 0.0), g(0.0, 0.0)], color="accent")
    g.curve((X, PROD), color="accent", width=style.CURVE)
    b.label(g(1.35, 0.6), "\\text{area } 0.5165", pos="right", size="small")
    b.caption = "their product"
