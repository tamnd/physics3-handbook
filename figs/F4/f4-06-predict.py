"""F4, Chapter 6, fig:pde-predict. A bump at rest and four later shapes, to be matched with heat and with a string.

(a) A Gaussian bump of the height 1 and the width 0.6 at rest (accent). (b) Four shapes a little later, each beside
the start (dashed), in a shuffled order: 1 the same bump moved by 1.5 to the right; 2 two halves of the height 0.5 at
-1.6 and +1.6 (the string, d'Alembert); 3 a wider, lower bump of the width 1.2 and the height 0.5 in the same place
(heat, with the same area, asserted); 4 a narrower, taller bump of the width 0.4 and the height 1.5 (same area).
"""

import numpy as np
from _f4_06 import gauss

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X = np.linspace(-3.5, 3.5, 281)
S0 = 0.6
SHAPES = [
    ("1", gauss(X - 1.5, S0)),
    ("2", 0.5 * gauss(X - 1.6, S0) + 0.5 * gauss(X + 1.6, S0)),
    ("3", gauss(X, 1.2, 0.5)),
    ("4", gauss(X, 0.4, 1.5)),
]
AREA = float(np.trapezoid(gauss(X, S0), X))
for _, y in SHAPES:
    assert abs(float(np.trapezoid(y, X)) - AREA) < 5e-3 * AREA   # the tails beyond the frame

ALT = ("(a) A smooth bell-shaped bump of height 1 on a flat line. (b) Four small graphs side by side, numbered 1 to 4, "
       "each with the starting bump dashed. In 1 the bump has the same shape but sits to the right. In 2 there are two "
       "bumps of half the height, one to the left and one to the right. In 3 there is one wider, lower bump in the "
       "middle. In 4 there is one narrower, taller bump in the middle.")


@figure("f4-06-predict", size=(FULL, 1.6), panels=2, ratios=(0.75, 3.2), share=False, alt=ALT)
def predict(a, b):
    f = ph.Frame(a, (-3.5, 3.5), (0, 1.6), box=(0, 0, 1.0, 0.9))
    a.path([f(-3.5, 0), f(3.5, 0)], color="ink", width=style.AXIS)
    f.curve((X, gauss(X, S0)), color="accent", width=style.CURVE)
    a.caption = "the start"

    for i, (num, y) in enumerate(SHAPES):
        g = ph.Frame(b, (-3.5, 3.5), (0, 1.6), box=(1.25 * i, 0, 1.25 * i + 1.0, 0.9))
        b.path([g(-3.5, 0), g(3.5, 0)], color="ink", width=style.AXIS)
        g.curve((X, gauss(X, S0)), color="muted", width=style.CTRL, dash="dashed")
        g.curve((X, y), color="accent", width=style.CURVE)
        b.label(g(-3.1, 1.45), num, pos="center", size="small")
    b.caption = "four later shapes"
