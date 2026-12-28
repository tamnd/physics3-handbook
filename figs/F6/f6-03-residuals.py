"""F6, Chapter 3, fig:nlf-residuals. The residuals of two fits.

(a) The simulated resonance: the scaled residuals (y - f)/u of the fit of fig:nlf-lorentz scatter about zero, most
within -1 to 1, with no pattern; chi-square/nu = 39.26/38. (b) Eckerle4: the residuals y - f at the certified values,
in units of 0.001, with the band of one residual standard deviation, s = 0.0068. The first 14, from 400 to 444 nm, are
all positive, and 28 of the 35 are; the wings of the data lie above the Gaussian line and the middle swings about it.
The scatter that s measures is mostly the misfit of the model, not noise.
"""
import numpy as np

from _f6_03 import CERT, ECK_RES, EX, F, LOR_Y, PL, U, lorentz

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

PULL = (LOR_Y - lorentz(F, PL)) / U
assert int((ECK_RES > 0).sum()) == 28 and all(ECK_RES[:13] > 0) and ECK_RES[13] > 0 and ECK_RES[14] < 0
assert EX[13] == 444.0 and round(CERT["s"], 4) == 0.0068 and abs(PULL).max() < 3

ALT = ("Two graphs of residuals. (a) Against frequency from 860 to 900 Hz, 41 dots scatter on both sides of zero, "
       "mostly between -1 and 1, without any pattern. (b) Against wavelength from 400 to 500 nm, 35 dots in "
       "thousandths, with a light band from -6.8 to 6.8: the dots on the left rise from zero to 10 and stay "
       "above zero up to 444 nm, then swing between -15 and 18 near the peak, then come back to small positive "
       "values on the right.")


@figure("f6-03-residuals", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def residuals(a, b):
    f = ph.Frame(a, (860, 900), (-3, 3), box=(0, 0, 2.3, 1.7))
    f.axes("f", "r", "Hz", "", xticks=[860, 880, 900], yticks=[-3, -2, -1, 0, 1, 2, 3], grid=False, over=0.1)
    a.segment(f(860, 0), f(900, 0), color="light", width=style.VECTOR)
    for x, r in zip(F, PULL):
        f.point(x, r, r=1.4, color="ink")
    a.caption = "the resonance"
    g = ph.Frame(b, (400, 500), (-20, 20), box=(0, 0, 2.3, 1.7))
    g.axes("", "y - f", "", "10^{-3}", xticks=[400, 450, 500], yticks=[-20, -10, 0, 10, 20],
           grid=False, over=0.1)
    s = 1000 * CERT["s"]
    b.region([g(400, -s), g(500, -s), g(500, s), g(400, s)], color="light", k=0.5)
    b.segment(g(400, 0), g(500, 0), color="light", width=style.VECTOR)
    for x, r in zip(EX, 1000 * ECK_RES):
        g.point(x, r, r=1.4, color="ink")
    b.label(g(450, -20), "\\text{wavelength (nm)}", pos="below", gap=13)
    b.caption = "Eckerle4"
