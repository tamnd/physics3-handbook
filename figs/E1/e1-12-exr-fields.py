"""E1, Chapter 12, fig:mxw-exr-fields. Arrows of three plane fields on a grid from -1 to 1: (x, -y), (-y, x) and
(x, y)."""

import numpy as np
from _e1_12 import arrow_field

from phb.figlib import FULL, figure

ALT = ("Three panels of arrows on a square grid. (a) The field x, minus y: arrows come in along the y axis and go "
       "out along the x axis, like a saddle. (b) The field minus y, x: arrows go round the origin anticlockwise. "
       "(c) The field x, y: arrows point straight out from the origin. In each panel the arrows grow with the "
       "distance from the origin.")

XS = np.arange(-1.0, 1.01, 0.5)


@figure("e1-12-exr-fields", size=(FULL, 1.8), panels=3, alt=ALT)
def exr_fields(a, b, c):
    for p, f, cap in ((a, lambda x, y: (x, -y), "$(x, -y)$"), (b, lambda x, y: (-y, x), "$(-y, x)$"),
                      (c, lambda x, y: (x, y), "$(x, y)$")):
        p.view(-1.3, 1.3, -1.3, 1.3)
        p.segment((-1.25, 0), (1.25, 0), color="light", width=0.4)
        p.segment((0, -1.25), (0, 1.25), color="light", width=0.4)
        arrow_field(p, f, XS, XS, 0.32)
        p.caption = cap
