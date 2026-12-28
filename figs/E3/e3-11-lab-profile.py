"""E3, Chapter 11, fig:fop-lab-profile. The profile of a slit from a simulated photo, not a measurement.

The model: a slit a = 0.102 mm wide, a wall L = 2000 mm away, LAM = 650e-6 mm. At the distance X on the wall the
irradiance is I = sinc^2(pi a sin(atan(X/L))/LAM), in units of the centre (the exact angles). The phone stores the
pixel value p = 255 (k I + bg)^(1/2.2), with k = (246/255)^2.2 (the centre gives 246) and bg = (8/255)^2.2 (the
dark value 8 of the room), plus noise of sd 1.5 pixel values (numpy default_rng(11)), rounded and kept in 0..255.
One value every 0.25 mm, X from -50 to 50 mm.
(a) p against X (mm), from 0 to 255, as a thin accent line through the 401 values. A note "simulated" stands at the
    upper right inside the frame.
(b) The values converted back, ((p/255)^2.2 - bg)/k, every 4th one (1 mm apart) as ink dots, and the model I as an
    accent line, with the vertical axis from 0 to 0.06 (a value pushed below 0 by the noise on the dark floor is
    drawn at 0). The centre runs off the top: the dots above 0.06 are not
    drawn, the line stops at the top edge, and a label "centre: 1" stands above the top edge at X = 0.
Asserted: lambda L/a = 12.7 mm; the model tops of the side bands at X = 18.23, 31.34 and 44.25 mm (to 0.1 mm:
18.2, 31.3 and 44.2, as in the text) with the heights 0.0472, 0.0165 and 0.0083, which round to the 0.047, 0.016
and 0.008 of the text (the second is 0.01648); the simulated
pixel values at the samples nearest 18, 31 and 44 mm on both sides lie within 5 of the table values 60, 40 and 28;
the centre gives 246 and the dark ground 8.
"""

import math

import numpy as np

from _e3_11b import W, sinc
from phb.figlib import figure, style
from phb.figlib import physics as ph

LAM, L, A = 650e-6, 2000.0, 0.102          # mm
assert round(LAM * L / A, 1) == 12.7
K, BG = (246 / 255) ** 2.2, (8 / 255) ** 2.2


def model(x):
    """The irradiance of the slit on the wall, in units of the centre."""
    return sinc(math.pi * A * np.sin(np.arctan(np.asarray(x, float) / L)) / LAM) ** 2


def pix(i):
    return 255 * (K * np.asarray(i, float) + BG) ** (1 / 2.2)


assert round(float(pix(1.0))) == 246 and round(float(pix(0.0))) == 8
_xf = np.linspace(10, 50, 40001)
_if = model(_xf)
_top = [k for k in range(1, len(_xf) - 1) if _if[k] > _if[k - 1] and _if[k] > _if[k + 1]]
assert [round(float(_xf[k]), 1) for k in _top] == [18.2, 31.3, 44.2], "the model tops"     # 18.23, 31.34, 44.25
assert [round(float(_if[k]), 4) for k in _top] == [0.0472, 0.0165, 0.0083], "the heights"     # 0.01648
assert [round(float(_if[k]), 3) for k in _top] == [0.047, 0.016, 0.008], "the heights of the text"
XS = np.linspace(-50.0, 50.0, 401)
P = np.clip(np.round(pix(model(XS)) + np.random.default_rng(11).normal(0.0, 1.5, XS.size)), 0, 255)
for _x, _p in ((18, 60), (31, 40), (44, 28)):
    for _s in (1, -1):
        assert abs(P[int(np.argmin(np.abs(XS - _s * _x)))] - _p) <= 5, "the noisy pixel values"
CONV = ((P / 255) ** 2.2 - BG) / K
TOP = 0.06
BOXA = (0.0, 0.0, 3.4, 1.7)

ALT = ("Two graphs of one simulated photo of the pattern of a slit 102 micrometres wide on a wall 2.00 metres away, "
       "in red light of 650 nanometres, against the distance X along the wall from minus 50 to 50 millimetres; a "
       "note says simulated. (a) The pixel values as the phone stores them, from 0 to 255: a tall centre at 246, "
       "and side bands that still look strong, with tops near 60, 40 and 28 at 18, 31 and 44 millimetres on each "
       "side, over a dark floor of about 8, with a little noise. (b) The same values converted to irradiance in "
       "units of the centre, as dots, on a vertical axis that stops at 0.06, with the model of the slit as a line. "
       "The centre runs off the top, marked centre: 1. The dots follow the line: the side bands have tops of "
       "about 0.047, 0.016 and 0.008.")


@figure("e3-11-lab-profile", size=(W(1.0), 2.1), panels=2, share=True, alt=ALT)
def profile(a, b):
    xt = [-50, -25, 0, 25, 50]
    # ------------------------------------------------------------------------------------ (a) the pixel values
    f = ph.Frame(a, (-50, 50), (0, 255), box=BOXA)
    f.axes(r"X\;(\mathrm{mm})", "p", xticks=xt, yticks=[0, 100, 200], grid=False, over=(0.2, 0.15))
    f.curve((XS, P), color="accent", width=style.VECTOR)
    a.text(f(50, 255), "simulated", pos="below left", gap=2)
    a.caption = "pixel values"
    # ------------------------------------------------------------------------------------ (b) the irradiance
    g = ph.Frame(b, (-50, 50), (0, TOP), box=BOXA)
    g.axes(r"X\;(\mathrm{mm})", r"I/I_0", xticks=xt, yticks=[0, 0.02, 0.04, 0.06], grid=False, over=(0.2, 0.15))
    xm = np.linspace(-50, 50, 4001)
    im = model(xm)
    run = []
    for x, v in zip(xm, im, strict=True):
        if v <= TOP:
            run.append((x, v))
        elif run:
            g.curve((np.array([p[0] for p in run]), np.array([p[1] for p in run])), color="accent",
                    width=style.CURVE)
            run = []
    if run:
        g.curve((np.array([p[0] for p in run]), np.array([p[1] for p in run])), color="accent", width=style.CURVE)
    for x, v in zip(XS[::4], CONV[::4], strict=True):
        if v <= TOP:
            b.point(g(x, max(v, 0.0)), r=1.2)
    b.text(g(0, TOP), "centre: 1", pos="above", gap=2)
    b.caption = "irradiance"
