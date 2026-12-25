"""E3, Chapter 8, fig:coh-exr-modes. A model of a laser pointer that runs on several modes at once, not measured data
(exr:coh-lab-modes).

The diode is a cavity of length L = 0.50 mm and index n = 3.5. Its modes are equally spaced in wavenumber by
1 / (2 n L) = 0.2857 per mm, which at lambda0 = 650 nm is a spacing of lambda0^2 / (2 n L) = 0.1207 nm in wavelength
(asserted). The model puts one mode at sigma0 = 1 / lambda0 and the modes k = -8 ... 8 at sigma_k = sigma0 + k / (2nL),
each of zero width (a pure line), with the power w_k of a Gaussian envelope of FWHM 0.35 nm in wavelength, that is
dsigma = 0.35 nm / lambda0^2 = 0.8284 per mm in wavenumber: w_k = exp[-4 ln 2 ((sigma_k - sigma0) / dsigma)^2].
The end lines k = -8 and 8 carry less than 1e-8 of the power (asserted), and the lines further out are left out.

(a) The spectrum: each mode as a vertical line of height w_k at its wavelength offset 1/sigma_k - lambda0 (nm), and
    the envelope exp[-4 ln 2 (dlambda / 0.35 nm)^2] dashed.
(b) The visibility against the path difference x from 0 to 8 mm, the magnitude of the degree of coherence,
    V(x) = |sum_k w_k exp(2 pi i sigma_k x)| / sum_k w_k. It falls as the Gaussian of the envelope, to one half at
    x = 0.53 mm (asserted between 0.50 and 0.57 mm; the continuous Gaussian gives 0.441 / dsigma = 0.532 mm), as the
    laser of tbl:coh-lab-laser does, and comes back to 1 at x = 2 n L = 3.5 mm and 2 x 2 n L = 7.0 mm, where all the
    modes are in step again (asserted above 0.999: with modes of zero width the return is complete). Between the
    returns it stays below 0.01 (asserted at x = 1.75 mm).
"""

import math

import numpy as np

from _e3_07 import W
from phb.figlib import figure, style
from phb.figlib import physics as ph

LAM0 = 650e-6                       # mm
N_IDX, L_CAV = 3.5, 0.50            # index, mm
FWHM_NM = 0.35
TWO_NL = 2 * N_IDX * L_CAV          # mm
SIG0 = 1 / LAM0                     # per mm
DSIG = FWHM_NM * 1e-6 / LAM0 ** 2   # per mm
K = np.arange(-8, 9)
SIG = SIG0 + K / TWO_NL
WK = np.exp(-4 * math.log(2) * ((SIG - SIG0) / DSIG) ** 2)
DLAM = (1 / SIG - LAM0) * 1e6       # nm


def visibility(x):
    x = np.asarray(x, float)
    return np.abs((WK[None, :] * np.exp(2j * math.pi * np.outer(x, SIG))).sum(axis=1)) / WK.sum()


XS = np.linspace(0, 8, 3201)
VS = visibility(XS)
X_HALF = float(XS[np.argmax(VS < 0.5)])

# ---------------------------------------------------------------------------------------------- checks
assert round(LAM0 ** 2 / TWO_NL * 1e6, 4) == 0.1207 and round(1 / TWO_NL, 4) == 0.2857
assert round(DSIG, 4) == 0.8284 and round(0.441 / DSIG, 3) == 0.532
assert WK[0] < 1e-8 and WK[-1] < 1e-8
assert 0.50 < X_HALF < 0.57, X_HALF
assert float(visibility([3.5])[0]) > 0.999 and float(visibility([7.0])[0]) > 0.999
assert float(visibility([1.75])[0]) < 0.01

ALT = ("Two graphs of a model laser pointer. (a) The spectrum against the wavelength offset from minus 0.6 to 0.6 "
       "nanometres: vertical lines 0.12 nanometres apart, the tallest at 0, their heights following a dashed "
       "Gaussian envelope 0.35 nanometres wide at half height; about five lines are strong. (b) The visibility of the "
       "fringes against the path difference x from 0 to 8 millimetres. It starts at 1, falls as a Gaussian to one "
       "half near 0.53 millimetres and to almost zero by 1.2 millimetres, stays near zero, then rises again to a peak "
       "of 1 at x = 2 n L = 3.5 millimetres and once more at 7.0 millimetres. Dotted lines mark 2 n L and 4 n L.")


@figure("e3-08-exr-modes", size=(W(0.75), 2.05), panels=2, share=False, ratios=(1.0, 1.25), alt=ALT)
def exr_modes(a, b):
    # ------------------------------------------------------------------------------------- (a) the spectrum
    f = ph.Frame(a, (-0.6, 0.6), (0, 1.15), box=(0, 0, 1.9, 1.5))
    f.axes(r"\Delta\lambda\;(\mathrm{nm})", "", xticks=[-0.5, 0, 0.5], yticks=[0, 0.5, 1], grid=False, yat=-0.6)
    u = np.linspace(-0.6, 0.6, 241)
    f.curve((u, np.exp(-4 * math.log(2) * (u / FWHM_NM) ** 2)), color="muted", width=style.CTRL, dash="dashed")
    for d, w in zip(DLAM, WK):
        if abs(d) < 0.6 and w > 1e-3:
            a.segment(f(float(d), 0), f(float(d), float(w)), color="accent", width=style.CURVE)
    a.text(f(-0.6, 1.15) + (0, 0.12), "power", pos="above", gap=2)
    a.caption = "the spectrum"
    # ------------------------------------------------------------------------------------- (b) the visibility
    g = ph.Frame(b, (0, 8), (0, 1.15), box=(0, 0, 2.4, 1.5))
    g.axes(r"x\;(\mathrm{mm})", r"\mathcal{V}", xticks=[0, 2, 4, 6, 8], yticks=[0, 0.5, 1], grid=False)
    for x0, name in ((TWO_NL, "2nL"), (2 * TWO_NL, "4nL")):
        b.segment(g(x0, 0), g(x0, 1.15), color="muted", width=style.CONSTR, dash="dotted")
        b.label(g(x0, 1.15), name, pos="above", gap=2)
    g.curve((XS, VS), color="accent", width=style.CURVE)
    b.caption = "the visibility"
