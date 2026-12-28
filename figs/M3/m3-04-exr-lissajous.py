"""M3, Chapter 4, fig:noe-exr-lissajous. The puck of @exr:noe-lissajous: 0.10 kg held by springs of 1.0 N/m along x
and 4.0 N/m along y, started at (0.10 m, 0) with the velocity (0, 0.40 m/s). Then x = 0.10 cos(3.16 t) and
y = 0.0632 sin(6.32 t): a figure of eight through the pin that closes after 1.99 s."""

import math

import numpy as np

from phb.figlib import HALF, figure, style

M, KX, KY = 0.10, 1.0, 4.0
WX, WY = math.sqrt(KX / M), math.sqrt(KY / M)
PERIOD = 2 * math.pi / WX
assert abs(PERIOD - 1.99) < 0.005
T = np.linspace(0.0, PERIOD, 600)
X, Y = 0.10 * np.cos(WX * T), 0.40 / WY * np.sin(WY * T)
assert abs(Y.max() - 0.0632) < 0.0001
ALT = ("An air table seen from above with a pin at the centre. The path of the puck is a figure of eight that "
       "crosses itself at the pin, 0.2 metres wide and about 0.13 metres high. The puck starts at the right end "
       "moving straight up.")


@figure("m3-04-exr-lissajous", size=(HALF, 2.0), alt=ALT)
def lissajous(a):
    a.segment((-0.14, 0), (0.14, 0), color="muted", width=style.CONSTR, dash="dotted")
    a.segment((0, -0.09), (0, 0.09), color="muted", width=style.CONSTR, dash="dotted")
    a.label((0.14, 0), "x", pos="right", gap=2)
    a.label((0, 0.09), "y", pos="above", gap=2)
    a.path(np.stack([X, Y], axis=1)[::3], color="series1", width=style.VECTOR, closed=True)
    a.point((0.10, 0), color="series1", r=2.0)
    a.arrow((0.10, 0), (0.10, 0.045), color="series1")
    a.circle((0, 0), 0.004, color="ink", width=style.CTRL, fill="white")
