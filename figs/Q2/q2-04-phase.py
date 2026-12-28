"""Q2, Chapter 4, fig:qho-phase. The circles of a ball with the energies E_0 to E_4 in the plane of place and
momentum, and the spreads sqrt(n + 1/2) of the states.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_04 import state  # noqa: E402

R = [math.sqrt(2 * n + 1) for n in range(5)]
assert all(abs(math.pi * (b * b - a * a) - 2 * math.pi) < 1e-12 for a, b in zip(R, R[1:]))
assert abs(sum(0.01 * (0.01 * i) ** 2 * state(7, 0.01 * i) ** 2 for i in range(-900, 901)) - 7.5) < 1e-6
ALT = ("Panel a: five circles about the origin, the place across and the momentum upwards. Their radii are 1, 1.7, "
       "2.2, 2.6 and 3, so they lie closer and closer. The ring between the second and the third circle is shaded. "
       "Panel b: dots for the spread against n from 0 to 12. They start at 0.71 and rise more and more slowly to "
       "3.5. A dashed line starts at 0 and comes closer to them.")


@figure("q2-04-phase", size=(FULL, 3.0), panels=2, alt=ALT)
def phase(a, b):
    g = ph.Frame(a, (-3.6, 3.6), (-3.6, 3.6), box=(0, 0, 4.4, 4.4))

    def ring(r, k):
        return [g(r * math.cos(k * i * math.pi / 60), r * math.sin(k * i * math.pi / 60)) for i in range(121)]

    a.region(ring(R[2], 1) + ring(R[1], -1), color="accent", k=0.25)
    g.axes("x/x_0", r"p\,x_0/\hbar", "", "", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[-3, -2, -1, 0, 1, 2, 3],
           over=(0.12, 0.1))
    for r in R:
        a.path(ring(r, 1), color="accent", width=style.VECTOR)
    h = ph.Frame(b, (0, 12.5), (0, 4), box=(0, 0, 4.4, 4.4))
    h.axes("n", r"\Delta x/x_0", "", "", xticks=[0, 2, 4, 6, 8, 10, 12], yticks=[0, 1, 2, 3, 4], over=(0.12, 0.1))
    h.curve(lambda n: math.sqrt(n), n=400, color="muted", dash="dashed")
    for n in range(13):
        b.point(h(n, math.sqrt(n + 0.5)), color="accent", r=0.06)
    a.caption, b.caption = "balls", "states"
