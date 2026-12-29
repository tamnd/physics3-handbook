"""E3, Chapter 13, fig:lim-exr-slant. A radio wave sent at a slant into a flat layer of the ionosphere.

A sketch, not to scale, in the units of the drawing. The ground is y = 0, the layer is the tinted band 1.0 < y < 2.0.
The sender S = (-2.2, 0) sends the ray at theta0 = 45 degrees from the vertical; it goes straight up to the bottom of
the layer. In the layer n^2 = 1 - a z, with z the height above the bottom, and Snell's law sin(theta0) = n sin(theta)
makes the path a parabola z = z_t - a (x - x_t)^2 / (4 sin^2 theta0) that turns at z_t = cos^2(theta0)/a, where n =
sin(theta0); a is chosen so that z_t = 0.6. The slope of the parabola where it meets the bottom of the layer equals
cot(theta0), so the ray has no kink there (asserted). The ray comes down symmetrically to the receiver.
"""

import math

import numpy as np

from _e3_13 import W
from phb.figlib import figure, physics as ph, style

TH0 = 45.0
P = math.sin(math.radians(TH0))
H0 = 1.0
ZT = 0.6
AA = math.cos(math.radians(TH0)) ** 2 / ZT
HALF = 2 * P * math.cos(math.radians(TH0)) / AA
S = np.array([-2.2, 0.0])
B1 = S + H0 * np.array([math.tan(math.radians(TH0)), 1.0])
XT = B1[0] + HALF
B2 = np.array([XT + HALF, H0])
RX = np.array([B2[0] + (B1[0] - S[0]), 0.0])
assert abs(AA * HALF / (2 * P * P) - 1 / math.tan(math.radians(TH0))) < 1e-12
assert abs(math.sqrt(1 - AA * ZT) - P) < 1e-12
XS = np.linspace(B1[0], B2[0], 81)
ZS = H0 + ZT - AA * (XS - XT) ** 2 / (4 * P * P)

ALT = ("A sketch, not to scale. A sender on flat ground sends a radio wave up at a slant, at the angle theta 0 from the "
       "vertical. The wave goes straight up to the bottom of a shaded layer, the ionosphere. In the layer it bends away "
       "from the vertical, turns over at its highest point and comes back down along a mirror path to a receiver far "
       "from the sender.")


@figure("e3-13-exr-slant", size=(W(0.8), 1.4), alt=ALT)
def exr_slant(c):
    c.region([(-2.6, H0), (2.6, H0), (2.6, 2.0), (-2.6, 2.0)], color="accent", k=0.88)
    ph.ground(c, -2.6, 2.6, 0.0)
    c.arrow(S, S + 0.6 * (B1 - S), color="accent", width=style.CURVE)
    c.segment(S + 0.6 * (B1 - S), B1, color="accent", width=style.CURVE)
    c.path(np.stack([XS, ZS], axis=1), color="accent", width=style.CURVE)
    c.arrow(B2, B2 + 0.6 * (RX - B2), color="accent", width=style.CURVE)
    c.segment(B2 + 0.6 * (RX - B2), RX, color="accent", width=style.CURVE)
    c.segment(S, S + (0.0, 0.75), color="muted", width=style.CONSTR, dash="dashed")
    c.arc(S, 0.5, 90 - TH0, 90, color="ink", width=style.CTRL)
    c.label(S + 0.5 * np.array([math.cos(math.radians(90 - TH0 / 2)), math.sin(math.radians(90 - TH0 / 2))]),
            r"\theta_0", pos="above right", gap=1)
    c.text(S, "sender", pos="below", gap=3)
    c.text(RX, "receiver", pos="below", gap=3)
    c.text((-2.5, 1.75), "ionosphere", pos="right")
