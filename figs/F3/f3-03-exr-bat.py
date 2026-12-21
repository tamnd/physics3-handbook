"""F3, Chapter 3, fig:itg-exr-bat. A bat as a rod whose density grows along it (exr:itg-bat).

L = 0.84 m, lambda = 0.30 + 0.60 (x/L)^2 kg/m, from 0.30 at the handle to 0.90 at the far end (asserted). The bat
is drawn with a half thickness that grows as the square root of lambda (a solid of one density), above the graph of
lambda with the same x scale.
"""

import math

import numpy as np
from _f3_03 import BODY

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

L = 0.84


def lam(x):
    return 0.30 + 0.60 * (x / L) ** 2


assert abs(lam(0) - 0.30) < 1e-12 and abs(lam(L) - 0.90) < 1e-12

ALT = ("Above, a bat lying along the x axis, thin at the handle on the left and thick at the far end on the right. "
       "Below, with the same x axis from 0 to 0.84 metres, a graph of its density lambda in kilograms per metre: a "
       "curve that starts at 0.3 at the handle and bends up to 0.9 at the far end.")


@figure("f3-03-exr-bat", size=(WIDE, 2.5), alt=ALT)
def bat(c):
    f = ph.Frame(c, (0, 0.9), (0, 1.0), box=(0, 0, 3.0, 1.3))
    f.axes("x", "\\lambda", "m", "kg/m", xticks=[0, 0.2, 0.4, 0.6, 0.84], yticks=[0, 0.3, 0.6, 0.9],
           xticklabels=["0", "0.2", "0.4", "0.6", "0.84"], grid=False)
    f.curve(lam, 0, L)
    xs = np.linspace(0, L, 60)
    y0 = 1.85
    top = [(f(x, 0)[0], y0 + 0.07 * math.sqrt(lam(x) / 0.30)) for x in xs]
    bot = [(f(x, 0)[0], y0 - 0.07 * math.sqrt(lam(x) / 0.30)) for x in xs[::-1]]
    c.polygon([*top, *bot], fill=BODY)
    c.text((f(0, 0)[0], y0 + 0.12), "handle", pos="above right", size="footnotesize")
