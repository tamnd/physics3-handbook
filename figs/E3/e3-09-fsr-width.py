"""E3, Chapter 9, fig:fpi-fsr-width. The transmission of the etalon of ex:fpi-finesse-95 along the normal: air,
d = 5.00 mm, lossless mirrors of R = 0.95, against the frequency nu - nu_m measured from one peak. With delta =
2 pi (nu - nu_m) / FSR, I_t / I_0 = 1 / (1 + F sin^2(delta/2)) (airy of _e3_09).

The numbers (asserted): FSR = c / (2 d) = 2.998e8 / 0.0100 = 29.98 GHz, 30.0 GHz; F = 4 R / (1 - R)^2 = 1520;
the finesse pi sqrt(R) / (1 - R) = 61.2; the width of a peak FSR / finesse = 0.49 GHz, and the exact full width at
half height of the curve, (2 FSR / pi) asin(1 / sqrt(F)) = 0.4896 GHz, agrees (and the width measured on the drawn
curve of (b) by fwhm, to 1e-3).

(a) Three peaks, at -30.0, 0 and 30.0 GHz, from -45 to 45 GHz; the free spectral range is marked between two.
(b) The peak at 0, drawn ten times wider: from -4.5 to 4.5 GHz on a box of the same width; its full width at half
    height is marked.
"""

import math

import numpy as np

from _e3_07 import W
from _e3_09 import airy, coef_F, finesse, fwhm
from phb.figlib import figure, style
from phb.figlib import physics as ph

C = 2.998e8
D = 5.00e-3
R = 0.95
FSR = C / (2 * D) / 1e9                 # GHz
FIN = finesse(R)
WIDTH = FSR / FIN
assert round(FSR, 1) == 30.0 and round(coef_F(R)) == 1520 and round(FIN, 1) == 61.2 and round(WIDTH, 2) == 0.49
_exact = 2 * FSR / math.pi * math.asin(1 / math.sqrt(coef_F(R)))
assert round(_exact, 4) == 0.4896 and abs(_exact - WIDTH) < 1e-3


def trans(nu):
    return airy(2 * math.pi * np.asarray(nu, float) / FSR, R)


XA = np.concatenate([np.linspace(-45, 45, 901)] + [np.linspace(-1.5, 1.5, 301) + m * FSR for m in (-1, 0, 1)])
XA = np.unique(np.round(XA, 6))
XB = np.linspace(-4.5, 4.5, 901)
assert abs(fwhm(XB, trans(XB)) - _exact) < 1e-3
BOX = (0.0, 0.0, 5.6, 1.15)

ALT = ("Two graphs of the transmission of an etalon 5 millimetres thick with mirrors of 95 percent, from 0 to 1, "
       "against the frequency measured from one peak, in gigahertz. (a) From minus 45 to 45 gigahertz: three "
       "narrow peaks reaching 1, at minus 30, 0 and 30, with the curve near 0 between them; the distance between "
       "two peaks is marked, 30.0 gigahertz, the free spectral range. (b) The middle peak drawn ten times wider, "
       "from minus 4.5 to 4.5 gigahertz: a smooth peak whose full width at half height is marked, 0.49 gigahertz.")


@figure("e3-09-fsr-width", size=(W(1.0), 3.1), panels=2, cols=1, share=False, alt=ALT)
def fsr_width(a, b):
    # ------------------------------------------------------------------------------------- (a) three peaks
    f = ph.Frame(a, (-45, 45), (0, 1), box=BOX)
    f.axes(r"\nu - \nu_m", r"I_\mathrm{t}/I_0", "GHz", xticks=[-40, -30, -20, -10, 0, 10, 20, 30, 40],
           yticks=[0, 0.5, 1], grid=False, yat=-45)
    f.curve((XA, trans(XA)), color="accent", width=style.VECTOR)
    a.path([f(0, 0.6), f(FSR, 0.6)], color="ink", width=style.CTRL, arrow="<->")
    a.label(f(FSR / 2, 0.6), r"30.0\ \mathrm{GHz}", pos="above", gap=2)
    a.caption = "three peaks"
    # ------------------------------------------------------------------------------------- (b) one peak
    g = ph.Frame(b, (-4.5, 4.5), (0, 1), box=BOX)
    g.axes(r"\nu - \nu_m", r"I_\mathrm{t}/I_0", "GHz", xticks=[-4, -3, -2, -1, 0, 1, 2, 3, 4],
           yticks=[0, 0.5, 1], grid=False, yat=-4.5)
    g.curve((XB, trans(XB)), color="accent", width=style.CURVE)
    b.segment(g(-4.5, 0.5), g(4.5, 0.5), color="muted", width=style.CONSTR, dash="dashed")
    b.path([g(-_exact / 2, 0.5), g(_exact / 2, 0.5)], color="ink", width=style.CTRL, arrow="<->")
    b.label(g(_exact / 2, 0.5) + (0.08, 0.0), r"0.49\ \mathrm{GHz}", pos="above right", gap=2)
    b.caption = "one peak, ten times wider"
