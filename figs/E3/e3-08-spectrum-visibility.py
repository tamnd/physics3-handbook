"""E3, Chapter 8, fig:coh-spectrum-visibility. Three spectra with the same width Delta nu at half height (FWHM) and
the area 1, and the degree of coherence |gamma(tau)| that each gives (tbl:coh-tau-c). The moving twin is the
interactive coh-spectrum; these are its exact formulas.

With u = (nu - nu0) / Delta nu, the spectra in units of 1 / Delta nu (so that each has the area 1 in u):
- flat:       s Delta nu = 1 for |u| < 1/2, 0 outside (eq:coh-flat);
- Gaussian:   s Delta nu = 2 sqrt(ln 2 / pi) exp(-4 ln 2 u^2), the peak 0.9394;
- Lorentzian: s Delta nu = (1 / (2 pi)) / (u^2 + 1/4), the peak 2 / pi = 0.6366.
Each is 1/2 of its peak at u = +-1/2 (asserted), and each has the area 1 (asserted by a sum).

With x = tau Delta nu, the envelopes, the magnitude of the cosine transform of each spectrum about nu0:
- flat:       |gamma| = |sin(pi x) / (pi x)|, zeros at x = 1, 2, 3;
- Gaussian:   |gamma| = exp(-(pi x)^2 / (4 ln 2));
- Lorentzian: |gamma| = exp(-pi x).
The three formulas are checked against a numerical transform of the three spectra (asserted to 2e-3).

(a) the spectra against u from -3 to 3; (b) |gamma| against x from 0 to 3. One style for each shape in both panels:
flat in series1 (solid), Gaussian in series2 (dashed), Lorentzian in series3 (dotted), with a legend in (a).
"""

import math

import numpy as np

from _e3_07 import W
from phb.figlib import figure, style
from phb.figlib import physics as ph

LN2 = math.log(2)
G0 = 2 * math.sqrt(LN2 / math.pi)


def s_flat(u):
    return np.where(np.abs(u) < 0.5, 1.0, 0.0)


def s_gauss(u):
    return G0 * np.exp(-4 * LN2 * np.asarray(u, float) ** 2)


def s_lor(u):
    return (1 / (2 * math.pi)) / (np.asarray(u, float) ** 2 + 0.25)


def g_flat(x):
    return np.abs(np.sinc(np.asarray(x, float)))          # numpy sinc is sin(pi x)/(pi x)


def g_gauss(x):
    return np.exp(-(math.pi * np.asarray(x, float)) ** 2 / (4 * LN2))


def g_lor(x):
    return np.exp(-math.pi * np.asarray(x, float))


# ---------------------------------------------------------------------------------------------- checks
assert round(G0, 4) == 0.9394 and round(2 / math.pi, 4) == 0.6366
for _s in (s_gauss, s_lor):
    assert abs(float(_s(0.5)) - 0.5 * float(_s(0.0))) < 1e-12
_u = np.linspace(-400.0, 400.0, 800001)
_du = _u[1] - _u[0]
for _s in (s_flat, s_gauss, s_lor):
    _area = float(np.sum(_s(_u)) * _du)
    assert abs(_area - 1) < 2e-3, _area
for _x in (0.25, 0.5, 1.0, 1.5):
    for _s, _g in ((s_flat, g_flat), (s_gauss, g_gauss), (s_lor, g_lor)):
        _num = abs(float(np.sum(_s(_u) * np.cos(2 * math.pi * _u * _x)) * _du))
        assert abs(_num - float(_g(_x))) < 2e-3, (_s.__name__, _x, _num)

STYLES = [("flat", "series1", "solid"), ("Gaussian", "series2", "dashed"), ("Lorentzian", "series3", "dotted")]

ALT = ("Two graphs. (a) Three spectra of the same width at half height and the same area, against the frequency "
       "offset in units of the width, from minus 3 to 3: a flat spectrum, a rectangle of height 1 and width 1; a "
       "Gaussian with a peak of 0.94; and a Lorentzian with a lower peak of 0.64 and long tails. (b) The degree of "
       "coherence that each gives, against the delay times the width, from 0 to 3. All three start at 1. The flat "
       "spectrum gives a curve that falls to zero at 1, 2 and 3 with small lobes between. The Gaussian falls smoothly "
       "and is near zero by 1. The Lorentzian falls as an exponential and keeps a long tail.")


@figure("e3-08-spectrum-visibility", size=(W(1.0), 2.15), panels=2, share=True, alt=ALT)
def spectrum_visibility(a, b):
    # ------------------------------------------------------------------------------------- (a) the spectra
    f = ph.Frame(a, (-3, 3), (0, 1.2), box=(0, 0, 3.0, 1.9))
    f.axes("", r"s\,\Delta\nu", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[0, 0.5, 1], grid=False)
    a.label(f(0, 0) + (0, -0.36), r"(\nu - \nu_0)/\Delta\nu", pos="below", gap=2)
    u = np.linspace(-3, 3, 601)
    flat = [f(-3, 0), f(-0.5, 0), f(-0.5, 1), f(0.5, 1), f(0.5, 0), f(3, 0)]
    a.path(flat, color="series1", width=style.CURVE)
    f.curve((u, s_gauss(u)), color="series2", width=style.CURVE, dash="dashed")
    f.curve((u, s_lor(u)), color="series3", width=style.CURVE, dash="dotted")
    for i, (name, col, dash) in enumerate(STYLES):
        y = 1.12 - 0.16 * i
        a.segment(f(0.85, y), f(1.5, y), color=col, width=style.CURVE, dash=dash)
        a.text(f(1.5, y), name, pos="right", gap=3)
    a.caption = "the spectra"
    # ------------------------------------------------------------------------------------- (b) the envelopes
    g = ph.Frame(b, (0, 3), (0, 1.2), box=(0, 0, 3.0, 1.9))
    g.axes(r"\tau\,\Delta\nu", r"|\gamma|", xticks=[0, 1, 2, 3], yticks=[0, 0.5, 1], grid=False)
    x = np.linspace(0, 3, 901)
    g.curve((x, g_flat(x)), color="series1", width=style.CURVE)
    g.curve((x, g_gauss(x)), color="series2", width=style.CURVE, dash="dashed")
    g.curve((x, g_lor(x)), color="series3", width=style.CURVE, dash="dotted")
    b.caption = "the degree of coherence"
