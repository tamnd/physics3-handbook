"""F4, Chapter 9, fig:lgd-exr-abs. The pattern |x| on a sphere and its Legendre sums, exr:lgd-abs.

Against x = cos(theta) from -1 to 1: |x| (dashed) and its sums up to l = 0, 2 and 4, the last in accent. The weights
c_l = (2 l + 1) times the integral of x P_l from 0 to 1 (|x| is even) are found by 8-point Gauss on [0, 1], which is
exact for these polynomials: c0 = 1/2, c2 = 5/8, c4 = -3/16 (asserted). The sum up to l = 4 is 0.117 at the kink
x = 0 and 0.9375 at the poles (asserted). Labels: l <= 0 above its line at x = 0, l <= 2 at its right end (1.125),
l <= 4 below and right of its right end (0.9375), in the accent.
"""

import numpy as np
from numpy.polynomial import legendre as L

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

GX, GW = L.leggauss(8)
U, UW = (GX + 1) / 2, GW / 2


def coef(l):
    e = np.zeros(l + 1)
    e[l] = 1
    return (2 * l + 1) * np.sum(UW * U * L.legval(U, e))


C = [coef(l) for l in range(5)]
assert abs(C[0] - 0.5) < 1e-12 and abs(C[2] - 0.625) < 1e-12 and abs(C[4] + 0.1875) < 1e-12
X = np.linspace(-1, 1, 801)


def part(lmax):
    e = np.zeros(lmax + 1)
    for l in range(0, lmax + 1, 2):
        e[l] = C[l]
    return L.legval(X, e)


S = {l: part(l) for l in (0, 2, 4)}
assert abs(S[4][400] - 0.1171875) < 1e-9 and abs(S[4][-1] - 0.9375) < 1e-12

ALT = ("Against x from minus 1 to 1: a dashed V shape, the absolute value of x, from 1 at both ends down to 0 in "
       "the middle. A flat line at one half is the sum up to l = 0. A parabola from 1.125 at the ends to 0.19 in "
       "the middle is the sum up to l = 2. The highlighted sum up to l = 4 follows the V closely, ending at 0.94 at "
       "both ends and rounding off the corner at 0.12 in the middle.")


@figure("f4-09-exr-abs", size=(WIDE, 2.3), alt=ALT)
def exr_abs(c):
    f = ph.Frame(c, (-1, 1), (0, 1.2), box=(0, 0, 3.0, 1.7))
    f.axes("x", "f", xticks=[-1, -0.5, 0, 0.5, 1], yticks=[0, 0.5, 1], grid=False)
    f.curve((X, np.abs(X)), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((X, S[0]), color="ink", width=style.VECTOR)
    f.curve((X, S[2]), color="ink", width=style.VECTOR)
    f.curve((X, S[4]), color="accent", width=style.CURVE)
    c.label(f(0, 0.5), "\\ell \\le 0", pos="above", size="small", gap=2, halo=True)
    c.label(f(1, S[2][-1]), "\\ell \\le 2", pos="right", size="small", gap=3)
    c.label(f(1, S[4][-1]), "\\ell \\le 4", pos="below right", size="small", gap=2, color="accent")
