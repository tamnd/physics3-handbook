"""F2, Chapter 9, fig:lsq-pendulum-fit. The weighted fit of the six simulated pendulum points (sec:lsq-weighted).

(a) PE_T2 against PE_L with bars of PE_UT2 (smaller than the dots) and the line of P = _f2_09.PE_FIT, the fit with
the weights 1/u^2(T^2), from L = 0 to 1.6 m; a cross marks the weighted centroid (P.xm, P.at(P.xm)). (b) The residuals
P_NRES in units of u(T^2), each with a bar of length 1, and a dashed zero line. The asserts check the printed numbers
of the caption: the line, the centroid, the range of the residuals and their four changes of sign.
"""

from _f2_09 import P, P_NRES, PE_L, PE_T2, PE_UT2

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (f"{P.A:.5f}", f"{P.B:.5f}", f"{P.xm:.3f}") == ("0.32679", "4.02241", "0.737")
assert (f"{min(P_NRES):.1f}", f"{max(P_NRES):.1f}") == ("-0.7", "1.0")
assert sum(1 for a, b in zip(P_NRES, P_NRES[1:]) if a * b < 0) == 4
assert max(PE_UT2) < 0.011 and P.n == 6
XC, YC = P.xm, P.at(P.xm)
assert abs(YC - P.ym) < 1e-12

ALT = ("Two panels. (a) A plot of T^2 in s^2, from 0 to 7, against L in m, from 0 to 1.6. Six dots at L = 0.30, 0.54, "
       "0.78, 1.02, 1.26 and 1.50 m rise from 1.53 to 6.36 s^2, and a straight line runs through them from 0.33 at "
       "L = 0 to 6.76 at L = 1.6, labelled T^2 = 0.32679 + 4.02241 L. A small cross on the line at the weighted "
       "centroid is labelled x_w = 0.737 m. (b) A plot of the residuals d/u, from -2 to 2, against L, with a dashed "
       "line at 0. Six dots with bars of length 1 above and below lie at -0.65, +1.01, +0.26, -0.18, +0.17 and "
       "-0.38, so the sign changes four times.")


def fit(c):
    f = ph.Frame(c, (0, 1.6), (0, 7), box=(0, 0, 2.2, 1.9))
    f.axes("L", "T^2", "m", "s^2", xticks=(0, 0.4, 0.8, 1.2, 1.6), yticks=(0, 2, 4, 6), grid=False, over=0.12)
    f.curve(P.at, 0, 1.6, color="accent")
    f.errorbars(PE_L, PE_T2, yerr=PE_UT2, color="ink", r=1.8, cap=3.0)
    p = f(XC, YC)
    for d in ((1, 1), (1, -1)):
        c.segment(p - (0.07 * d[0], 0.07 * d[1]), p + (0.07 * d[0], 0.07 * d[1]), color="ink", width=style.VECTOR)
    c.label(p, rf"\bar{{x}}_\mathrm{{w}} = {XC:.3f}\ \mathrm{{m}}", pos="below right", gap=6)
    c.label(f(0.02, 6.3), rf"T^2 = {P.A:.5f} + {P.B:.5f}\,L", pos="right", gap=0, color="accent")


def residuals(c):
    f = ph.Frame(c, (0, 1.6), (-2, 2), box=(0, 0, 2.2, 1.9))
    f.axes("L", "d/u", "m", "", xticks=(0, 0.4, 0.8, 1.2, 1.6), yticks=(-2, -1, 0, 1, 2), grid=False, over=0.12,
           xat=-2)
    c.segment(f(0, 0), f(1.6, 0), color="muted", width=style.CTRL, dash="dashed")
    f.errorbars(PE_L, P_NRES, yerr=1.0, color="accent", r=1.8, cap=3.0)


@figure("f2-09-pendulum-fit", size=(5.2, 2.3), panels=2, share=False, ratios=(1, 1), alt=ALT)
def pendulum_fit(a, b):
    fit(a)
    residuals(b)
