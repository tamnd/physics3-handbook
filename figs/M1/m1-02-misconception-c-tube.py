"""M1, Chapter 2, fig:misconception-c-tube.

The curved tube of mis:curved-tube (McCloskey, Caramazza and Green 1980), seen from above. The tube is half a circle
that lies flat on a table; a ball goes through it counterclockwise and leaves at the right end, moving up the page.
After it leaves, no force acts on it sideways, so it goes on along the tangent (solid, accent). The dashed curve is
the path that many people draw.
"""

import math

import numpy as np

from phb.figlib import HALF, figure

R, WT = 1.0, 0.09            # the radius of the tube and half its width

ALT = ("A half-circle tube lies flat, open at the top, seen from above. A ball leaves its right end moving up the "
       "page. A solid straight line continues straight up from the end of the tube. A dashed line bends to the left, "
       "continuing the curve of the tube.")


@figure("m1-02-misconception-c-tube", size=(HALF, 2.5), alt=ALT)
def tube(c):
    for r in (R - WT, R + WT):
        c.arc((0, 0), r, 180, 360, color="ink", width=0.8)
    for a in (180, 360):
        t = math.radians(a)
        c.segment(((R - WT) * math.cos(t), (R - WT) * math.sin(t)), ((R + WT) * math.cos(t), (R + WT) * math.sin(t)),
                  color="ink", width=0.8)
    c.curve([(R, 0), (R, 1.4)], color="accent")
    c.arrow((R, 1.1), (R, 1.4), color="accent", width=1.2)
    t = np.radians(np.linspace(0, 75, 40))
    c.curve(np.stack([R * np.cos(t), R * np.sin(t)], axis=1), color="muted", dash="dashed")
    c.circle((R, 0.0), 0.07, color="ink", width=0.6, fill="white")
    c.arrow((-0.35, -R - 0.3), (0.35, -R - 0.3), color="ink", width=0.6)
    c.label((R, 1.4), r"\text{observed}", pos="right", color="accent")
    c.label((R * math.cos(math.radians(75)), R * math.sin(math.radians(75))), r"\text{expected by many}", pos="above",
            color="muted")
    c.label((0, -R - 0.3), r"\text{ball}", pos="below")
