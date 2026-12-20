"""F3, Chapter 1, fig:vec-slope. The weight of a box on a slope, split along and across the slope.

The slope rises to the left at alpha = 25 degrees, so that x (down the slope) and y (out of the slope) make a
right-handed pair. The weight m g, drawn 1.0 unit long, has the components m g sin(alpha) = 0.423 down the slope and
m g cos(alpha) = 0.906 into it (asserted); the angle between m g and the -y axis is alpha.
"""

import math

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

AL = 25.0
W = np.array([0.0, -1.0])

ALT = ("A wedge that rises to the left at the angle alpha, with a box on its slope. Small tilted axes: x points down "
       "the slope and y points out of the slope. From the box, the weight m g points straight down. Two thin arrows "
       "show its parts: m g sin alpha down the slope and m g cos alpha into the slope, with dashed lines that close "
       "the rectangle. The angle alpha is marked between the weight and the direction into the slope.")


@figure("f3-01-slope", size=(4.4, 2.5), alt=ALT)
def slope(c):
    s = ph.incline(c, foot=(4.2, 0), base=4.2, angle=AL, label="\\alpha", rising="left")
    b = ph.block_on(c, s, 2.9, w=0.8, h=0.5)
    p = b.center
    a, n = ph.components(c, p, W, labels=("mg\\sin\\alpha", "mg\\cos\\alpha"), axis=-AL,
                         pos=("above right", "below left"))
    assert abs(a - 1.0 * math.sin(math.radians(AL))) < 1e-9 and abs(n + 1.0 * math.cos(math.radians(AL))) < 1e-9
    ph.force(c, p, W, "m\\mathbf{g}", kind="weight", pos="below")
    e2 = np.array([math.sin(math.radians(AL)), math.cos(math.radians(AL))])
    c.angle(p, p - e2, p + W, label="\\alpha", r=24)
    ph.coord_axes(c, origin=s.at(4.0, 0.9), length=0.6, labels=("x", "y"), angle=-AL)
