"""E3, Chapter 13, fig:lim-window. Glass between its resonances: N-BK7 from 40 nm to 50 um, on a logarithmic axis.

The three terms of the SCHOTT formula (BK7_B, BK7_C of _e3_13), each turned into a damped Lorentz term: a term
B lambda^2/(lambda^2 - C) is B/(1 - w^2) with w = omega/omega_j = lambda_j/lambda and lambda_j = sqrt(C); the damping
makes it B/(1 - w^2 + i g w). The damping is chosen for the drawing, g = 0.2 for the two ultraviolet terms (77.5 and
141.5 nm) and g = 0.1 for the infrared term (10.18 um). Then n - i kappa = sqrt(1 + sum of the terms) (nk).
Against log10(lambda/nm): n (solid) and kappa (dashed), from 0 to 3. Asserted: from 0.3 to 2.5 um, the range of the
SCHOTT data, this n differs from the SCHOTT formula by less than 0.003; kappa stays below 0.035 there (0.031 at
300 nm, from the damping of the drawing, where the glass has about 1e-6), so on this scale it lies on the axis; at
long wavelengths n tends to sqrt(1 + B1 + B2 + B3) = 1.81 (1.82 at 50 um, still near the infrared resonance).
Marks: a double arrow over 0.3 to 2.5 um with the words "SCHOTT data"; a tinted band for the visible, 0.4 to 0.7 um;
short ticks under the axis at the three resonances. The x ticks are at 0.1, 1 and 10 um.
"""

import math

import numpy as np

from _e3_13 import BK7_B, BK7_C, BK7_RES, W, n_bk7, nk
from phb.figlib import FILL, figure, style
from phb.figlib import physics as ph

GS = (0.2, 0.2, 0.1)


def model(nm):
    nm = np.asarray(nm, float)
    s = 1.0 + 0j
    for b, lj, g in zip(BK7_B, BK7_RES, GS, strict=True):
        w = lj / nm
        s = s + b / (1 - w ** 2 + 1j * g * w)
    return nk(s - 1)


LX = np.linspace(math.log10(40), math.log10(50000), 3001)
NM = 10 ** LX
NS, KS = model(NM)
_in = (NM >= 300) & (NM <= 2500)
assert float(np.abs(NS[_in] - n_bk7(NM[_in])).max()) < 0.003 and float(KS[_in].max()) < 0.035
assert round(math.sqrt(1 + sum(BK7_B)), 2) == 1.81 and round(float(NS[-1]), 2) == 1.82
assert all(abs(c - (r / 1000) ** 2) < 1e-12 for c, r in zip(BK7_C, BK7_RES, strict=True))
Y1 = 3.0
NC = np.minimum(NS, Y1)
KC = np.minimum(KS, Y1)
BOX = (0.0, 0.0, 4.6, 1.9)

ALT = ("A graph of the index of the glass N-BK7, solid, and of its extinction index, dashed, against the wavelength "
       "on a logarithmic axis from 40 nanometres to 50 micrometres. Near the two ultraviolet resonances, at 77 and "
       "141 nanometres, and near the infrared one at 10 micrometres, the index swings up and down and the extinction "
       "index rises in broad humps. Between them lies a wide window where the extinction index is zero and the "
       "index falls slowly, from about 1.55 to 1.49. The visible band is shaded inside this window, and a double "
       "arrow marks the range from 0.3 to 2.5 micrometres where SCHOTT measured.")


@figure("e3-13-window", size=(W(0.9), 2.2), alt=ALT)
def window(c):
    x0, x1 = float(LX[0]), float(LX[-1])
    f = ph.Frame(c, (x0, x1), (0, Y1), box=BOX)
    c.polygon([f(math.log10(400), 0), f(math.log10(700), 0), f(math.log10(700), Y1), f(math.log10(400), Y1)],
              color=None, fill="accent!20", layer=FILL)
    f.axes(r"\lambda\;(\mu\mathrm{m})", "", xticks=[2, 3, 4], xticklabels=["0.1", "1", "10"], yticks=[0, 1, 2, 3],
           grid=False, over=(0.15, 0.1))
    c.segment(f(x0, 1), f(x1, 1), color="muted", width=style.CONSTR)
    f.curve((LX, KC), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((LX, NC), color="accent", width=style.CURVE)
    for r in BK7_RES:
        c.tick(f(math.log10(r), 0), (0, 1), length=5.0)
    ya = 2.45
    c.arrow(f(math.log10(300), ya), f(math.log10(2500), ya), color="ink", width=style.CTRL, both=True)
    c.text(f(math.log10(866), ya), "SCHOTT data", pos="above", gap=2)
    c.label(f(math.log10(1200), 1.51), "n", pos="above", gap=2)
    c.label(f(math.log10(1200), 0.0), r"\kappa", pos="above", gap=2)
