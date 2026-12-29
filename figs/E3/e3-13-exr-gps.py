"""E3, Chapter 13, fig:lim-exr-gps. A satellite of navigation sends two signals through the ionosphere to a receiver.

A sketch, not to scale, in the units of the drawing. The ground is y = 0, the ionosphere the tinted band
0.9 < y < 1.5. The satellite, a small box with two panels, sits at (1.4, 2.25); the receiver, a small box on a post,
at (-1.4, 0.15). Two rays run side by side from the satellite to the receiver, 0.07 apart: the signal f1 solid, labelled on its
side, and the signal f2 dashed. Both cross the same band (asserted: both rays pass through 0.9 < y < 1.5).
"""

import numpy as np

from _e3_13 import W
from phb.figlib import figure, physics as ph, style

SAT = np.array([1.4, 2.25])
RX = np.array([-1.4, 0.15])
U = (RX - SAT) / np.linalg.norm(RX - SAT)
NRM = np.array([-U[1], U[0]])
OFF = 0.035
assert SAT[1] > 1.5 > 0.9 > RX[1]

ALT = ("A sketch, not to scale. A satellite at the upper right sends two signals, of the frequencies f 1 and f 2, "
       "along the same slanted path to a receiver on the ground at the lower left. On the way both cross a shaded "
       "band, the ionosphere.")


@figure("e3-13-exr-gps", size=(W(0.8), 1.4), alt=ALT)
def exr_gps(c):
    c.region([(-2.2, 0.9), (2.2, 0.9), (2.2, 1.5), (-2.2, 1.5)], color="accent", k=0.88)
    ph.ground(c, -2.2, 2.2, 0.0)
    x, y = SAT
    c.polygon([(x - 0.12, y - 0.1), (x + 0.12, y - 0.1), (x + 0.12, y + 0.1), (x - 0.12, y + 0.1)],
              fill="muted!45", color="ink", width=style.CTRL)
    for s in (-1, 1):
        x0, x1 = x + s * 0.16, x + s * 0.5
        c.polygon([(x0, y - 0.06), (x1, y - 0.06), (x1, y + 0.06), (x0, y + 0.06)],
                  fill="accent!20", color="ink", width=style.CTRL)
    x, y = RX
    c.segment((x, 0.0), (x, y - 0.06), color="ink", width=style.CTRL)
    c.polygon([(x - 0.12, y - 0.06), (x + 0.12, y - 0.06), (x + 0.12, y + 0.06), (x - 0.12, y + 0.06)],
              fill="muted!45", color="ink", width=style.CTRL)
    a, b = SAT + 0.15 * U, RX - 0.1 * U
    c.arrow(a + OFF * NRM, b + OFF * NRM, color="accent", width=style.CURVE)
    c.arrow(a - OFF * NRM, b - OFF * NRM, color="ink", width=style.CURVE, dash="dashed")
    m = SAT + 0.3 * (RX - SAT)
    c.label(m + 0.2 * NRM, r"f_1", pos="center")
    c.label(m - 0.2 * NRM, r"f_2", pos="center")
    c.text(SAT + (0.0, 0.1), "satellite", pos="above", gap=2)
    c.text(RX + (0.12, 0.0), "receiver", pos="right", gap=3)
    c.text((-2.1, 1.2), "ionosphere", pos="right")
