"""Q2, Chapter 12, fig:vwk-gauss. A Gaussian for hydrogen: the mean energy against its free number, and the best one.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_12 import AL, ER, gauss, near  # noqa: E402

TOP = (2 * AL / math.pi) ** 0.75
assert near(TOP ** 2 * math.pi, 0.24, 0.002)
ALT = ("Picture a: the mean energy in electronvolts against alpha from 0 to 1. The black curve falls from 0 to minus 11.5 at alpha equal to 0.28 and rises "
       "again to minus 2.6. The red line at minus 13.6 lies below it everywhere. Picture b: two wave functions against the distance from 0 to 5 Bohr "
       "radii. The black one has a sharp tip of the height 1 at the proton. The red one is a bell with the height 0.49. It "
       "lies above the black one from about 0.9 to 2.6.")


@figure("q2-12-gauss", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def bell(a, b):
    f = ph.Frame(a, (0, 1), (-16, 0), box=(0, 0, 3.9, 3.2))
    f.axes(r"\alpha", r"\langle E\rangle", "", "eV", xticks=(0, 0.5, 1), yticks=(-16, -12, -8, -4, 0), over=(0.2, 0.2))
    a.segment(f(0, -ER), f(1, -ER), color="accent", width=style.CURVE)
    a.path([f(x * x, gauss(x * x)) for x in (i / 150 for i in range(151))], color="ink", width=style.CURVE)
    a.point(f(AL, gauss(AL)), color="ink")
    a.text(f(0.62, -ER), "the true level", pos="below", color="accent", gap=4)
    g = ph.Frame(b, (0, 5), (0, 1.1), box=(0, 0, 3.9, 3.2))
    g.axes("r/a_0", r"\psi", "", "", xticks=range(6), yticks=(0, 0.5, 1), over=(0.2, 0.2))
    b.path(g.fn(lambda r: math.exp(-r)), color="ink", width=style.CURVE)
    b.curve(g.fn(lambda r: TOP * math.sqrt(math.pi) * math.exp(-AL * r * r)))
    b.text(g(0.35, 0.78), "true", pos="right", gap=5)
    b.text(g(1.7, 0.27), "Gaussian", pos="above right", color="accent", gap=2)
    a.caption, b.caption = "the energy", "the best Gaussian"
