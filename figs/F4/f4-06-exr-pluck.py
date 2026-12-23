"""F4, Chapter 6, fig:pde-exr-pluck. A plucked rope at the start.

A long rope with c = 8.0 m/s, held still in the triangle u0 = h (1 - |x|/a) for |x| < a, h = 5.0 cm and a = 0.40 m
(accent), and let go. By d'Alembert it is the sum of two triangles of the height h/2 (muted, dashed; at t = 0 they lie
on top of each other) that run apart at c, shown by the arrows. The time a/c is 0.050 s (asserted).
"""

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

C, H, A = 8.0, 5.0, 0.40
assert abs(A / C - 0.050) < 1e-12
X = np.array([-1.2, -A, 0.0, A, 1.2])
U0 = np.array([0.0, 0.0, H, 0.0, 0.0])

ALT = ("A rope along a horizontal axis from minus 1.2 to 1.2 m, with the height in centimetres upwards. A triangle 5 cm "
       "high rises from minus 0.4 m to a peak at the middle and falls to plus 0.4 m. A dashed triangle of half the "
       "height lies inside it, with two arrows from its peak, one to the left and one to the right, labelled c.")


@figure("f4-06-exr-pluck", size=(WIDE, 1.7), alt=ALT)
def pluck(c):
    f = ph.Frame(c, (-1.2, 1.2), (0, 6.0), box=(0, 0, 3.3, 1.3))
    f.axes("x", "u", "m", "cm", xticks=[-1.2, -0.8, -0.4, 0, 0.4, 0.8, 1.2], yticks=[0, 2.5, 5], grid=False,
           yat=-1.2)
    f.curve((X, U0), color="accent", width=style.CURVE)
    f.curve((X, U0 / 2), color="muted", width=style.CTRL, dash="dashed")
    for s in (-1, 1):
        c.arrow(f(s * 0.08, H / 2 + 0.3), f(s * 0.45, H / 2 + 0.3), color="ink", width=style.VECTOR)
    c.label(f(0.45, H / 2 + 0.3), "c", pos="right", size="small", gap=2)
    c.label(f(-0.45, H / 2 + 0.3), "c", pos="left", size="small", gap=2)
    c.label(f(0.0, H), "h", pos="above", size="small", gap=3)
    c.label(f(A / 2, 0.0), "a", pos="above", size="small", gap=2)
