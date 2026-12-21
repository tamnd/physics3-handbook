"""F3, Chapter 3, fig:itg-square-trick. The surface e^(-(x^2 + y^2)) as rings, and the volume of the rings.

(a) The circles where the surface has the heights 0.9, 0.7, 0.5, 0.3 and 0.1 (radius sqrt(-ln h)), and the ring
from r = 0.80 to 0.92. (b) 2 pi r e^(-r^2) against r from 0 to 3. Its area from 0 to infinity is pi (asserted
numerically), and its peak, at r = 1/sqrt 2, is sqrt(2) pi e^(-1/2) = 2.695 (asserted).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

r = np.linspace(0, 12, 1200001)
assert abs(np.trapezoid(2 * math.pi * r * np.exp(-r * r), r) - math.pi) < 1e-6
assert abs(math.sqrt(2) * math.pi * math.exp(-0.5) - 2.695) < 5e-4
R0, R1 = 0.80, 0.92

ALT = ("(a) Axes x and y with five circles round the origin, closer together near the middle and farther apart "
       "outside: the lines where the surface has the heights 0.9, 0.7, 0.5, 0.3 and 0.1. A thin ring between two of "
       "them is shaded, with its radius r drawn from the origin and its width d r marked. (b) A graph of 2 pi r e to "
       "the minus r squared against r from 0 to 3: it starts at zero, rises to a peak near 2.7 at r = 0.71 and falls "
       "back to almost zero by r = 2.5. The area under it is shaded and labelled pi, and a thin strip at the same r as "
       "the ring in (a) is shaded darker.")


@figure("f3-03-square-trick", size=(FULL, 2.4), panels=2, ratios=(1.0, 1.25), share=False, alt=ALT)
def trick(a, b):
    a.path([(-1.8, 0), (1.9, 0)], color="ink", width=style.AXIS, arrow="->")
    a.path([(0, -1.8), (0, 1.9)], color="ink", width=style.AXIS, arrow="->")
    a.label((1.9, 0), "x", pos="right")
    a.label((0, 1.9), "y", pos="above")
    t = np.linspace(0, 2 * math.pi, 145)
    ring = [(R1 * math.cos(s), R1 * math.sin(s)) for s in t] + [(R0 * math.cos(s), R0 * math.sin(s)) for s in t[::-1]]
    a.path(ring, color=None, closed=True, fill=tint("accent", style.REGION_STRONG), layer=0)
    for h in (0.9, 0.7, 0.5, 0.3, 0.1):
        a.circle((0, 0), math.sqrt(-math.log(h)), color="muted", width=style.CTRL)
    u = np.array([math.cos(math.radians(40)), math.sin(math.radians(40))])
    a.arrow((0, 0), R0 * u, color="ink", width=style.VECTOR, label="r", at=0.5, pos="above left")
    a.label(R1 * u, "\\mathrm{d}r", pos="above right")
    a.caption = "seen from above"

    f = ph.Frame(b, (0, 3), (0, 3), box=(0, 0, 2.6, 1.6))
    f.axes("r", "", "", "", xticks=[0, 1, 2, 3], yticks=[0, 1, 2, 3], grid=False)
    g = lambda s: 2 * math.pi * s * math.exp(-s * s)  # noqa: E731
    b.region([f(0, 0), *f.fn(g, 0, 3), f(3, 0)])
    b.region([f(R0, 0), *f.fn(g, R0, R1, 20), f(R1, 0)], k=style.REGION_STRONG)
    f.curve(g, 0, 3, label="2\\pi r e^{-r^2}", at=0.45, pos="above right")
    b.label(f(1.4, 0.6), "\\pi")
    b.caption = "the volume of the rings"
