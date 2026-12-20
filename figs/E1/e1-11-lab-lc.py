"""E1, Chapter 11, fig:lac-lab-lc. The simulated run of lab:lac-nail-lc (not a measurement): the square of the peak
frequency, f0^2 in kHz^2, against 1/C in 1/uF, for the secondary of 400 turns and the capacitors 4.62, 10.3, 21.5 and
48.1 uF. Each peak is found to 1 percent, so the error bar of f0^2 is 2 f0 df. The line is the weighted least squares
line through the origin. In these units its slope is the slope in 1/H: 5.35, so L2 = 1/(4 pi^2 5.35) = 4.74 mH. The
data come from _e1_11_lab."""

import math

import numpy as np
from _e1_11_lab import C_READ, F_ERR, F_PEAK, L2_FOUND, SLOPE2

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

XS = 1e-6 / C_READ                          # 1/uF
YS = (F_PEAK / 1e3) ** 2                    # kHz^2
YERR = 2 * F_PEAK * F_ERR / 1e6
assert round(SLOPE2, 2) == 5.35 and round(L2_FOUND * 1e3, 2) == 4.74
assert np.allclose(YS / XS, (F_PEAK ** 2) * C_READ)       # kHz^2 uF = Hz^2 F: the slope is in 1/H

ALT = ("A graph of the square of the peak frequency in kilohertz squared, from 0 to 1.4, against one over the "
       "capacitance in inverse microfarads, from 0 to 0.25. Four points with small error bars lie on a straight line "
       "through the origin of slope 5.35.")


@figure("e1-11-lab-lc", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def lab_lc(c):
    f = ph.Frame(c, (0, 0.25), (0, 1.4), box=(0, 0, 3.0, 2.1))
    f.axes(r"1/C\;(\mu\mathrm{F}^{-1})", r"f_0^2", yunit=r"kHz^2", xticks=[0, 0.05, 0.1, 0.15, 0.2, 0.25],
           yticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4])
    f.curve(lambda x: SLOPE2 * x, 0, 0.25, color="accent")
    f.errorbars(XS, YS, yerr=YERR, color="ink", r=2.0)
    for x, cap in zip(XS, C_READ):
        c.label(f(x, SLOPE2 * x), rf"{cap * 1e6:.3g}\ \mu\mathrm{{F}}", pos="below right", size="small")
    c.text(f(0.06, 1.1), "slope 5.35 H$^{-1}$", pos="right", color="accent")
