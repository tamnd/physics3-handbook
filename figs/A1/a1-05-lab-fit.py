"""A1, Chapter 5, fig:spc-lab-fit. The calibration of the sample record of lab:spc-dvd-spectroscope, from SIMULATED
readings, not a measurement: (a) the wavelengths of the five mercury lines (NIST ASD, in air, data/Q1/nist-hg-lines)
against their pixels HG_READ, with the straight line of the least-squares fit written about the mean pixel,
lambda = lbar + k (x - xbar), and the mean point (xbar, lbar) as an open circle; (b) the residuals, lambda minus
the line, with a bar of k times the reading error of 1 px on each, and dashed lines at plus and minus s.

The program checks the numbers that the text, the caption and the alt text give.
"""

import _a1_05 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

FIT = k.lab_fit_centred()
XB, LB, B, S = FIT["xbar"], FIT["lbar"], FIT["k"], FIT["s"]
RES = list(FIT["res"])
assert round(XB, 1) == 1938.8 and round(LB, 2) == 508.52 and round(B, 6) == 0.244096 and round(S, 2) == 0.42
assert [round(r, 2) for r in RES] == [0.32, -0.48, 0.4, -0.2, -0.04]
assert round(B * k.LAB_SIG, 2) == 0.24

ALT = ("Two graphs of a simulated calibration, not a measurement. Left: the wavelength from 400 to 600 nm against "
       "the pixel x from 1450 to 2300, with five dots for the mercury lines at 1512, 1643, 2091, 2220 and 2228 "
       "pixels and a straight line through them, which passes through an open circle at the mean point. Right: the residuals of the five dots from the line, between "
       "minus 0.5 and plus 0.5 nm, each with an error bar of 0.24 nm, and two dashed lines at plus and minus "
       "0.42 nm.")


@figure("a1-05-lab-fit", size=(FULL, 2.4), aspect="auto", alt=ALT)
def fit(c):
    g = ph.Frame(c, (1450, 2300), (400, 600), box=(0, 0, 3.9, 3.0))
    g.axes("x", r"\lambda", "px", "nm", xticks=[1500, 1700, 1900, 2100, 2300],
           xticklabels=["1500", "", "1900", "", "2300"], yticks=[400, 450, 500, 550, 600])
    g.curve(lambda x: LB + B * (x - XB), 1450, 2300, color="accent", width=style.CURVE)
    for x, w in zip(k.HG_READ, k.LAB_HG):
        g.point(x, w, r=1.9)
    g.point(XB, LB, r=2.6, hollow=True, color="accent")
    c.text(g(1450, 600) + (0, 0.55), "(a)", pos="left", gap=14)

    h = ph.Frame(c, (1450, 2300), (-1.0, 1.0), box=(6.3, 0, 10.2, 3.0))
    h.axes("x", r"\lambda - \bar{\lambda} - k(x - \bar{x})", "px", "nm", xticks=[1500, 1700, 1900, 2100, 2300],
           xticklabels=["1500", "", "1900", "", "2300"], yticks=[-1.0, -0.5, 0, 0.5, 1.0],
           yticklabels=["-1.0", "-0.5", "0", "0.5", "1.0"], xat=-1.0)
    c.path([h(1450, 0), h(2300, 0)], color="ink", width=style.AXIS)
    for y in (S, -S):
        c.path([h(1450, y), h(2300, y)], color="muted", width=0.6, dash="dashed")
    h.errorbars(k.HG_READ, RES, yerr=B * k.LAB_SIG, r=1.9)
    c.label(h(2300, S), "s", pos="right", color="muted")
    c.label(h(2300, -S), "-s", pos="right", color="muted")
    c.text(h(1450, 1.0) + (0, 0.55), "(b)", pos="left", gap=14)
