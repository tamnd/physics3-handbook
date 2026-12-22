"""F4, Chapter 3, fig:ftr-gauss-path. The transform of a Gaussian by a shift of the path.

(a) The plane of z = t + i sigma^2 omega, with sigma^2 omega = 1: the real axis from -R to R and the line Im z = 1
from R back to -R (accent, with arrows), joined by the short sides Re z = +-R (dashed), for R = 3. e^(-z^2/2) has no
pole, so the integral round the rectangle is zero; the two short sides carry at most e^(-(R^2 - 1)/2) = 0.0183 each
(asserted), which goes to zero as R grows. (b) The pulse e^(-t^2/2 sigma^2) against t/sigma (ink) and its transform
f~/(sigma sqrt(2 pi)) = e^(-sigma^2 omega^2/2) against sigma omega (accent, dashed), the same bell: a trapezoid sum
of the transform at sigma omega = 1 gives e^(-1/2) = 0.607 (asserted). Dots at +-1 and 0.607.
"""

import math

import numpy as np
from _f4_01 import xy, zaxes
from _f4_02 import along
from _f4_03 import gauss

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

R = 3.0
SIDE = math.exp(-(R * R - 1) / 2)
assert round(SIDE, 4) == 0.0183
T = np.linspace(-12, 12, 24001)
FT1 = float(np.trapezoid(gauss(T) * np.cos(T), T)) / math.sqrt(2 * math.pi)
assert abs(FT1 - math.exp(-0.5)) < 1e-9 and round(FT1, 3) == 0.607

ALT = ("(a) A complex plane with a coloured rectangle: its lower side runs along the real axis from minus R to R, "
       "and its upper side, at the height 1, runs back from R to minus R; arrows show the direction. The two short "
       "vertical sides are dashed. (b) A single bell-shaped curve of height 1 against a horizontal axis from minus 3 "
       "to 3, drawn twice, once dark and once dashed in colour, with dots where it has fallen to about 0.6 at plus "
       "and minus 1.")


@figure("f4-03-gauss-path", size=(FULL, 1.9), panels=2, ratios=(1.1, 1.0), share=False, alt=ALT)
def gauss_path(a, b):
    a.view(-3.8, 4.0, -0.75, 1.75)
    zaxes(a, -3.6, 3.6, -0.5, 1.5, xticks=[], yticks=[], names=("t", ""))
    low = np.linspace(-R, R, 100) + 0j
    up = np.linspace(R, -R, 100) + 1j
    a.path(xy(low), color="accent", width=style.CURVE)
    a.path(xy(up), color="accent", width=style.CURVE)
    along(a, xy(low), 0.5, color="accent", width=style.CURVE)
    along(a, xy(up), 0.5, color="accent", width=style.CURVE)
    for s in (-1, 1):
        a.path([(s * R, 0.0), (s * R, 1.0)], color="ink", width=style.CTRL, dash="dashed")
    a.label((-R, 0.0), "-R", pos="below", gap=2)
    a.label((R, 0.0), "R", pos="below", gap=2)
    a.label((1.6, 1.0), "\\operatorname{Im}z = 1", pos="above", gap=3)
    a.caption = "the shifted path"

    f = ph.Frame(b, (-3, 3), (0, 1.1), box=(0, 0, 2.4, 1.6))
    f.axes("t/\\sigma,\\ \\sigma\\omega", "", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[0, 0.5, 1], grid=False)
    u = np.linspace(-3, 3, 601)
    f.curve((u, gauss(u)), color="ink", width=style.CURVE)
    f.curve((u, gauss(u)), color="accent", width=style.CURVE, dash="dashed")
    for s in (-1, 1):
        f.point(s, math.exp(-0.5), r=1.8)
    b.caption = "the pulse and its transform"
