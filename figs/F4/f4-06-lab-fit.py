"""F4, Chapter 6, fig:pde-lab-fit. The diffusivity from the widths, and the edge seen by eye.

lab_photos() and lab_fit() of _f4_06. (a) sigma^2 in mm^2 against t in h for the seven photos, with bars of
+- u(sigma^2) = 2 sigma u(sigma), and the weighted line 1.14 + 2.860 t (accent), D = 3.972e-10 m^2/s (asserted in
_f4_06). (b) r_e^2 against t: the seven edges seen by eye (dots, 40.3 to 612.9 mm^2, asserted) and the curve
2 s^2 ln(A_p/A_*) for t up to 160 h, with s^2 = 1.14 + 2.860 t, A_p = 0.6 s24^2/s^2 and A_* = 0.0467; it peaks at
t = 115.4 h with 662.2 mm^2 (asserted).
"""

import math

import numpy as np
from _f4_06 import LAB, LAB_A24, LAB_ASTAR, LAB_P, LAB_Q, LAB_U

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = np.array([r[0] for r in LAB])
E2 = np.array([r[7] for r in LAB]) ** 2
assert round(float(E2[0]), 1) == 40.3 and round(float(E2[-1]), 1) == 612.9
TL = np.linspace(0, 80, 2)
TC = np.linspace(0.5, 160, 320)
Q24 = LAB_P[0] + LAB_P[1] * 24.0
Q = LAB_P[0] + LAB_P[1] * TC
RE2 = 2 * Q * np.log(LAB_A24 * Q24 / (Q * LAB_ASTAR))
assert round(float(TC[np.argmax(RE2)]), 0) == 115.0 and round(float(RE2.max()), 1) == 662.2

ALT = ("(a) The square of the width against the time from 0 to 80 hours: seven dots with short bars rise from about "
       "4 to about 210 square millimetres along a straight highlighted line. (b) The square of the edge radius read "
       "by eye against the time from 0 to 160 hours: seven dots rise steeply at first and then more slowly, from "
       "about 40 to about 610 square millimetres. A curve through them flattens to a peak of about 660 near 115 "
       "hours and then falls.")


@figure("f4-06-lab-fit", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def lab_fit(a, b):
    f = ph.Frame(a, (0, 80), (0, 240), box=(0, 0, 2.0, 1.5))
    f.axes("t", "\\sigma^2", "h", "mm^2", xticks=[0, 24, 48, 72], yticks=[0, 100, 200], grid=False)
    f.curve((TL, LAB_P[0] + LAB_P[1] * TL), color="accent", width=style.VECTOR)
    f.errorbars(T, LAB_Q, yerr=LAB_U)
    for t, q in zip(T, LAB_Q):
        f.point(float(t), float(q), r=1.6)
    a.label(f(30, LAB_P[0] + LAB_P[1] * 30), "\\sigma_0^2 + 2Dt", pos="above left", size="small", gap=4,
            color="accent")
    a.caption = "the width"

    g = ph.Frame(b, (0, 160), (0, 720), box=(0, 0, 2.2, 1.5))
    g.axes("t", "r_\\mathrm{e}^2", "h", "mm^2", xticks=[0, 48, 96, 144], yticks=[0, 200, 400, 600], grid=False)
    g.curve((TC, RE2), color="ink", width=style.VECTOR)
    for t, e in zip(T, E2):
        g.point(float(t), float(e), r=1.6)
    b.text(g(96, 300), "the edge seen", pos="right", size="small", gap=3)
    b.caption = "the visible edge"
