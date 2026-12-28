"""E3, Chapter 12, fig:grt-resolve. The D lines of sodium in the first order, through 500, 987 and 2000 lit lines.

From eq:grt-pattern near one order, each line has the shape sinc^2(pi R (lambda - lambda_0)/lambda_0) with R = N in
the first order (line of _e3_12): D2 at 588.995 nm with the weight 2, D1 at 589.592 nm with the weight 1, and the
sum (sodium of _e3_12). Irradiance in units of the D1 top; lambda from 588.0 to 590.6 nm, ticks at 588, 589, 590.
Each line is drawn thin and dashed in ink, the sum in the accent.
(a) N = 500: one peak (one maximum, near 589.15 nm, asserted).
(b) N = 987, the limit R = lambda/delta lambda = 589.29/0.597 = 987.1, rounded to 987 as in the text (with the
unrounded line data, NA_R of _e3_12 gives 986.4): D1 shows as a shoulder, about 1.00 at 589.59 nm, after a
dip to 0.983, 1.7 percent below it (two maxima, the dip between 1 and 2 percent below the D1 top, asserted).
(c) N = 2000: two separate peaks, the sum below 0.05 between them (asserted).
"""

import numpy as np

from _e3_12 import D1, D2, NA_R, W, W_D1, W_D2, line, maxima, sodium
from phb.figlib import figure, style
from phb.figlib import physics as ph

NS = (500, 987, 2000)
L0, L1 = 588.0, 590.6
LS = np.linspace(L0, L1, 13001)           # for the checks
LP = np.linspace(L0, L1, 2601)            # for the drawing, 0.001 nm apart (a TeX line holds 200000 characters)
BOX = (0.0, 0.0, 1.45, 1.35)
assert round(589.29 / 0.597) == 987 == NS[1] and round(589.29 / 0.597, 1) == 987.1 and round(NA_R, 1) == 986.4


def _check():
    s = sodium(LS, NS[0])
    mx = maxima(s)
    assert len(mx) == 1 and abs(LS[mx[0]] - 589.15) < 0.01
    s = sodium(LS, NS[1])
    mx = [i for i in maxima(s) if s[i] > 0.5]
    assert len(mx) == 2 and abs(LS[mx[1]] - D1) < 0.01 and abs(s[mx[1]] - 1.0) < 0.01
    dip = float(s[mx[0]:mx[1]].min())
    assert 0.98 < dip / s[mx[1]] < 0.99 and abs(dip - 0.984) < 0.002
    s = sodium(LS, NS[2])
    k0, k1 = np.searchsorted(LS, [D2, D1])
    assert float(s[k0:k1].min()) < 0.05


_check()

ALT = ("Three graphs of the irradiance against the wavelength from 588 to 590.6 nanometres, for the two D lines of "
       "sodium in the first order, D2 twice as bright as D1. Each line is drawn dashed and their sum solid. (a) 500 "
       "lit lines: the two broad lines add up to one peak. (b) 987 lit lines: the weaker line D1 shows as a shoulder "
       "beside the main peak, after a dip of 1 to 2 percent. (c) 2000 lit lines: two narrow separate peaks, D2 "
       "twice as high as D1, with the irradiance falling to zero between them.")


@figure("e3-12-resolve", size=(W(1.0), 1.85), panels=3, share=True, alt=ALT)
def resolve(a, b, c):
    for cv, n in zip((a, b, c), NS):
        f = ph.Frame(cv, (L0, L1), (0.0, 2.6), box=BOX)
        f.axes(r"\lambda", "I", "nm", xticks=[588, 589, 590], yticks=[0, 1, 2], grid=False, over=(0.12, 0.1))
        for lam0, w in ((D2, W_D2), (D1, W_D1)):
            f.curve((LP, w * line(LP, lam0, n)), color="ink", width=style.CTRL, dash="dashed")
        f.curve((LP, sodium(LP, n)), color="accent", width=style.CURVE)
        cv.label(f(D2, 2.0), r"\mathrm{D}_2", pos="left" if n > 600 else "above left", gap=3)
        cv.label(f(D1, 1.0), r"\mathrm{D}_1", pos="above right", gap=3)
        cv.caption = rf"$N = {n}$"
