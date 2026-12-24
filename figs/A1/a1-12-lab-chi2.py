"""A1, Chapter 12, fig:bbg-lab-chi2. chi2 of the Planck fit to the 43 points of FIRAS against the temperature, near
its lowest value: a parabola.

Data: data/A1/cobe-firas, the 43 points of Table 4 of Fixsen and others 1996 (fixsen1996), as NASA LAMBDA publishes
it, with the 1-sigma error of each point (diagonal only). chi2(T) = sum ((I_i - B_nu(nu_i, T)) / sigma_i)^2 with T the
only free value (the amplitude fixed at 1; firas_chi2 and firas_fit in _a1_12.py).

The fit: T_best = 2.725015 K, chi2_min = 45.1 for 43 - 1 = 42 degrees of freedom (chi2 / dof = 1.07, so the errors of
the table are about right; not far below 1). chi2 = chi2_min + 1 at 2.7250078 K and 2.7250229 K, quoted as 2.725008 K
and 2.725023 K: sigma_T = 7.6 uK, quoted as 8 uK. That is the scatter of the points only; the calibration of FIRAS
adds about 1 mK to every point at once (fixsen1996). The book's 2.72548 K (fixsen2009) lies 465 uK, or 61 sigma_T, to
the right, where chi2 = 3800, far off the plot; the data were published as a curve at 2.725 K plus a residual.

Numbers checked below: the values above; the curve drawn is the computed chi2, and it differs from the parabola
chi2_min + ((T - T_best) / sigma_T)^2 by less than 0.05 over the plot; chi2(2.725 K) = 49.2.
"""

import numpy as np
from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

import _a1_12 as s

T_BEST, SIG_T, CHI2_MIN = s.firas_fit()
assert round(T_BEST, 6) == 2.725015 and 7.5e-6 < SIG_T < 7.7e-6 and round(CHI2_MIN, 1) == 45.1, (T_BEST, SIG_T)
T_LO, T_HI = T_BEST - SIG_T, T_BEST + SIG_T
assert round(T_LO, 6) == 2.725008 and round(T_HI, 6) == 2.725023 and abs(T_HI - T_LO - 15.2e-6) < 0.1e-6, (T_LO, T_HI)
assert abs(s.firas_chi2(T_LO) - CHI2_MIN - 1) < 0.01 and abs(s.firas_chi2(T_HI) - CHI2_MIN - 1) < 0.01
assert round(s.firas_chi2(2.725), 1) == 49.2 and s.firas_chi2(2.72548) > 3700
assert abs(CHI2_MIN / 42 - 1.07) < 0.005
T0 = 2.725                                 # the x axis is T - 2.725 K in uK


def u(t):
    """T - 2.725 K in uK."""
    return (t - T0) * 1e6


def chi2(x):
    """chi2 at T = 2.725 K + x uK."""
    return s.firas_chi2(T0 + x * 1e-6)


XR, YR = (-10.0, 40.0), (44.0, 58.0)
assert max(abs(chi2(x) - CHI2_MIN - ((x - u(T_BEST)) / (SIG_T * 1e6)) ** 2) for x in np.linspace(*XR, 51)) < 0.05

ALT = ("A graph of chi squared against the temperature, given as microkelvins above 2.725 K, from minus 10 to 40. "
       "The curve is a parabola with its lowest point, 45.1, at 15 microkelvins, that is 2.725015 K. A level line "
       "1 higher, at 46.1, cuts the parabola at 2.725008 K and 2.725023 K, 8 microkelvins either side, which is "
       "the 1-sigma uncertainty of the temperature. At 2.725 K chi squared is 49.2.")


@figure("a1-12-lab-chi2", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def lab_chi2(c):
    f = ph.Frame(c, XR, YR, box=(0, 0, 7.0, 3.9))
    f.axes(r"T - 2.725\,\mathrm{K}\;(\mu\mathrm{K})", r"\chi^2", "", "", xticks=[-10, 0, 10, 20, 30, 40],
           yticks=[44, 46, 48, 50, 52, 54, 56, 58])
    xb, xl, xh = u(T_BEST), u(T_LO), u(T_HI)
    # the level chi2_min + 1 and the two crossings
    c.path([f(XR[0], CHI2_MIN + 1), f(XR[1], CHI2_MIN + 1)], color="muted", width=style.CONSTR, dash="dashed")
    for x in (xl, xh):
        c.path([f(x, YR[0]), f(x, CHI2_MIN + 1)], color="muted", width=style.CONSTR, dash="dotted")
    c.path([f(xb, YR[0]), f(xb, CHI2_MIN)], color="muted", width=style.CONSTR, dash="dotted")
    f.curve(chi2, XR[0], XR[1], color="accent", n=200)
    f.point(xb, CHI2_MIN, color="ink", r=1.8)
    for x in (xl, xh):
        f.point(x, CHI2_MIN + 1, color="ink", r=1.5)
    c.label(f(xb, 47.3), r"\chi^2_{\min} = 45.1", pos="center", size="footnotesize")
    c.text(f(xh, CHI2_MIN + 1) + (0.1, -0.08), "2.725023 K", pos="below right", size="footnotesize")
    c.text(f(xl, CHI2_MIN + 1) + (-0.1, -0.08), "2.725008 K", pos="below left", size="footnotesize")
    c.label(f(XR[0], CHI2_MIN + 1) + (0.1, 0.05), r"\chi^2_{\min} + 1", pos="above right", size="footnotesize")
    c.text(f(xb, 57.0), "best fit 2.725015 K", pos="center", size="footnotesize")
    c.text(f(xb, 56.0), "42 degrees of freedom", pos="center", size="footnotesize")
