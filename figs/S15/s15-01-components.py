"""S15, Chapter 1, fig:fan-components (sec:fan-components), the still of the moving figure fan-components. A force
F from a point, drawn solid, at the angle theta = 35 degrees from the positive x axis, and its components F_x and
F_y drawn dashed from the same point along x and y, with dotted lines from their tips to the tip of F. The angle arc
lies between F_x and F. A small pair of axes stands in the corner. No numbers.
"""

import numpy as np

from _s15_01a import parts, unit

from phb.figlib import figure
from phb.figlib import physics as ph

T, F = 35.0, 2.4
P = np.array([0.0, 0.0])

ALT = ("A dot with an arrow from it, marked F, that points up and to the right. Two dashed arrows start at the same "
       "dot: one to the right along the x direction, marked F x equals F cos theta, and one straight up, marked F y "
       "equals F sin theta. Dotted lines join the tips of the dashed arrows to the tip of F and make a rectangle. "
       "An arc between the dashed arrow to the right and the arrow F is marked theta. A small pair of axes, x to "
       "the right and y up, stands at the lower right.")


@figure("s15-01-components", size=(4.2, 2.1), alt=ALT)
def components(c):
    v = F * unit(T)
    tip = ph.force(c, P, v, r"F", pos="above right")
    t1, t2 = parts(c, P, v, color="accent", labels=(r"F_x = F\cos\theta", r"F_y = F\sin\theta"),
                   pos=("below", "left"))
    c.angle(tuple(P), tuple(t1), tuple(tip), r"\theta", r=22)
    c.point(tuple(P))
    ph.coord_axes(c, (v[0] + 0.55, -0.05), length=0.4)
