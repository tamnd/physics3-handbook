"""F4, Chapter 3, fig:ftr-babinet. A slit and a hair of the same width in a Gaussian beam.

The beam has the amplitude b(x) = e^(-x^2/w^2) (intensity e^(-2x^2/w^2)) with w = 0.5 mm; the slit and the hair have
d = 80 um; lambda = 650 nm, L = 2.5 m, and q = 2 pi y/(lambda L). (a) The amplitude let through against x in um from
-300 to 300: the slit b r (accent) and the hair b (1 - r) (ink). (b) log10 of |a~(q)|^2 divided by the peak of the
slit, against y in mm from -70 to 70, for the slit (accent) and the hair (dashed): a~ of the slit by quadrature over
the opening, and a~ of the hair as b~ - a~slit with b~(q) = sqrt(pi) w e^(-w^2 q^2/4). Values below 1e-4 are drawn
at 1e-4. The beam adds to the hair only near the centre: beyond |y| = 5 mm the two patterns differ by less than
1e-6 of the peak of the slit (asserted). The dots mark the dark places of the slit at the steps lambda L/d =
20.3125 mm, where the hair is below 1e-4 too (asserted).
"""

import math

import numpy as np
from _f4_03 import thin

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

W, D, LAM, L = 0.5e-3, 80e-6, 650e-9, 2.5
STEP = 1e3 * LAM * L / D
Y = np.unique(np.concatenate([np.linspace(-70, 70, 2801), [k * STEP for k in (-3, -2, -1, 1, 2, 3)]]))
Q = 2 * math.pi * Y * 1e-3 / (LAM * L)
XS = np.linspace(-D / 2, D / 2, 2001)
WX = np.full_like(XS, XS[1] - XS[0])
WX[0] = WX[-1] = WX[0] / 2
BX = np.exp(-XS ** 2 / W ** 2)
SLIT = (np.exp(-1j * np.outer(Q, XS)) * (BX * WX)).sum(axis=1)
BEAM = math.sqrt(math.pi) * W * np.exp(-(W * Q) ** 2 / 4)
HAIR = BEAM - SLIT
P0 = abs(SLIT[np.argmin(abs(Y))]) ** 2
IS, IH = abs(SLIT) ** 2 / P0, abs(HAIR) ** 2 / P0
far = abs(Y) > 5
assert np.max(abs(IS[far] - IH[far])) < 1e-6
for k in (-3, -2, -1, 1, 2, 3):
    i = np.argmin(abs(Y - k * STEP))
    assert IS[i] < 1e-4 and IH[i] < 1e-4


def lg(v):
    return np.log10(np.maximum(v, 1e-4))


ALT = ("(a) A graph of the amplitude let through against the place across the beam, from minus 300 to 300 "
       "micrometres: the slit is a coloured box of height 1 that is 80 micrometres wide, and the hair is a dark line "
       "near 1 with a gap of the same width in the middle. (b) A graph on a logarithmic scale of the light on the wall "
       "against the place from minus 70 to 70 millimetres. The coloured curve of the slit and the dashed curve of the "
       "hair lie on top of each other, with dips at the dots about 20 millimetres apart, except at the centre, where "
       "the hair rises a hundred times higher in a narrow spike.")


@figure("f4-03-babinet", size=(FULL, 1.9), panels=2, ratios=(1.0, 1.5), share=False, alt=ALT)
def babinet(a, b):
    f = ph.Frame(a, (-300, 300), (0, 1.15), box=(0, 0, 1.9, 1.6))
    f.axes("x\\;(\\mu\\mathrm{m})", "", "", "", xticks=[-300, -40, 40, 300], yticks=[0, 1], grid=False)
    x = np.linspace(-300, 300, 1201)
    bx = np.exp(-(x * 1e-6) ** 2 / W ** 2)
    r = (abs(x) <= 40).astype(float)
    f.curve((x, bx * (1 - r)), color="ink", width=style.CURVE)
    f.curve((x, bx * r), color="accent", width=style.CURVE)
    a.caption = "behind the screen"

    g = ph.Frame(b, (-70, 70), (-4, 2.4), box=(0, 0, 3.0, 1.6))
    g.axes("y", "I", "mm", "", xticks=[-60, -40, -20, 0, 20, 40, 60], yticks=[-4, -2, 0, 2],
           yticklabels=["10^{-4}", "10^{-2}", "1", "10^{2}"], grid=False, xat=-4)
    g.curve(thin(Y, lg(IS), 1800), color="accent", width=style.CURVE)
    g.curve(thin(Y, lg(IH), 1800), color="ink", width=style.CTRL, dash="dashed")
    for k in (-3, -2, -1, 1, 2, 3):
        g.point(k * STEP, -4, r=1.8)
    b.caption = "on the wall"
