"""E3, Chapter 12, fig:grt-calibration. The calibration of a phone spectrometer, computed in a model of the lab.

The model: light falls square on a DVD, d = 740 nm, and a phone camera looks at the first order with its axis at
theta_c = 50 degrees from the normal of the DVD. The lens has f = 3014 pixels (4.25 mm over 1.41 um, as in
ex:grt-phone-dispersion), and the axis meets the row of pixels at x0 = 2016, the middle of a row of 4032. A pixel x
sees the direction theta = theta_c + psi with tan(psi) = (x - x0)/f, so the true link is
lambda = d sin(theta_c + atan((x - x0)/f)). The five lines of mercury of a fluorescent lamp, 404.6565, 435.8335,
546.0750, 576.9610 and 579.0670 nm in air (NIST [kramida2026], read by lamp("Hg") of _e3_12 from
data/Q1/nist-hg-lines), then fall at the pixels 1103.2, 1269.2, 1887.4, 2080.8 and 2094.5.
Two fits to these five points:
  the straight line lambda = a + k x, by least squares; its residuals are -1.15, 0.82, 2.31, -0.83, -1.14 nm, so it
  misses by up to 2.3 nm (asserted);
  eq:grt-calibration, lambda = A cos(psi) + B sin(psi), by least squares in A = d sin(theta_c) and B = d cos(theta_c),
  with psi worked out from a guess of f that is 3 percent short (0.97 f, the worse of 0.97 f and 1.03 f: 0.142
  against 0.130 nm); its residuals stay within 0.14 nm (asserted), and it gives d = 728.9 nm and theta_c = 51.06
  degrees.
(a) The wavelength against the pixel from x = 800 to 3300: the five lines (dots), the fitted curve of
eq:grt-calibration (solid, labelled with its unexpanded form d sin(theta_c + psi)) and the straight line (dashed),
both drawn across the whole range. Beyond the lines the straight line leaves the curve. (b) The residuals, true
wavelength minus the fit, at the five lines: the straight line (hollow dots) and eq:grt-calibration with 0.97 f
(filled dots), on a scale from -2.5 to 2.5 nm.
"""

import math

import numpy as np

from _e3_12 import W, lamp
from phb.figlib import figure, style
from phb.figlib import physics as ph

D_NM, TC, F, X0 = 740.0, 50.0, 3014.0, 2016.0
# the five lines of a fluorescent lamp, from the NIST table of mercury
HG = np.array([wl for wl, _ in lamp("Hg") if min(abs(wl - t) for t in (404.66, 435.83, 546.07, 576.96, 579.07)) < 0.01])
assert np.allclose(HG, [404.6565, 435.8335, 546.0750, 576.9610, 579.0670])
PX = X0 + F * np.tan(np.arcsin(HG / D_NM) - math.radians(TC))
FAC = 0.97

# the straight line
LIN = np.linalg.lstsq(np.vstack([np.ones(5), PX]).T, HG, rcond=None)[0]
R_LIN = HG - (LIN[0] + LIN[1] * PX)


def psi(x):
    return np.arctan((np.asarray(x, float) - X0) / (FAC * F))


# eq:grt-calibration with the guess 0.97 f
AB = np.linalg.lstsq(np.vstack([np.cos(psi(PX)), np.sin(psi(PX))]).T, HG, rcond=None)[0]


def eq_fit(x):
    return AB[0] * np.cos(psi(x)) + AB[1] * np.sin(psi(x))


R_EQ = HG - eq_fit(PX)

assert np.allclose(np.round(PX, 1), [1103.2, 1269.2, 1887.4, 2080.8, 2094.5])
assert round(float(np.abs(R_LIN).max()), 1) == 2.3
assert round(float(np.abs(R_EQ).max()), 2) == 0.14
assert round(math.hypot(*AB), 1) == 728.9 and round(math.degrees(math.atan2(*AB)), 2) == 51.06

XR, YR = (800.0, 3300.0), (300.0, 850.0)
BOX = (0.0, 0.0, 3.0, 2.2)

ALT = ("Two graphs for a phone camera turned by 50 degrees to the first order of a DVD. (a) The wavelength, from"
       " 300 to 850 nanometres, against the pixel, from 800 to 3300. Five dots for the lines of mercury lie "
       "between the pixels 1100 and 2100 and between 405 and 579 nanometres. A solid curve, the fit of d sine of"
       " theta c plus psi, rises through them and flattens as it rises. A dashed straight line, the best line "
       "through the five dots, follows the curve among them and runs above it beyond them. (b) The residuals at "
       "the five lines, from minus 2.5 to 2.5 nanometres. The residuals of the straight line reach 2.3 "
       "nanometres: positive at the middle line, negative at both ends. The fit of d sine of theta c plus psi, "
       "with a focal length 3 percent short, stays within 0.14 nanometres of zero.")


@figure("e3-12-calibration", size=(W(0.96), 2.3), panels=2, share=False, alt=ALT)
def calibration(a, b):
    # (a) the link from pixel to wavelength
    f = ph.Frame(a, XR, YR, box=BOX)
    f.axes(r"\text{pixel}\ x", r"\lambda", "", "nm", xticks=[1000, 2000, 3000], yticks=range(300, 801, 100),
           over=(0.2, 0.2))
    xs = np.linspace(*XR, 401)
    f.curve((xs, eq_fit(xs)), color="accent", width=style.CURVE)
    f.curve((xs, LIN[0] + LIN[1] * xs), color="ink", width=style.VECTOR, dash="dashed")
    for x, lam in zip(PX, HG, strict=True):
        f.point(x, lam, r=1.8)
    a.text(f(3000, LIN[0] + LIN[1] * 3000), "straight line", pos="above left", gap=3)
    a.label(f(2300, float(eq_fit(2300))), r"\lambda = d\sin(\theta_\mathrm{c} + \psi)", pos="below right", gap=3,
            color="accent")

    # (b) the residuals at the five lines
    g = ph.Frame(b, (1000.0, 2200.0), (-2.5, 2.5), box=BOX)
    g.axes(r"\text{pixel}\ x", r"\text{residual}", "", "nm", xticks=[1000, 1400, 1800, 2200],
           yticks=[-2, -1, 0, 1, 2], over=(0.2, 0.2))
    b.path([g(1000, 0), g(2200, 0)], color="ink", width=style.CTRL)
    for x, r1, r2 in zip(PX, R_LIN, R_EQ, strict=True):
        g.point(x, r1, hollow=True, r=2.0)
        g.point(x, r2, r=1.8, color="accent")
    k = int(np.argmax(R_LIN))
    b.text(g(PX[k], R_LIN[k]), "straight line", pos="right", gap=4)
    b.label(g(1600, -1.7), r"d\sin(\theta_\mathrm{c} + \psi),\ 0.97f", pos="center", color="accent")
