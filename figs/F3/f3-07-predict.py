"""F3, Chapter 7, fig:lsi-predict. Two fields and one loop in each, for the Predict of the chapter.

(a) The swirl F = (-y, x) and (b) the source F = (x, y), as arrows on a grid (length 0.3 |F|, cut at 0.4), each with
the circle of radius 1 round the origin, run anticlockwise from the point A = (1, 0). The answers (sec:lsi-circulation):
the work round the circle is 2 pi in (a), where F points along the circle at each point, and 0 in (b), where F is at
a right angle to it (asserted).
"""

import math

import numpy as np
from _f3_05 import arrow_grid, line_with_arrow
from _f3_07 import circle_path, line_integral, swirl

from phb.figlib import FULL, figure, style

assert abs(line_integral(swirl, *circle_path((0, 0), 1.0), 0, 2 * math.pi) - 2 * math.pi) < 1e-12
assert abs(line_integral(lambda x, y: np.array([x, y]), *circle_path((0, 0), 1.0), 0, 2 * math.pi)) < 1e-12
GRIDXY = np.arange(-1.6, 1.61, 0.4)
LOOP = np.array([(math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 181)])

ALT = ("Two drawings side by side, each with a grid of arrows and a circle round the centre. (a) The arrows go round "
       "the centre anticlockwise, longer far from the centre, so along the circle they point the same way as the "
       "path. (b) The arrows point straight out from the centre, longer far from it, so they cross the circle at a "
       "right angle. In both, the circle is run anticlockwise from the point A on its right side.")


@figure("f3-07-predict", size=(4.25, 2.1), panels=2, alt=ALT)
def predict(a, b):
    for c, f, cap in ((a, swirl, "a swirl"), (b, lambda x, y: np.array([x, y]), "a source")):
        c.view(-1.9, 1.9, -1.9, 1.9)
        arrow_grid(c, f, GRIDXY, GRIDXY, scale=0.3, cap=0.4, least=0.06, color="ink",
                   skip=lambda x, y: abs(math.hypot(x, y) - 1) < 0.12)
        line_with_arrow(c, LOOP, color="accent", width=style.CURVE, at=0.3, head=0.1)
        c.point((1, 0), "A", pos="right", color="accent")
        c.caption = cap
