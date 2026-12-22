"""F3, Chapter 10, fig:mtx-exr-tilted-axes. A box on a ramp at 25 degrees, with the old and the turned axes.

The weight of 5.0 kg is (0, -mg) in the axes x, y; in the axes x', y' turned by 25 degrees it is (-mg sin 25 deg,
-mg cos 25 deg) = (-20.72, -44.44) N with g = 9.80665 m/s^2 (asserted).
"""

import math

import numpy as np
from _f3_10 import rot

from phb.figlib import figure, style
from phb.figlib import physics as ph

TH, M, G = 25.0, 5.0, 9.80665
W = np.array([0, -M * G])
WP = rot(TH).T @ W
assert np.allclose(WP, (-20.72, -44.44), atol=5e-3) and abs(np.linalg.norm(WP) - M * G) < 1e-12

ALT = ("A ramp rising to the right at 25 degrees, with a box on its slope. From a corner of the drawing, the "
       "axes x across and y up are drawn in ink, and the axes x prime, up the slope, and y prime, out of the "
       "slope, in the accent colour. From the middle of the box an arrow points straight down, the weight m g.")


@figure("f3-10-exr-tilted-axes", size=(3.4, 2.0), alt=ALT)
def tilted(c):
    s = ph.incline(c, foot=(0, 0), base=4.0, angle=TH, label=r"25^\circ")
    ph.block_on(c, s, 2.4, w=0.8, h=0.55)
    mid = s.at(2.4, 0.275)
    ph.force(c, mid, (0, -1.0), r"m\mathbf{g}", color="ink")
    o = np.array([0.2, 1.4])
    ph.coord_axes(c, o, length=0.7, labels=("x", "y"))
    ph.coord_axes(c, o, length=0.7, labels=("x'", "y'"), angle=TH, color="accent")
    c.angle(o, o + (1, 0), o + (math.cos(math.radians(TH)), math.sin(math.radians(TH))), r=14, width=style.CTRL)
