"""F3, Chapter 7, fig:lsi-vortex-source. Circulation round a vortex and round a source.

(a) The velocity of water that turns as a solid body, v = omega (-y, x), and (b) the velocity of water that flows out
from a source, v = k (x, y), each as arrows (length 0.32 |v| with omega = k = 1, cut at 0.45) with the circle of radius
R = 1 round the centre. In (a), v is along the circle with the size omega R at each point, and the circulation is
2 pi R x omega R = 2 pi omega R^2; in (b), v is at a right angle to the circle, and the circulation is 0 (asserted).
"""

import math

import numpy as np
from _f3_05 import arrow_grid, line_with_arrow
from _f3_07 import circle_path, line_integral, swirl

from phb.figlib import figure, style


def source(x, y):
    return np.array([x, y])


assert abs(line_integral(swirl, *circle_path((0, 0), 1.0), 0, 2 * math.pi) - 2 * math.pi) < 1e-12
assert abs(line_integral(source, *circle_path((0, 0), 1.0), 0, 2 * math.pi)) < 1e-12
G = np.arange(-1.5, 1.51, 0.5)
LOOP = np.array([(math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 181)])

ALT = ("Two drawings of water seen from above, each with a circle round the centre. (a) Arrows go round the centre "
       "anticlockwise, longer far from it; on the circle they point along it. (b) Arrows point straight out from "
       "the centre, longer far from it; on the circle they cross it at a right angle.")


@figure("f3-07-vortex-source", size=(4.25, 2.1), panels=2, alt=ALT)
def vortex_source(a, b):
    for c, f, cap in ((a, swirl, "a vortex"), (b, source, "a source")):
        c.view(-1.85, 1.85, -1.85, 1.85)
        arrow_grid(c, f, G, G, scale=0.32, cap=0.45, least=0.05, color="ink",
                   skip=lambda x, y: x == 0 and y == 0)
        line_with_arrow(c, LOOP, color="accent", width=style.CURVE, at=0.32, head=0.1)
        c.label((math.cos(-0.8), math.sin(-0.8)), "R", pos="below right", color="accent", gap=2, halo=True)
        c.caption = cap
