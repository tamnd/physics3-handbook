"""F3, Chapter 6, fig:dvc-source-sink. A source, a sink and a uniform flow, each with small square boxes.

(a) v = c (x, y) with c = 1 (units of the drawing), divergence 2c everywhere; (b) v = -c (x, y), divergence -2c;
(c) a uniform flow, divergence 0 (asserted). Two dashed boxes in each panel, one at the centre and one away from it,
to show that the divergence of (a) and (b) is the same away from the centre.
"""

import numpy as np
from _f3_06 import arrow_grid, box, div2, source, uniform

from phb.figlib import FULL, figure

C = 1.0
FIELDS = (lambda x, y: source(x, y, C), lambda x, y: source(x, y, -C), lambda x, y: uniform(x, y, 1.0))
for f, d in zip(FIELDS, (2 * C, -2 * C, 0.0)):
    assert abs(div2(f, 0.6, -0.4) - d) < 1e-6

ALT = ("Three square panels of arrows, each with two small dashed square boxes, one at the centre and one to the "
       "upper right. (a) The arrows point away from the centre and grow longer farther out. (b) The arrows point "
       "toward the centre and grow longer farther out. (c) All the arrows are the same, pointing to the right.")

G = np.arange(-1.2, 1.21, 0.4)


@figure("f3-06-source-sink", size=(FULL, 1.9), panels=3, alt=ALT)
def sources(a, b, c):
    for cv, f, cap in zip((a, b, c), FIELDS, ("a source", "a sink", "a uniform flow")):
        cv.view(-1.5, 1.5, -1.5, 1.5)
        cv.rounded_rect(-1.5, -1.5, 1.5, 1.5, 0.1, color="muted", width=0.4)
        arrow_grid(cv, f, G, G, scale=0.22, cap=0.36)
        box(cv, (0.0, 0.0), 0.5, color="accent")
        box(cv, (0.8, 0.8), 0.5, color="accent")
        cv.caption = cap
