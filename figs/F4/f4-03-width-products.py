"""F4, Chapter 3, fig:ftr-width-products. Four shapes with the same rms duration and their time-bandwidth products.

Each pulse has the height 1 and Delta t = 1 (eq:ftr-rms-widths): the Gaussian e^(-t^2/2 sigma^2) with sigma = sqrt 2
(ink), the cosine-squared pulse cos^2(pi t/2a) on |t| < a with a = 3.534830 (accent), the triangle 1 - |t|/a on
|t| < a with a = sqrt 10 (dashed) and the two-sided exponential e^(-|t|/tau) with tau = sqrt 2 (dotted). (a) The
pulses against t from -5 to 5. (b) Their energy spectra |f~|^2/|f~(0)|^2 against omega from -3 to 3, computed by
trapezoid sums of the transform. (c) The products Delta t Delta omega from sums of eq:ftr-rms-widths and
eq:ftr-width-from-derivative: 0.500, 0.513, 0.548 and 0.707 (asserted), with the bound 1/2 (dashed).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

AC = 3.534830
SG, AT, TE = math.sqrt(2), math.sqrt(10), math.sqrt(2)
T = np.linspace(-60, 60, 240001)
PULSES = [
    np.exp(-T * T / (2 * SG * SG)),
    np.where(np.abs(T) < AC, np.cos(math.pi * T / (2 * AC)) ** 2, 0.0),
    np.where(np.abs(T) < AT, 1 - np.abs(T) / AT, 0.0),
    np.exp(-np.abs(T) / TE),
]
STY = (("ink", "solid"), ("accent", "solid"), ("ink", "dashed"), ("ink", "dotted"))
NAMES = ("Gaussian", "cos^2", "triangle", "exponential")


def widths(f):
    e = np.trapezoid(f * f, T)
    dt = math.sqrt(float(np.trapezoid(T * T * f * f, T) / e))
    d = np.gradient(f, T)
    dw = math.sqrt(float(np.trapezoid(d * d, T) / e))
    return dt, dw


PROD = []
for f in PULSES:
    dt, dw = widths(f)
    assert abs(dt - 1) < 2e-4
    PROD.append(dt * dw)
assert [round(p, 3) for p in PROD] == [0.500, 0.513, 0.548, 0.707]
W = np.linspace(-3, 3, 241)


def spectrum(f):
    s = np.array([abs(np.trapezoid(f * np.cos(w * T), T)) ** 2 for w in W])
    return s / s[len(W) // 2]


ALT = ("(a) Four pulses of height 1 centred at 0: a dark bell, a coloured smooth hump, a dashed triangle and a dotted "
       "curve with a sharp peak and long tails. (b) Their energy spectra against the frequency from minus 3 to 3, "
       "each of height 1 at 0; the dotted one has the sharpest peak and the longest tails. (c) Four horizontal bars, "
       "one for each shape, of the lengths 0.500, 0.513, 0.548 and 0.707, with a dashed vertical line at one half.")


@figure("f4-03-width-products", size=(FULL, 2.0), panels=3, ratios=(1.0, 1.0, 1.1), share=False, alt=ALT)
def width_products(a, b, c):
    f = ph.Frame(a, (-5, 5), (0, 1.1), box=(0, 0, 2.0, 1.6))
    f.axes("t", "", xticks=[-4, -2, 0, 2, 4], yticks=[0, 0.5, 1], grid=False)
    k = np.abs(T) <= 5
    for p, (col, dash) in zip(PULSES, STY):
        f.curve((T[k][::20], p[k][::20]), color=col, width=style.CURVE, dash=dash)
    a.caption = "the pulses"

    g = ph.Frame(b, (-3, 3), (0, 1.1), box=(0, 0, 2.0, 1.6))
    g.axes("\\omega", "", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[0, 0.5, 1], grid=False)
    for p, (col, dash) in zip(PULSES, STY):
        g.curve((W, spectrum(p)), color=col, width=style.CURVE, dash=dash)
    b.caption = "the energy spectra"

    h = ph.Frame(c, (0, 0.8), (0, 4), box=(0.9, 0, 2.3, 1.6))
    h.axes("\\Delta t\\,\\Delta\\omega", "", xticks=[0, 0.5], yticks=[], grid=False)
    for i, (p, (col, dash), name) in enumerate(zip(PROD, STY, NAMES)):
        y0, y1 = 3.15 - i, 3.65 - i
        c.path([h(0, y0), h(p, y0), h(p, y1), h(0, y1)], color=col, width=style.CURVE, dash=dash, closed=True)
        c.label(h(p, (y0 + y1) / 2), "%.3f" % p, pos="right", gap=2)
        if name == "cos^2":
            c.label(h(0, (y0 + y1) / 2), "\\cos^2", pos="left", gap=4)
        else:
            c.text(h(0, (y0 + y1) / 2) - (0.08, 0), name, pos="left")
    c.path([h(0.5, 0), h(0.5, 4)], color="ink", width=style.CTRL, dash="dashed")
    c.caption = "the products"
