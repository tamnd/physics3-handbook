"""A1, Chapter 5, fig:spc-balmer-inverse. The lines of the Balmer series of hydrogen from the NIST ASD
(data/Q1/nist-h-lines), wavelengths in air, n = 3 to 20: 1/lambda against 1/n^2 is a straight line, as Balmer's
formula (eq:spc-balmer) says, 1/lambda = (4/B)(1/4 - 1/n^2). The line is a least-squares fit; it meets the axis
1/n^2 = 0 at 1/B, the limit of the series.

The program checks the fit: the slope is -4 times the intercept to 1 part in 10^4, B = 364.60 nm from the intercept,
and no point lies more than 10^-4 per micrometre from the line. The uncertainties of NIST, at most 0.005 nm, are
smaller than the dots by a factor of more than 100.
"""

import numpy as np

from _a1_05 import h_lines

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

PTS = [(int(r["n_upper"]), r["obs_wl_nm"], r["unc_nm"]) for r in h_lines("Balmer") if 3 <= r["n_upper"] <= 20]
XS = np.array([1 / n ** 2 for n, _, _ in PTS])
YS = np.array([1e3 / w for _, w, _ in PTS])               # per micrometre
ERR = np.array([1e3 * u / w ** 2 for _, w, u in PTS])
SLOPE, ICEPT = np.polyfit(XS, YS, 1)
assert len(PTS) == 18 and abs(SLOPE / ICEPT + 4) < 1e-4
assert f"{1e3 / ICEPT:.2f}" == "364.60" and np.abs(YS - (SLOPE * XS + ICEPT)).max() < 1e-4
assert ERR.max() < 3e-5

ALT = ("A plot of the inverse wavelength, in inverse micrometres, against 1 over n squared, for the Balmer lines of "
       "hydrogen with n from 3 to 20. The dots lie on a straight line that falls from 2.74 at 1 over n squared "
       "equal to 0 to 1.52 at n equal to 3, where 1 over n squared is 0.111. The dots for n equal to 3, 4, 5 and 6 "
       "are labelled; the others crowd near the left end. The line meets the vertical axis at 1 over B, the limit "
       "of the series.")


@figure("a1-05-balmer-inverse", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def balmer_inverse(c):
    g = ph.Frame(c, (0, 0.12), (1.4, 2.9), box=(0, 0, 6.0, 3.4))
    g.axes(r"1/n^2", r"1/\lambda\;(\mu\mathrm{m^{-1}})", "", "", xticks=[0, 0.02, 0.04, 0.06, 0.08, 0.10, 0.12],
           yticks=[1.4, 1.8, 2.2, 2.6], over=(0.3, 0.25))
    c.segment(g(0, ICEPT), g(0.12, SLOPE * 0.12 + ICEPT), color="accent", width=style.CURVE)
    g.errorbars(XS, YS, yerr=ERR, color="ink", r=2.0)
    for n, x, y in zip((3, 4, 5, 6), XS[:4], YS[:4], strict=True):
        c.label(g(x, y), rf"n = {n}", pos="above right", size="footnotesize")
    c.point(g(0, ICEPT), r=2.2, color="accent")
    c.label(g(0, ICEPT), r"1/B", pos="above right", color="accent", gap=7)
