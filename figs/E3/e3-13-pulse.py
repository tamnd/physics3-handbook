"""E3, Chapter 13, fig:lim-pulse. A pulse in a fibre of fused silica at 1550 nm.

(a) The dispersion parameter of the material, D = -(lambda/c) d2n/dlambda2 (eq:lim-fibre-spread, D_silica of
_e3_13c), against lambda from 1.0 to 1.8 um. Asserted in _e3_13c: D = 0 at 1.273 um and D = 21.9 ps/(nm km) at
1550 nm; both are marked with dots. A thin line marks D = 0.
(b) A Gaussian pulse 100 ps long (full width at half height) from a laser with a band of 0.1 nm, against the time
from its centre, at the start and after 50 and 100 km. The spread D L dlambda adds in quadrature to the width:
219 ps over 100 km (asserted), so the width is 100, 148 and 241 ps ("about 240 ps" in the text, asserted). The
energy stays the same, so the peak falls as 100/width. The start in the accent; the others in ink, dashed and
dotted. Labels L = 0, 50 and 100 km at the peaks.
"""

import math

import numpy as np

from _e3_13 import W
from _e3_13c import LAM_ZERO, D_silica
from phb.figlib import figure, style
from phb.figlib import physics as ph

LS = np.linspace(1.0, 1.8, 801)
DS = D_silica(LS)
D1550 = float(D_silica(1.55))
T0, BAND = 100.0, 0.1                      # ps, nm
SPREAD = D1550 * 100 * BAND                # ps over 100 km
WIDTHS = [math.hypot(T0, D1550 * L * BAND) for L in (0, 50, 100)]
assert round(SPREAD) == 219 and round(WIDTHS[2] / 10) * 10 == 240 and round(WIDTHS[1]) == 148
assert round(D1550 * 100 * 1.0 / 1000, 1) == 2.2         # a band of 1 nm: 2.2 ns over 100 km
assert -40 < float(DS.min()) < -39 and 36 < float(DS.max()) < 37
TS = np.linspace(-400, 400, 801)


def pulse(t, w):
    return (T0 / w) * np.exp(-4 * math.log(2) * (t / w) ** 2)


BOX = (0.0, 0.0, 2.2, 1.6)

ALT = ("Two graphs. (a) The dispersion parameter of fused silica against the wavelength from 1.0 to 1.8 micrometres. "
       "It rises from about minus 40 picoseconds per nanometre and kilometre, crosses zero at 1.273 micrometres, "
       "reaches 21.9 at 1.55 micrometres, both marked, and 37 at 1.8. (b) The intensity of a pulse 100 picoseconds "
       "long, relative to its peak at the start, against the time from its centre, from minus 400 to 400 picoseconds, "
       "at the start, after 50 kilometres and after 100 kilometres. It widens to about 150 and 240 picoseconds, and "
       "its peak falls to about two thirds and to less than half.")


@figure("e3-13-pulse", size=(W(1.0), 2.2), panels=2, share=False, alt=ALT)
def pulse_fig(a, b):
    f = ph.Frame(a, (1.0, 1.8), (-40, 40), box=BOX)
    f.axes(r"\lambda\;(\mu\mathrm{m})", r"D\;(\mathrm{ps/(nm\,km)})", xticks=[1.0, 1.2, 1.4, 1.6, 1.8],
           yticks=[-40, -20, 0, 20, 40], grid=False, over=(0.15, 0.1))
    a.segment(f(1.0, 0), f(1.8, 0), color="muted", width=style.CONSTR)
    f.curve((LS, DS), color="accent", width=style.CURVE)
    f.point(LAM_ZERO, 0.0)
    a.label(f(LAM_ZERO, 0.0), r"1.273", pos="above left", gap=2)
    f.point(1.55, D1550)
    a.label(f(1.55, D1550), r"21.9", pos="below right", gap=2)
    g = ph.Frame(b, (-400, 400), (0, 1.1), box=BOX)
    g.axes(r"t\;(\mathrm{ps})", r"I/I_0", xticks=[-400, -200, 0, 200, 400], yticks=[0, 0.5, 1], grid=False,
           over=(0.15, 0.1))
    styles = [("accent", style.CURVE, "solid"), ("ink", style.VECTOR, "dashed"), ("ink", style.VECTOR, "dotted")]
    names = [r"L = 0", r"50\ \mathrm{km}", r"100\ \mathrm{km}"]
    for w, (col, wd, dash), name in zip(WIDTHS, styles, names, strict=True):
        g.curve((TS, pulse(TS, w)), color=col, width=wd, dash=dash)
        x = 0.42 * w
        b.label(g(x, float(pulse(x, w))), name, pos="right", gap=2)
