"""Q2, Chapter 7, fig:agm-shapes. The density of the state |2, 0> as a curve, as shading and as a shape.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_07b import Ball, lobes, shade, theta, zeros  # noqa: E402

TOP = theta(2, 0, 0) ** 2
EVEN = 1 / (4 * math.pi)
SHOWN = 24
assert abs(TOP - 0.398) < 5e-4 and abs(theta(2, 0, 90) ** 2 - 0.0995) < 5e-5
ALT = ("Picture a: the density against theta from 0 to 180 degrees. It starts at 0.4, falls to zero at 55 degrees, rises to a low hill "
       "of 0.1 at 90 degrees, and goes on as in a mirror. A dashed line lies at 0.08. Picture b: a ball with dark poles, a light belt "
       "at the equator and two white circles. Picture c: two long lobes up and down along the axis z and two small ones at the "
       "sides. A red line goes from the centre to the edge of the upper lobe.")


@figure("q2-07-shapes", size=(FULL, 2.2), panels=3, share=False, alt=ALT)
def shapes(a, b, c):
    a.view(-0.75, 4.75, -0.75, 4.0)
    g = ph.Frame(a, (0, 180), (0, 0.4), box=(0, 0, 3.6, 3.2))
    g.axes("", "", "", "", xticks=[0, 90, 180], yticks=[0, 0.2, 0.4], over=(0.25, 0.25))
    a.label((3.85, 0), r"\theta\ ({}^\circ)", pos="right", size="footnotesize", gap=3)
    a.label((0, 3.45), "|Y|^2", pos="right", size="footnotesize", gap=4)
    a.segment(g(0, EVEN), g(180, EVEN), color="ink", width=style.VECTOR, dash="dashed")
    g.curve(lambda t: theta(2, 0, t) ** 2)
    shade(Ball(b, (0, 0), 1.5), 2, 0, TOP)
    b.label((0, 1.5 * 1.32 * math.cos(math.radians(25))), "z", pos="above", size="footnotesize")
    b.view(-2.3, 2.3, -2.2, 2.2)
    k = 1.85 / TOP
    c.view(-2.3, 2.3, -2.2, 2.2)
    c.arrow((0, -2.1), (0, 2.15), color="ink", width=style.AXIS)
    c.label((0, 2.15), "z", pos="right", size="footnotesize", gap=4)
    shape = lobes(lambda t: k * theta(2, 0, t) ** 2)
    c.region(shape, color="ink", k=0.8, edge="ink")
    d = k * theta(2, 0, SHOWN) ** 2
    x, y = d * math.sin(math.radians(SHOWN)), d * math.cos(math.radians(SHOWN))
    c.segment((0, 0), (x, y), color="accent", width=style.CURVE)
    c.point((x, y), color="accent", r=1.8)
    c.label((x, y), "|Y|^2", pos="right", size="footnotesize", gap=5)
    a.caption, b.caption, c.caption = "a curve", "a shading", "a shape"
