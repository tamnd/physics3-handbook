"""F3, Chapter 6, fig:dvc-paddles. A paddle wheel carried once round the centre, in two flows.

The wheel is drawn at eight moments, every 45 degrees round a circle of radius 1 (units of the drawing), counterclock-
wise. (a) Rigid rotation: the wheel turns with the plane, at Omega, so its marked vane keeps pointing at the centre
and turns once in one trip (the angle of the mark is theta + 180 degrees at the position theta). (b) The vortex of
eq:dvc-vortex: the wheel does not turn (zero curl off the axis, asserted), so the marked vane keeps pointing up.
"""

import math

import numpy as np
from _f3_06 import curl2, paddle, vortex

from phb.figlib import FULL, figure, style

assert abs(curl2(vortex, 0.7, 0.7)) < 1e-4
R = 1.0

ALT = ("Two drawings of a small paddle wheel carried round a centre, shown at eight places on a dashed circle, with "
       "an arrow on the circle going counterclockwise. One vane of the wheel is coloured. (a) Rigid rotation: at "
       "every place the coloured vane points at the centre, so the wheel turns once as it goes round once. (b) The "
       "vortex: at every place the coloured vane points straight up, so the wheel goes round without turning.")


@figure("f3-06-paddles", size=(FULL, 2.2), panels=2, alt=ALT)
def paddles(a, b):
    for c, rigid in ((a, True), (b, False)):
        c.view(-1.45, 1.45, -1.45, 1.45)
        c.circle((0, 0), R, color="muted", width=style.CONSTR, dash="dashed")
        c.point((0, 0), r=1.4)
        t = np.radians(np.linspace(-10, 10, 20))
        c.path(np.stack([R * np.cos(t), R * np.sin(t)], 1), color="ink", width=style.VECTOR, arrow="->")
        for k in range(8):
            th = 45.0 * k + 22.5
            p = (R * math.cos(math.radians(th)), R * math.sin(math.radians(th)))
            paddle(c, p, 0.2, angle=(th + 180.0) if rigid else 90.0)
    a.caption = "rigid rotation"
    b.caption = "the vortex"
