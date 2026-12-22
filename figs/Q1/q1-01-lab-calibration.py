"""Q1, Chapter 1, fig:cri-lab-calibration. The calibration of the phone spectrometer of lab:cri-phone-spectrometer
from the SIMULATED sample record (HG_READ of _q1_01), not a measurement: the quadratic fit of the five mercury lines
against the pixel, with the curve of the grating equation for the camera of the model, and the residuals.

The program checks the numbers of the text: the coefficients, s = 0.61 nm, the residuals, the agreement of the fit
and the model to 0.6 nm between the lines, and the 18 nm of the extrapolation at 2846 px. The moving figure
spectrometer-calibrate lets the reader click the lines and redo the fit.
"""

from _q1_01 import HG_LAB, HG_READ, lab_cal, lab_fit, lab_lambda

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

B, COV, RES, S = lab_fit()
assert f"{B[0]:.2f} {B[1]:.5f} {B[2] * 1e5:.3f} {S:.2f}" == "496.48 0.18308 -1.865 0.61"
assert [f"{r:+.2f}" for r in RES] == ["+0.35", "-0.54", "+0.48", "-0.29", "-0.01"]
X1, X5, X_RED = HG_READ[0], HG_READ[-1], 2846
assert max(abs(lab_cal(B, x) - lab_lambda(x)) for x in range(X1, X5 + 1)) < 0.6
GAP = lab_cal(B, X_RED) - lab_lambda(X_RED)
assert round(GAP) == 18 and round(lab_cal(B, X_RED), 1) == 695.7

ALT = ("Two panels. Panel a: the wavelength from 380 to 720 nm against the pixel position from 1000 to 3000 px. "
       "Five points of the mercury lines lie on a gently bending fitted curve between 1120 and 2074 px. Beyond the "
       "last point the fitted curve, drawn dashed, rises above a second, thin curve of the grating equation, and "
       "at 2846 px the two differ by about 18 nm. Panel b: the residuals of the five points, between minus 0.6 and "
       "plus 0.5 nm, around a zero line, inside a shaded band of plus and minus 0.61 nm.")


@figure("q1-01-lab-calibration", size=(FULL, 2.5), panels=2, ratios=(1.35, 1), share=False, alt=ALT)
def calibration(a, b):
    g = ph.Frame(a, (1000, 3000), (380, 720), box=(0, 0, 5.0, 3.0))
    g.axes("X", r"\lambda", "px", "nm", xticks=[1000, 2000, 3000], yticks=[400, 500, 600, 700])
    g.curve(lab_lambda, 1000, 3000, color="muted", width=style.CTRL)
    g.curve(lambda x: lab_cal(B, x), X1, X5, color="accent")
    g.curve(lambda x: lab_cal(B, x), X5, 3000, color="accent", dash="dashed")
    g.curve(lambda x: lab_cal(B, x), 1000, X1, color="accent", dash="dashed")
    for x, lam in zip(HG_READ, HG_LAB):
        g.point(x, lam, color="ink")
    a.segment(g(X_RED, lab_lambda(X_RED)), g(X_RED, lab_cal(B, X_RED)), color="ink", width=style.CTRL)
    a.label(g(X_RED, lab_cal(B, X_RED)), r"18\ \mathrm{nm}", pos="above left", size="footnotesize")
    a.text(g(1700, 480), "fit", pos="below right", color="accent")
    a.text(g(2450, 620), "grating", pos="below right", color="muted")
    a.caption = "calibration"
    h = ph.Frame(b, (1000, 2200), (-1.0, 1.0), box=(0, 0, 3.4, 3.0))
    h.axes("X", r"\lambda - \lambda_\mathrm{fit}", "px", "nm", xticks=[1000, 1600, 2200], yticks=[-1, 0, 1],
           xat=-1.0)
    b.region([h(1000, -S), h(2200, -S), h(2200, S), h(1000, S)], color="accent")
    b.segment(h(1000, 0), h(2200, 0), color="muted", width=style.CTRL, dash="dashed")
    for x, r in zip(HG_READ, RES):
        h.point(x, r, color="ink")
    b.label(h(2200, S), r"+s", pos="right", size="footnotesize")
    b.label(h(2200, -S), r"-s", pos="right", size="footnotesize")
    b.caption = "residuals"
