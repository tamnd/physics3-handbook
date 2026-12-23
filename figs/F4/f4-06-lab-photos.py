"""F4, Chapter 6, fig:pde-lab-photos. The simulated photos of the lab, read along the vertical through the centre.

lab_photos() of _f4_06 (seed 6072026): the absorbance on the line z with 3 % and 0.008 of noise and a scale error of
1.5 % for each photo. (a) A against z for -30 mm <= z <= 30 mm at 12 h, 24 h (accent) and 72 h: the readings (dots,
every second one) and the fitted Gaussians A_p exp(-z^2/(2 sigma^2)); the fitted sigma 6.154, 8.190 and 14.535 mm
(asserted in _f4_06). (b) ln A against z^2 at 24 h for the 76 points with 0.05 < A < 1 (asserted), with the
least-squares line of slope -1/(2 sigma^2) = -0.0074545 per mm^2 (asserted).
"""

import math

import numpy as np
from _f4_06 import LAB

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

PICK = (3, 4, 6)                     # 12 h, 24 h, 72 h
ZF = np.linspace(-30, 30, 301)
R24 = LAB[4]
assert R24[0] == 24.0 and int(R24[4].sum()) == 76 and round(float(R24[8][1]), 7) == -0.0074545
assert round(1 / math.sqrt(-2 * R24[8][1]), 3) == 8.190


def fitted(r, z):
    return math.exp(r[8][0]) * np.exp(r[8][1] * np.asarray(z) ** 2)


X2 = R24[3][R24[4]] ** 2
Y = np.log(R24[2][R24[4]])
XL = np.array([0.0, 355.0])

ALT = ("(a) The absorbance against the height from minus 30 to 30 millimetres, at three times. At 12 hours the dots "
       "form a narrow bell about 1.1 high; at 24 hours (highlighted) a bell about 0.6 high; at 72 hours a low wide "
       "bell about 0.2 high. A fitted curve runs through each set of dots. (b) The logarithm of the absorbance "
       "against the square of the height at 24 hours: the dots fall on a straight line from about minus 0.5 to "
       "about minus 3.")


@figure("f4-06-lab-photos", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def lab_photos(a, b):
    f = ph.Frame(a, (-30, 30), (0, 1.35), box=(0, 0, 2.2, 1.5))
    f.axes("z", "A", "mm", "", xticks=[-30, -15, 0, 15, 30], yticks=[0, 0.5, 1], grid=False, yat=-30)
    for k in PICK:
        r = LAB[k]
        col = "accent" if k == 4 else "ink"
        f.curve((ZF, fitted(r, ZF)), color=col, width=style.CURVE if k == 4 else style.VECTOR)
        for z, v in zip(r[3][::2], r[2][::2]):
            if -30 <= z <= 30:
                f.point(float(z), float(max(v, 0.0)), r=1.0, color=col)
    a.text(f(6.0, float(fitted(LAB[3], 6.0))), "12 h", pos="above right", size="small", gap=3)
    a.text(f(-8.5, float(fitted(LAB[4], 8.5))), "24 h", pos="above left", size="small", gap=4, color="accent")
    a.text(f(20.0, float(fitted(LAB[6], 20.0))), "72 h", pos="above right", size="small", gap=3)
    a.caption = "absorbance profiles"

    g = ph.Frame(b, (0, 450), (-3.2, 0), box=(0, 0, 2.0, 1.5))
    g.axes("z^2", "\\ln A", "mm^2", "", xticks=[0, 200, 400], yticks=[-3, -2, -1, 0], grid=False, xat=-3.2)
    g.curve((XL, R24[8][0] + R24[8][1] * XL), color="accent", width=style.VECTOR)
    for x, y in zip(X2, Y):
        g.point(float(x), float(y), r=1.1)
    b.label(g(200, R24[8][0] + R24[8][1] * 200), "\\sigma = 8.19\\,\\mathrm{mm}", pos="above right", size="small",
            gap=5, color="accent")
    b.caption = "a straight line at 24 h"
