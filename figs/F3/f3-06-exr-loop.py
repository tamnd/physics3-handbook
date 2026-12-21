"""F3, Chapter 6, fig:dvc-exr-loop. The flow a(-y^2 x-hat + x^2 y-hat) and a square loop, exr:dvc-loop-circulation.

a = 0.20 1/(m s), L = 0.50 m. The arrows on a grid over [0, 0.75 m]^2 (length in proportion to the speed, the
longest cut short), and the square with the corners (0, 0), (L, 0), (L, L) and (0, L), traced counterclockwise. The
circulation round it is 2 a L^3 = 0.050 m^2/s, and the curl 2a(x + y) at the centre, 2aL, times the area L^2 gives
the same (asserted).
"""

import numpy as np
from _f3_06 import arrow_grid, curl2

from phb.figlib import figure, style
from phb.figlib import physics as ph

A, L = 0.20, 0.50


def v(x, y):
    return np.array([-A * y * y, A * x * x])


def circulation(n=2000):
    t = (np.arange(n) + 0.5) / n * L
    bottom, right = -A * 0.0 * t, A * L * L + 0 * t          # v_x on y = 0 and v_y on x = L
    top, left = -A * L * L + 0 * t, A * 0.0 * t               # v_x on y = L and v_y on x = 0
    return float(np.sum(bottom) + np.sum(right) - np.sum(top) - np.sum(left)) * L / n


assert abs(circulation() - 0.050) < 1e-6 and abs(curl2(v, L / 2, L / 2) * L * L - 0.050) < 1e-9

ALT = ("Arrows of a flow over a square region with the origin at the lower left. Near the origin the arrows are "
       "short; along the left side they point to the left, along the bottom they point up, and at the upper right "
       "they point up and to the left and are long. A coloured square loop of side L with one corner at the origin "
       "has arrows going round it counterclockwise.")


@figure("f3-06-exr-loop", size=(3.6, 2.3), alt=ALT)
def loop(c):
    c.view(-0.12, 0.92, -0.1, 0.86)
    c.axes(0, 0.75, 0, 0.75, xlabel="x", ylabel="y", xticks=[0.5], yticks=[0.5], xticklabels=["L"],
           yticklabels=["L"], over=0.08)
    g = np.arange(0.075, 0.76, 0.15)
    arrow_grid(c, v, g, g, scale=1.1, cap=0.14, least=0.012)
    sq = [(0, 0), (L, 0), (L, L), (0, L)]
    c.path(sq, color="accent", width=style.CURVE, closed=True)
    for p, q in (((0.2, 0), (0.3, 0)), ((L, 0.2), (L, 0.3)), ((0.3, L), (0.2, L)), ((0, 0.3), (0, 0.2))):
        c.arrow(p, q, color="accent", width=style.CURVE)
