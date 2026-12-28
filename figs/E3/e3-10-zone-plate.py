"""E3, Chapter 10, fig:dif-zone-plate. A zone plate with the first zone rho_1 = 0.50 mm in radius, computed.

(a) The plate face on, in mm: the cuts at rho_n = 0.50 mm sqrt(n), n = 1 to 20, the even zones (2, 4, ..., 20)
    black and the odd ones open (white). The outer radius is rho_20 = 2.236 mm, so the plate is 4.5 mm across
    (asserted). A scale bar shows 1 mm.
(b) The irradiance on the axis in light of LAM = 650 nm, relative to the open beam, against L (linear, m):
    I/I_A = zone_plate(f/L) of _e3_10, the sum over the ten open zones of the field of each, with the focal length
    f = rho_1^2/lambda = 0.385 m (eq:dif-zone-plate). At f, f/3 and f/5 every open zone adds 2 E_A, so
    I = 20^2 = 400 (asserted to 1e-6), and at f/2 the sum is zero (asserted). The peaks narrow as 1/u^2 in L
    (u = f/L): the half width to the first zero is about f/(10 u^2), 38 mm at f, 4.3 mm at f/3 and 1.5 mm at f/5,
    so the curve is sampled on 6001 points from XL0 to XL1 m plus 801 points across +-6 mm about each focus and the
    three foci themselves. The plot starts at XL0 = 0.06 m, not 0.05 m: the next focus, f/7 = 0.0549 m, would stand
    as a line on the vertical axis, and the caption names only f, f/3 and f/5. The peaks are labelled f, f/3, f/5.
"""

import math

import numpy as np

from _e3_10 import LAM, W, zone_plate
from phb.figlib import figure, style
from phb.figlib import physics as ph

RHO1 = 0.50e-3
ZONES = 20
RHO = [RHO1 * math.sqrt(n) * 1e3 for n in range(1, ZONES + 1)]        # mm
assert round(RHO[-1], 3) == 2.236 and round(2 * RHO[-1], 1) == 4.5
F = RHO1 ** 2 / LAM
assert round(F, 3) == 0.385
FOCI = [F, F / 3, F / 5]
for _L in FOCI:
    assert abs(zone_plate(F / _L, ZONES) - 400) < 1e-6
assert zone_plate(2.0, ZONES) < 1e-9
XL0, XL1, YT = 0.06, 0.8, 500.0           # room above the peaks for the labels f/5 and f/3
assert F / 7 < XL0 < F / 5

LS = np.linspace(XL0, XL1, 6001)
for _L in FOCI:
    LS = np.concatenate([LS, np.linspace(_L - 0.006, _L + 0.006, 801), [_L]])
LS = np.unique(LS[(LS >= XL0) & (LS <= XL1)])
IS = zone_plate(F / LS, ZONES)
for _L in FOCI:
    assert abs(IS[np.argmin(np.abs(LS - _L))] - 400) < 1e-6

ALT = ("Two panels. (a) A zone plate seen face on: a white central disc inside 19 rings, alternately black and "
       "white, each narrower than the one inside it; the outermost ring is black, and a scale bar shows 1 "
       "millimetre. (b) A graph of the irradiance on the axis of the plate, relative to the open beam, from 0 to "
       "400, against the distance L from 0.06 to 0.8 metres. A broad peak reaches 400 at f, 0.385 metres; two far "
       "narrower spikes reach 400 at f/3 and f/5 near the left end, and the curve stays low elsewhere.")


@figure("e3-10-zone-plate", size=(W(1.0), 2.3), panels=2, ratios=(1.0, 1.55), share=False, alt=ALT)
def zone_plate_fig(a, b):
    # ------------------------------------------------------------------------------------- (a) the plate, in mm
    for n in range(ZONES, 0, -1):
        a.circle((0.0, 0.0), RHO[n - 1], color="ink" if n == ZONES else None, width=style.CTRL,
                 fill="ink" if n % 2 == 0 else "white")
    y = -RHO[-1] - 0.35
    x0 = RHO[-1] - 1.0
    a.segment((x0, y), (x0 + 1.0, y), color="ink", width=style.VECTOR)
    for x in (x0, x0 + 1.0):
        a.segment((x, y - 0.07), (x, y + 0.07), color="ink", width=style.VECTOR)
    a.label((x0 + 0.5, y), r"1\ \mathrm{mm}", pos="below", gap=2)
    # ------------------------------------------------------------------------------------- (b) the axis
    f = ph.Frame(b, (XL0, XL1), (0.0, YT), box=(0.0, 0.0, 3.0, 1.6))
    f.axes("L", r"I/I_A", "m", xticks=[0.2, 0.4, 0.6, 0.8], yticks=[0, 100, 200, 300, 400], grid=False,
           over=(0.2, 0.15))
    for i0 in range(0, len(LS) - 1, 600):
        f.curve((LS[i0:i0 + 601], IS[i0:i0 + 601]), color="accent", width=style.CURVE)
    b.label(f(F, 400), "f", pos="above", gap=2)
    b.label(f(F / 3, 400), "f/3", pos="above right", gap=1.5)
    b.label(f(F / 5, 400) + (0.05, 0.0), "f/5", pos="above", gap=2)    # nudged off the vertical axis
