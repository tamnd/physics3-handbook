"""F3, Chapter 14, fig:fsr-two-sines. Sums of two sines.

(a) sin(w t) + 0.5 sin(2 w t + pi/2): a fundamental and its second harmonic. The sum repeats with the period T of the
fundamental. (b) sin(w t) + sin(1.5 w t): the frequencies are in the ratio 2 : 3, and the sum repeats only after 2T,
the time in which the first makes two cycles and the second three (asserted).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = np.linspace(0, 2, 801)
A1 = np.sin(2 * math.pi * T)
A2 = 0.5 * np.sin(4 * math.pi * T + math.pi / 2)
B2 = np.sin(3 * math.pi * T)
assert np.allclose((A1 + A2)[:400], (A1 + A2)[400:800]) and np.allclose((A1 + B2)[0], (A1 + B2)[800])
assert not np.allclose((A1 + B2)[:400], (A1 + B2)[400:800])

ALT = ("Two graphs over two periods T of the fundamental. (a) A sine (grey), a smaller sine of twice the frequency "
       "(grey, dashed), and their sum (accent), which has a lopsided shape that repeats after each period T. "
       "(b) A sine and a sine of one and a half times the frequency (grey) and their sum (accent), whose shape "
       "repeats only once in the two periods shown, after 2T.")


def panel(c, parts, total, cap, brace, lab):
    f = ph.Frame(c, (0, 2), (-2.2, 2.2), box=(0, 0, 2.3, 1.8))
    f.axes("", "", xticks=(0, 0.5, 1, 1.5, 2), yticks=(-2, -1, 0, 1, 2), xat=-2.2)
    c.path([f(0, 0), f(2, 0)], color="light", width=style.GRID)
    c.label(f(0, 2.2) + (0, 0.2), r"s", pos="right", gap=2)
    c.label(f(2, -2.2) + (0.25, 0), r"t/T", pos="right", gap=2)
    for y, dash in parts:
        f.curve((T, y), color="muted", width=style.CTRL, dash=dash)
    f.curve((T, total), color="accent", width=style.CURVE)
    c.brace(f(brace, 2.05), f(0, 2.05), lab, amplitude=4)
    c.caption = cap


@figure("f3-14-two-sines", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def two_sines(a, b):
    panel(a, ((A1, "solid"), (A2, "dashed")), A1 + A2, "a harmonic", 1, r"T")
    panel(b, ((A1, "solid"), (B2, "dashed")), A1 + B2, r"frequencies in the ratio 2\,:\,3", 2, r"2T")
