"""F3, Chapter 6, fig:dvc-grid-error. The error of the central difference for the curl against the step.

The test field v = U(-sin ky, sin kx) of sec:dvc-grids, in units of 1/k and U. (a) Its arrows on [-pi, pi]^2, with the
grid of step h = 0.8/k as dots and the stencil at the origin (the centre and the four neighbours, accent). (b) The
fraction by which the estimate 2Uk sin(kh)/(kh) falls short of 2Uk, 1 - sin(kh)/(kh), at kh = 1, 0.5, 0.25, 0.1 and
0.05: 0.1585, 0.0411, 0.0104, 0.00167 and 0.00042 (the 16, 4.1, 1.0, 0.17 and 0.04 percent of the table, asserted),
with the dashed line (kh)^2/6, on logarithmic axes.
"""

import math

import numpy as np
from _f3_06 import arrow_grid

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

KH = np.array([1.0, 0.5, 0.25, 0.1, 0.05])
ERR = 1 - np.sin(KH) / KH
assert np.allclose(2 * np.sin(KH) / KH, (1.6829, 1.9177, 1.9792, 1.99667, 1.99917), atol=5e-5)
assert np.allclose(100 * ERR, (16, 4.1, 1.0, 0.17, 0.04), rtol=0.06)
H = 0.8


def field(x, y):
    return np.array([-math.sin(y), math.sin(x)])


ALT = ("(a) A field of arrows that turn in a checkerboard of cells, counterclockwise and clockwise in turn, with a "
       "grid of dots and five coloured dots at the middle: the centre and its four neighbours. (b) A graph on "
       "logarithmic axes of the error of the estimate of the curl against the step k h, from 0.05 to 1: five dots "
       "on a straight line that rises with the step, from about 0.04 percent to 16 percent, close to the dashed "
       "line of k h squared over 6.")


@figure("f3-06-grid-error", size=(FULL, 2.3), panels=2, ratios=(1.0, 1.25), share=False, alt=ALT)
def grid_error(a, b):
    P = math.pi
    a.view(-P, P, -P, P)
    a.rounded_rect(-P, -P, P, P, 0.1, color="muted", width=0.4)
    g = np.arange(-2.8, 2.81, 0.56)
    arrow_grid(a, field, g, g, scale=0.42, cap=0.48, least=0.06)
    for i in range(-3, 4):
        for j in range(-3, 4):
            if abs(i) + abs(j) > 1:
                a.point((i * H, j * H), r=0.9, color="muted")
    for p in ((0, 0), (H, 0), (-H, 0), (0, H), (0, -H)):
        a.point(p, r=1.8, color="accent")
    a.label((H / 2, 0), "h", pos="below", gap=3, halo=True)
    a.caption = "the test field and the stencil"

    lx0, lx1, ly0, ly1 = math.log10(0.04), math.log10(1.4), -4.0, 0.0
    f = ph.Frame(b, (lx0, lx1), (ly0, ly1), box=(0, 0, 2.8, 1.6))
    xt = [0.05, 0.1, 0.5, 1.0]
    f.axes("kh", "\\text{error}", "", "", xticks=[math.log10(x) for x in xt], yticks=[-4, -3, -2, -1, 0],
           xticklabels=["0.05", "0.1", "0.5", "1"], yticklabels=["10^{-4}", "10^{-3}", "0.01", "0.1", "1"],
           grid=True)
    f.curve(lambda u: math.log10((10**u) ** 2 / 6), lx0, lx1, color="ink", width=style.CTRL, dash="dashed")
    for x, e in zip(KH, ERR):
        f.point(math.log10(x), math.log10(e), r=2.0, color="accent")
    b.caption = "the error against the step"
