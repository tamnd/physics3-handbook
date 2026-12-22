"""F4, Chapter 3, fig:ftr-exr-triangle. The triangle of exr:ftr-triangle-width and its derivative.

(a) f(t) = 1 - |t|/a on |t| < a, zero outside (ink), against t/a from -1.5 to 1.5. (b) a f'(t) (accent): +1 on
-a < t < 0, -1 on 0 < t < a, zero outside; it jumps at -a, 0 and a (drawn as vertical steps). A difference quotient
of f matches these values (asserted).
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = np.linspace(-1.5, 1.5, 3001)
F = np.where(np.abs(T) < 1, 1 - np.abs(T), 0.0)
D = np.gradient(F, T)
for t0, v in ((-0.5, 1.0), (0.5, -1.0), (1.25, 0.0), (-1.25, 0.0)):
    assert abs(D[np.argmin(np.abs(T - t0))] - v) < 1e-9

ALT = ("(a) A triangle of height 1 from minus 1 to 1 against t over a. (b) A step function: zero, then plus 1 from "
       "minus 1 to 0, then minus 1 from 0 to 1, then zero again.")


@figure("f4-03-exr-triangle", size=(FULL, 1.6), panels=2, share=False, alt=ALT)
def exr_triangle(a, b):
    f = ph.Frame(a, (-1.5, 1.5), (0, 1.1), box=(0, 0, 2.6, 1.4))
    f.axes("t/a", "f", xticks=[-1, 0, 1], yticks=[0, 1], grid=False)
    f.curve((np.array([-1.5, -1, 0, 1, 1.5]), np.array([0, 0, 1, 0, 0.0])), color="ink", width=style.CURVE)
    a.caption = "the triangle"

    g = ph.Frame(b, (-1.5, 1.5), (-1.2, 1.2), box=(0, 0, 2.6, 1.4))
    g.axes("t/a", "af'", xticks=[-1, 0, 1], yticks=[-1, 0, 1], grid=False, xat=-1.2)
    b.path([g(-1.5, 0.0), g(1.5, 0.0)], color="muted", width=style.GRID)
    g.curve((np.array([-1.5, -1, -1, 0, 0, 1, 1, 1.5]), np.array([0, 0, 1, 1, -1, -1, 0, 0.0])), color="accent",
            width=style.CURVE)
    b.caption = "its derivative"
