"""A1, Chapter 12, fig:bbg-firas. The spectrum of the cosmic microwave background measured by FIRAS on COBE, with
the Planck law at 2.725 K.

Data: data/A1/cobe-firas, the 43 points of Table 4 of Fixsen and others 1996 (fixsen1996), as the file
firas_monopole_spec_v1.txt of NASA LAMBDA: the intensity I_nu in MJy/sr (1 MJy/sr = 1e-20 W m^-2 Hz^-1 sr^-1) against
the wavenumber 1/lambda in cm^-1, with the 1-sigma error of each point (diagonal only; the paper also gives errors
correlated between frequencies). The curve is B_nu at T = 2.725 K (fixsen2002), the temperature the file was made
with; the book's value is 2.72548 K (fixsen2009), which would not show at this scale. The top axis gives the frequency,
29.9792458 GHz per cm^-1.

The error bars are drawn 100 times longer than they are, and the figure says so; even then most of them hide behind
the dots. The largest error, and the largest residual, is at the last point, 21.33 cm^-1: -432 +- 282 kJy/sr from the
blackbody, 1.5 sigma; at the scale of the figure it is invisible.

Numbers checked below: 43 points from 2.27 to 21.33 cm^-1; each point minus B_nu(2.725 K) agrees with the residual
column to 10 kJy/sr; the highest point at 5.45 cm^-1 (383.5 MJy/sr); the Planck law at 2.725 K peaks at
2.8214 kT/(hc) = 5.344 cm^-1 = 160.2 GHz (the text: 5.4 cm^-1, 160 GHz); the rms of the residuals is 28 kJy/sr over
the first 42 points, 72 kJy/sr with the last one, against a peak of 383 000 kJy/sr.
"""

import math
import os

import numpy as np
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

import _a1_12 as s

T_FIRAS = 2.725
GHZ = s.C_SI * 100 / 1e9                   # GHz per cm^-1
D = ph.read_table(os.path.join(s.DATA, "cobe-firas", "extract", "firas-monopole.csv"))
K, I, RES, SIG = D["wavenumber_per_cm"], D["intensity_MJy_sr"], D["residual_kJy_sr"], D["sigma_kJy_sr"]
assert len(K) == 43 and K[0] == 2.27 and K[-1] == 21.33


def bnu(k):
    """B_nu at 2.725 K in MJy/sr, at the wavenumber k in cm^-1."""
    return s.planck_nu(np.asarray(k, float) * GHZ * 1e9, T_FIRAS) / 1e-20


assert np.max(np.abs((I - bnu(K)) * 1000 - RES)) < 10
assert K[np.argmax(I)] == 5.45 and abs(I.max() - 383.478) < 1e-6
X_PEAK = 2.821439372                       # the root of x = 3 (1 - exp(-x))
K_PEAK = X_PEAK * s.K_SI * T_FIRAS / (s.H_SI * s.C_SI * 100)
assert abs(K_PEAK - 5.344) < 0.001 and abs(K_PEAK * GHZ - 160.2) < 0.05, K_PEAK
RMS42, RMS43 = math.sqrt(np.mean(RES[:-1] ** 2)), math.sqrt(np.mean(RES ** 2))
assert abs(RMS42 - 28.2) < 0.1 and abs(RMS43 - 71.5) < 0.1, (RMS42, RMS43)
assert RES[-1] == -432 and SIG[-1] == 282
SCALE = 100                                # the error bars are drawn this many times longer

XR, YR = (0.0, 22.0), (0.0, 440.0)
GT = [100, 200, 300, 400, 500, 600]

ALT = ("A graph of the brightness of the cosmic microwave background against the wavenumber, from 0 to 22 per "
       "centimetre, with the frequency in gigahertz along the top, ticks from 100 to 600, labelled "
       "from 200. The 43 measurements of FIRAS on "
       "COBE are dots that rise from 200 megajanskys per steradian at 2.3 per centimetre to a peak of 383 at 5.4 per "
       "centimetre, or 160 gigahertz, and fall to nearly 0 at 21 per centimetre. A smooth curve, the spectrum of a "
       "blackbody at 2.725 K, goes through the middle of every dot. The error bars, drawn 100 times longer than "
       "they are, stay hidden behind the dots except at the highest frequencies.")


@figure("a1-12-firas", size=(FULL, 2.9), aspect="auto", alt=ALT)
def firas(c):
    f = ph.Frame(c, XR, YR, box=(0, 0, 9.4, 4.3))
    f.axes(r"1/\lambda", r"I_\nu", r"cm^{-1}", r"MJy/sr", xticks=[0, 5, 10, 15, 20],
           yticks=[0, 100, 200, 300, 400])
    for g in GT:
        c.tick(f(g / GHZ, YR[1]), (0, 1))
        if g > 100:   # the 100 would sit on the title of the y axis
            c.label(f(g / GHZ, YR[1]), str(g), pos="above", size="footnotesize", gap=2.6, tick=True)
    c.path([f(XR[0], YR[1]), f(XR[1], YR[1])], color="ink", width=style.AXIS)
    c.label(f(XR[1], YR[1]) + (0.15, 0), r"\nu\;(\mathrm{GHz})", pos="right")
    c.path([f(K_PEAK, 0), f(K_PEAK, float(bnu(K_PEAK)))], color="muted", width=style.CONSTR, dash="dotted")
    c.text(f(K_PEAK, 25) + (0.08, 0), "peak: 160 GHz", pos="right", size="footnotesize")
    f.curve(lambda k: float(bnu(k)), 0.05, XR[1], color="accent", n=400)
    f.errorbars(K, I, SCALE * SIG / 1000, color="ink", r=1.3, cap=2.0)
    # the key, top right
    x0, y0 = 12.6, 405
    ph.errorbars(c, [f(x0, y0)[0]], [f(x0, y0)[1]], [0.12], color="ink", r=1.3, cap=2.0)
    c.text(f(x0, y0) + (0.25, 0), "COBE FIRAS, 43 points", pos="right", size="footnotesize")
    c.text(f(x0, y0 - 32) + (0.25, 0), "error bars drawn 100 times longer", pos="right", size="footnotesize")
    c.path([f(x0, y0 - 70) + (-0.18, 0), f(x0, y0 - 70) + (0.18, 0)], color="accent", width=style.CURVE)
    c.text(f(x0, y0 - 70) + (0.25, 0), "blackbody at 2.725 K", pos="right", size="footnotesize")
