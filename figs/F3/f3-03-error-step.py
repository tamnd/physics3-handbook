"""F3, Chapter 3, fig:itg-error-step. The errors of the three rules for the integral of e^(-x^2) from 0 to 2.

I = sqrt(pi)/2 erf(2) = 0.8820814. The errors for n = 2, 4, ..., 64 strips (h = 2/n) are those of the table of the
text (asserted to 1 percent); the figure plots log10 |error| against log10 h, with lines through the points.
"""

import math

import numpy as np
from _f3_03 import midpoint, simpson, trap

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

I = math.sqrt(math.pi) / 2 * math.erf(2.0)
assert abs(I - 0.8820814) < 5e-8
NS = np.array([2, 4, 8, 16, 32, 64])
gauss = lambda x: np.exp(-np.asarray(x, float) ** 2)  # noqa: E731
ERR = {"M": [midpoint(gauss, 0, 2, n) - I for n in NS], "T": [trap(gauss, 0, 2, n) - I for n in NS],
       "S": [simpson(gauss, 0, 2, n) - I for n in NS]}
TABLE = {"M": (2.12e-3, 7.08e-4, 1.87e-4, 4.75e-5, 1.19e-5, 2.98e-6),
         "T": (-5.04e-3, -1.46e-3, -3.78e-4, -9.51e-5, -2.38e-5, -5.96e-6),
         "S": (-5.21e-2, -2.69e-4, -1.59e-5, -9.94e-7, -6.21e-8, -3.88e-9)}
for key, row in TABLE.items():
    assert np.allclose(ERR[key], row, rtol=0.01), key

ALT = ("A graph on log-log axes of the size of the error, from 10 to the minus 9 to 10 to the minus 1, against the "
       "step h, from 0.03 to 1, for the three rules. The midpoint errors and the trapezoid errors fall along two "
       "parallel straight lines as h gets smaller, the trapezoid line a little above the midpoint line. The Simpson "
       "errors start highest at h = 1, then drop below both and fall along a steeper straight line, to about 4 times "
       "10 to the minus 9 at the smallest step.")


@figure("f3-03-error-step", size=(WIDE, 2.6), alt=ALT)
def errors(c):
    f = ph.Frame(c, (-1.6, 0.1), (-9, -1), box=(0, 0, 3.0, 2.0))
    f.axes("h", "\\lvert \\text{error} \\rvert", "", "", xticks=[-1.5, -1, -0.5, 0],
           xticklabels=["0.03", "0.1", "0.3", "1"], yticks=[-9, -7, -5, -3, -1],
           yticklabels=["10^{-9}", "10^{-7}", "10^{-5}", "10^{-3}", "10^{-1}"], grid=True)
    lh = np.log10(2.0 / NS)
    for k, (key, name) in enumerate((("M", "\\text{midpoint}"), ("T", "\\text{trapezoid}"),
                                     ("S", "\\text{Simpson}"))):
        ly = np.log10(np.abs(ERR[key]))
        col = f"series{k + 1}"
        f.curve((lh, ly), color=col, width=style.VECTOR)
        for x, y in zip(lh, ly, strict=True):
            f.point(x, y, color=col, r=2.0)
        at = {"M": 2, "T": 3, "S": 3}[key]
        c.label(f(lh[at], ly[at]), name, pos={"M": "below right", "T": "above left", "S": "below left"}[key],
                color=col)
