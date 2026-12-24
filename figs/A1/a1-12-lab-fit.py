"""A1, Chapter 12, fig:bbg-lab-fit. The 43 points of FIRAS on COBE with the Planck curve that fits them best, the
result of the lab of section 07.

Data: data/A1/cobe-firas, the 43 points of Table 4 of Fixsen and others 1996 (fixsen1996), as the file
firas_monopole_spec_v1.txt of NASA LAMBDA: the intensity I_nu in MJy/sr against the wavenumber 1/lambda in cm^-1, with
the 1-sigma error of each point (diagonal only). The curve is B_nu(T) at the temperature that makes
chi2 = sum ((I_i - B_nu(nu_i, T)) / sigma_i)^2 smallest, with T the only free value (firas_fit in _a1_12.py). The top
axis gives the frequency, 29.9792458 GHz per cm^-1.

The fit: T = 2.725015 K, sigma_T = 7.6 uK (quoted as 8 uK: chi2 is 1 above its lowest value at 2.725008 K and
2.725023 K), chi2_min = 45.1 for 43 - 1 = 42 degrees of freedom. If the amplitude is left free as well, chi2 falls
only to 45.04, with T = 2.725010 K and an amplitude of 1.000008, so it stays fixed at 1. The fit finds the 2.725 K of
the curve the file was made from (fixsen2002) to within its scatter; the book's 2.72548 K (fixsen2009) gives
chi2 = 3800 against these errors, and it is not drawn.

The error bars are drawn 100 times longer than they are, as in fig:bbg-firas; even so most of them hide behind the dots.

Numbers checked below: 43 points from 2.27 to 21.33 cm^-1; T_best, sigma_T and chi2_min as above; the curve at T_best
peaks at 2.8214 k T / (h c) = 5.344 cm^-1 = 160.2 GHz, and the highest point is 383.478 MJy/sr at 5.45 cm^-1.
"""

import numpy as np
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

import _a1_12 as s

K, I, SIG = s.firas()
assert len(K) == 43 and K[0] == 2.27 and K[-1] == 21.33
T_BEST, SIG_T, CHI2_MIN = s.firas_fit()
assert round(T_BEST, 6) == 2.725015 and 7.5e-6 < SIG_T < 7.7e-6 and round(CHI2_MIN, 1) == 45.1, (T_BEST, SIG_T)
assert round(T_BEST - SIG_T, 6) == 2.725008 and round(T_BEST + SIG_T, 6) == 2.725023
assert s.firas_chi2(2.72548) > 3700
GHZ = s.GHZ_PER_CM
X_PEAK = 2.821439372                       # the root of x = 3 (1 - exp(-x))
K_PEAK = X_PEAK * s.K_SI * T_BEST / (s.H_SI * s.C_SI * 100)
assert abs(K_PEAK - 5.344) < 0.001 and abs(K_PEAK * GHZ - 160.2) < 0.05, K_PEAK
assert K[np.argmax(I)] == 5.45 and abs(I.max() - 383.478) < 1e-6
SCALE = 100                                # the error bars are drawn this many times longer

XR, YR = (0.0, 22.0), (0.0, 440.0)
GT = [100, 200, 300, 400, 500, 600]

ALT = ("A graph of the brightness of the cosmic microwave background against the wavenumber, from 0 to 22 per "
       "centimetre, with the frequency in gigahertz along the top. The 43 measurements of FIRAS on COBE are dots "
       "that rise to a peak of 383 megajanskys per steradian at 5.4 per centimetre, or 160 gigahertz, and fall to "
       "nearly 0 at 21 per centimetre. The Planck curve that fits them best, at 2.725015 K, goes through the middle "
       "of every dot. The error bars, drawn 100 times longer than they are, stay hidden behind the dots except at "
       "the highest frequencies.")


@figure("a1-12-lab-fit", size=(FULL, 2.9), aspect="auto", alt=ALT)
def lab_fit(c):
    f = ph.Frame(c, XR, YR, box=(0, 0, 9.4, 4.3))
    f.axes(r"1/\lambda", r"I_\nu", r"cm^{-1}", r"MJy/sr", xticks=[0, 5, 10, 15, 20],
           yticks=[0, 100, 200, 300, 400])
    for g in GT:
        c.tick(f(g / GHZ, YR[1]), (0, 1))
        if g > 100:   # the 100 would sit on the title of the y axis
            c.label(f(g / GHZ, YR[1]), str(g), pos="above", size="footnotesize", gap=2.6, tick=True)
    c.path([f(XR[0], YR[1]), f(XR[1], YR[1])], color="ink", width=style.AXIS)
    c.label(f(XR[1], YR[1]) + (0.15, 0), r"\nu\;(\mathrm{GHz})", pos="right")
    f.curve(lambda k: float(s.firas_bnu(k, T_BEST)), 0.05, XR[1], color="accent", n=400)
    f.errorbars(K, I, SCALE * SIG, color="ink", r=1.3, cap=2.0)
    # the key, top right
    x0, y0 = 12.6, 405
    ph.errorbars(c, [f(x0, y0)[0]], [f(x0, y0)[1]], [0.12], color="ink", r=1.3, cap=2.0)
    c.text(f(x0, y0) + (0.25, 0), "COBE FIRAS, 43 points", pos="right", size="footnotesize")
    c.text(f(x0, y0 - 32) + (0.25, 0), "error bars drawn 100 times longer", pos="right", size="footnotesize")
    c.path([f(x0, y0 - 70) + (-0.18, 0), f(x0, y0 - 70) + (0.18, 0)], color="accent", width=style.CURVE)
    c.text(f(x0, y0 - 70) + (0.25, 0), "best fit: 2.725015 K", pos="right", size="footnotesize")
