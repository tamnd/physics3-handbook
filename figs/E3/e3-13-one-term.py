"""E3, Chapter 13, fig:lim-one-term. One resonance against the glass N-BK7 (ex:lim-bk7-resonance).

(a) y = 1/(n^2 - 1) against x = 1/lambda^2 (um^-2), from the SCHOTT formula (n_bk7 of _e3_13) for lambda from 0.3 to
2.5 um (x from 0.16 to 11.1), the solid curve, with the F and C lines (486.13 and 656.27 nm) as dots. The dashed
straight line of eq:lim-straight through them, y = 1/B - (lambda_0^2/B) x with 1/B = 0.790761 and the slope
-0.0075219 um^2 of the example (asserted from the rounded numbers printed there; unrounded -0.0075220).
At small x, in the infrared,
the measured curve leaves the line upwards: y = 0.828 at 2.5 um against 0.790 on the line (asserted, above).
(b) The index of the one-resonance model (n_one: B = 1.26460, lambda_0^2 = 0.0095122 um^2) minus the SCHOTT index,
against lambda from 0.3 to 2.5 um. A tinted band marks 0.4 to 0.7 um, where the difference stays within +-4e-4
(asserted); a dot marks 1550 nm, where it is 0.0059 (1.50653 - 1.50065, asserted), labelled 0.006.
"""

import numpy as np

from _e3_13 import ONE_B, W, n_bk7, n_one
from phb.figlib import FILL, figure, style
from phb.figlib import physics as ph

LF, LC = 0.48613, 0.65627
YF = 1 / (1.52238 ** 2 - 1)
YC = 1 / (1.51432 ** 2 - 1)
SLOPE = (YF - YC) / (1 / LF ** 2 - 1 / LC ** 2)
ICPT = YC - SLOPE / LC ** 2
assert round(YF, 6) == 0.758932 and round(YC, 6) == 0.773296
SL_P = (0.758932 - 0.773296) / (4.23146 - 2.32184)
assert round(SL_P, 7) == -0.0075219 and abs(SLOPE - SL_P) < 1e-7
assert round(ICPT, 6) == 0.790761 and round(1 / ICPT, 4) == round(ONE_B, 4)
LS = np.linspace(0.3, 2.5, 2201)
XS = 1 / LS ** 2
YS = 1 / (n_bk7(1000 * LS) ** 2 - 1)
assert round(float(YS[-1]), 3) == 0.828 and round(ICPT + SLOPE / 2.5 ** 2, 3) == 0.790
DIFF = n_one(1000 * LS) - n_bk7(1000 * LS)
_vis = (LS >= 0.4) & (LS <= 0.7)
assert float(np.abs(DIFF[_vis]).max()) < 4e-4
D1550 = float(n_one(1550.0) - n_bk7(1550.0))
assert round(D1550, 4) == 0.0059 and round(D1550, 3) == 0.006
BOX = (0.0, 0.0, 2.2, 1.6)

ALT = ("Two graphs about the glass N-BK7. (a) One over n squared minus 1 against one over the wavelength squared. "
       "The measured curve runs nearly straight from the ultraviolet at the right to the visible, and a dashed "
       "straight line through the F and C lines, marked by dots, follows it there. At the left, in the infrared, the "
       "measured curve rises above the line. (b) The index of the one-resonance model minus the measured index, "
       "against the wavelength from 0.3 to 2.5 micrometres. It is close to zero in the visible band, which is "
       "shaded, and grows in the infrared: 0.006 at 1550 nanometres, marked by a dot, and nearly 0.02 at 2.5 "
       "micrometres.")


@figure("e3-13-one-term", size=(W(1.0), 2.0), panels=2, share=False, alt=ALT)
def one_term(a, b):
    f = ph.Frame(a, (0, 12), (0.70, 0.83), box=BOX)
    f.axes(r"1/\lambda^2\;(\mu\mathrm{m}^{-2})", r"1/(n^2 - 1)", xticks=[0, 4, 8, 12],
           yticks=[0.70, 0.75, 0.80], yticklabels=["0.70", "0.75", "0.80"], grid=False, over=(0.15, 0.1))
    f.curve(([0, 12], [ICPT, ICPT + 12 * SLOPE]), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((XS, YS), color="accent", width=style.CURVE)
    for lam, y, name, pos in ((LF, YF, "F", "above right"), (LC, YC, "C", "below left")):
        f.point(1 / lam ** 2, y, r=2.0)
        a.label(f(1 / lam ** 2, y), name, pos=pos, gap=3)
    g = ph.Frame(b, (0.3, 2.5), (-0.002, 0.02), box=BOX)
    b.polygon([g(0.4, -0.002), g(0.7, -0.002), g(0.7, 0.02), g(0.4, 0.02)], color=None, fill="accent!20",
              layer=FILL)
    g.axes(r"\lambda\;(\mu\mathrm{m})", r"n_\mathrm{one} - n", xticks=[0.5, 1.0, 1.5, 2.0, 2.5],
           yticks=[0, 0.01, 0.02], grid=False, over=(0.15, 0.1))
    b.segment(g(0.3, 0), g(2.5, 0), color="muted", width=style.CTRL, dash="dashed")
    g.curve((LS, DIFF), color="accent", width=style.CURVE)
    g.point(1.55, D1550, r=2.0)
    b.label(g(1.55, D1550), "0.006", pos="above left", gap=3)
