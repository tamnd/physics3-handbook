"""E3, Chapter 12, fig:grt-blaze. A blazed grating, a sketch not to scale.

(a) Four sawtooth grooves of period d = 1: each facet rises at the blaze angle theta_B = 17.5 degrees (the grating
of 1200 lines/mm blazed for 500 nm in the text) from (k, 0) to (k + 1, tan theta_B), then drops straight down; the
body of the grating below is tinted. The tilt theta_B is marked at the foot of the last facet, against the dotted
line of the surface. On the second facet the grating normal (vertical) and the facet normal (-sin theta_B,
cos theta_B) are dashed, with the angle theta_B between them. In the Littrow arrangement the light comes in along
the facet normal onto the third facet, and the first order of lambda_B goes straight back along it: two parallel
arrows 0.12 apart, in ink and in the accent. The period d is marked below.
(b) The share of the light in the orders -1, 0 and 1 against lambda/lambda_B from 0.4 to 2.5, in the simple picture
of one facet as a mirror (exr:grt-blaze-range): eta_m = sinc^2(pi (m - lambda_B/lambda)) (blaze_eta of _e3_12).
The order 1 in the accent, the order 0 dashed and the order -1 dotted, in ink. At lambda_B the order 1 takes all of
it, eta_1 = 1 and eta_0 = eta_-1 = 0 (asserted). eta_1 falls to one half at 0.69 lambda_B and 1.80 lambda_B
(BLAZE_HALF of _e3_12 = 0.6930, 1.7952, asserted), marked by dotted lines.
"""

import math

import numpy as np

from _e3_12 import BLAZE_HALF, W, blaze_eta
from phb.figlib import FILL, figure, style
from phb.figlib import physics as ph

TB = 17.5
H = math.tan(math.radians(TB))
NF = np.array([-math.sin(math.radians(TB)), math.cos(math.radians(TB))])
UF = np.array([math.cos(math.radians(TB)), math.sin(math.radians(TB))])
assert abs(math.degrees(math.asin(500 / (2 * 1e6 / 1200))) - TB) < 0.05
assert abs(float(blaze_eta(1, 1.0)) - 1) < 1e-12 and float(blaze_eta(0, 1.0)) < 1e-30 and \
    float(blaze_eta(-1, 1.0)) < 1e-30
assert [round(v, 2) for v in BLAZE_HALF] == [0.69, 1.80]
XS = np.linspace(0.4, 2.5, 2101)

ALT = ("Two panels. (a) A sketch of a blazed grating: a sawtooth surface of four grooves, a distance d apart, each "
       "a flat facet tilted by the blaze angle theta B. On one facet the normal of the grating and the normal of "
       "the facet are drawn, theta B apart. The light comes in along the normal of a facet, and the first order of "
       "the blaze wavelength goes straight back along it. (b) A graph of the share of the light in the orders minus "
       "1, 0 and 1 against the wavelength over the blaze wavelength, from 0.4 to 2.5. The order 1 takes all of "
       "the light at 1, where the orders 0 and minus 1 have none, and half of it at 0.69 and at 1.80. The "
       "order 0 grows at long wavelengths; the order minus 1 stays small.")


@figure("e3-12-blaze", size=(W(1.0), 2.0), panels=2, share=False, ratios=(1.1, 1.0), alt=ALT)
def blaze(a, b):
    # (a) the sawtooth
    prof = [(0.0, 0.0)]
    for k in range(4):
        prof += [(k + 1.0, H), (k + 1.0, 0.0)]
    a.path(prof + [(4.0, -0.3), (0.0, -0.3)], color=None, closed=True, fill="light", layer=FILL)
    a.path(prof, color="ink", width=style.VECTOR)
    a.segment((3.0, 0.0), (3.75, 0.0), color="ink", width=style.CTRL, dash="dotted")
    a.angle((3.0, 0.0), (4.0, 0.0), (4.0, H), r"\theta_\mathrm{B}", r=30)
    m2 = np.array([1.5, H / 2])
    a.segment(m2, m2 + (0.0, 1.25), color="ink", width=style.CTRL, dash="dashed")
    a.segment(m2, m2 + 1.25 * NF, color="ink", width=style.CTRL, dash="dashed")
    a.angle(m2, m2 + (0.0, 1.0), m2 + NF, r"\theta_\mathrm{B}", r=36)
    m3 = np.array([2.5, H / 2])
    a.arrow(m3 + 0.06 * UF + 1.7 * NF, m3 + 0.06 * UF, color="ink", width=style.VECTOR)
    a.arrow(m3 - 0.06 * UF, m3 - 0.06 * UF + 1.7 * NF, color="accent", width=style.CURVE)
    a.label(m3 - 0.06 * UF + 1.7 * NF, r"m = 1,\ \lambda_\mathrm{B}", pos="above", gap=2)
    ph.dimension(a, (0.0, -0.3), (1.0, -0.3), "d", offset=-0.12, color="ink")
    # (b) the shares of the orders
    f = ph.Frame(b, (0.4, 2.5), (0.0, 1.05), box=(0.0, 0.0, 2.3, 1.55))
    f.axes(r"\lambda/\lambda_\mathrm{B}", r"\eta_m", xticks=[0.5, 1, 1.5, 2, 2.5], yticks=[0, 0.5, 1], grid=False,
           over=(0.15, 0.12))
    for x in BLAZE_HALF:
        b.segment(f(x, 0.0), f(x, 0.5), color="ink", width=style.CTRL, dash="dotted")
    b.segment(f(0.4, 0.5), f(BLAZE_HALF[1], 0.5), color="ink", width=style.CTRL, dash="dotted")
    b.label(f(BLAZE_HALF[0], 0.25), "0.69", pos="right", gap=2)
    b.label(f(BLAZE_HALF[1], 0.5), "1.80", pos="above right", gap=2)
    for m, col, dash, w in ((-1, "ink", "dotted", style.VECTOR), (0, "ink", "dashed", style.VECTOR),
                            (1, "accent", "solid", style.CURVE)):
        f.curve((XS, blaze_eta(m, XS)), color=col, width=w, dash=dash)
    b.label(f(1.0, 1.0), "m = 1", pos="above", gap=3)
    b.label(f(2.5, float(blaze_eta(0, 2.5))), "m = 0", pos="right", gap=3)
    b.label(f(2.5, float(blaze_eta(-1, 2.5))), "m = -1", pos="above", gap=3)
