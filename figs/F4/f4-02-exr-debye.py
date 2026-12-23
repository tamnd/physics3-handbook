"""F4, Chapter 2, fig:ctr-exr-debye. The relaxation response chi_0/(1 + i omega tau).

(a) The plane of a complex omega tau, with the single pole of chi at omega tau = i (dot, asserted: 1 + i (i) = 0) on
the positive imaginary axis and the lower half plane, where chi is analytic, shaded. (b) chi'/chi_0 = 1/(1 + w^2)
(ink) and chi''/chi_0 = w/(1 + w^2) (accent), with w = omega tau, against log10 w from -2 to 2: chi' falls through
1/2 at w = 1, where chi'' has its peak 1/2 (asserted).
"""

import numpy as np
from _f4_01 import zaxes

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

POLE = 1j
assert abs(1 + 1j * POLE) < 1e-15
LW = np.linspace(-2, 2, 801)
WW = 10 ** LW
C1 = 1 / (1 + WW * WW)
C2 = WW / (1 + WW * WW)
assert abs(C2.max() - 0.5) < 1e-9 and abs(LW[C2.argmax()]) < 1e-9 and abs(C1[400] - 0.5) < 1e-9
assert np.allclose(C1 - 1j * C2, 1 / (1 + 1j * WW))

ALT = ("(a) The plane of a complex frequency times tau, with the lower half shaded and one dot on the imaginary "
       "axis at i. (b) A graph against the frequency times tau on a logarithmic scale from 0.01 to 100. The dark "
       "curve starts at 1 and falls through a half at 1 to zero; the coloured curve rises from zero to a peak of "
       "a half at 1 and falls back to zero.")


@figure("f4-02-exr-debye", size=(FULL, 2.0), panels=2, ratios=(0.8, 1.2), share=False, alt=ALT)
def exr_debye(a, b):
    a.view(-1.9, 2.1, -1.55, 1.95)
    a.region([(-1.6, 0.0), (1.6, 0.0), (1.6, -1.4), (-1.6, -1.4)], color="muted", k=0.8)
    zaxes(a, -1.6, 1.6, -1.4, 1.6, xticks=[], yticks=[], names=("", ""))
    a.label((1.9, 0.0), "\\mathrm{Re}\\,\\omega\\tau", pos="below left", gap=4)
    a.label((0.0, 1.75), "\\mathrm{Im}\\,\\omega\\tau", pos="right", gap=4)
    a.point((0.0, 1.0), "i", pos="right", r=2.0)
    a.caption = "the pole"

    f = ph.Frame(b, (-2, 2), (0, 1.1), box=(0, 0, 2.6, 1.8))
    f.axes("\\omega\\tau", "", xticks=[-2, -1, 0, 1, 2], xticklabels=["0.01", "0.1", "1", "10", "100"],
           yticks=[0, 0.5, 1], grid=False)
    f.curve((LW, C1), color="ink", width=style.CURVE)
    f.curve((LW, C2), color="accent", width=style.CURVE)
    b.caption = "$\\chi'/\\chi_0$ and $\\chi''/\\chi_0$"
