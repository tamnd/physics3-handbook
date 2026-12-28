"""E3, Chapter 10, fig:dif-poisson. The shadow of a round disc and Poisson's spot.

A disc of radius b = 1.5 mm (3.0 mm across) in a plane wave of lambda = 650 nm, a screen L = 2.0 m behind it, so the
Fresnel number of the disc is N_F = b^2 / (lambda L) = 1.73. By Babinet's principle the field behind the disc is the
open wave minus the field of a round hole of the same size: E_disc = 1 - E_hole, the phase exp(-ikL) dropped from
both, with the Fresnel integral of the hole
E_hole(X) = (2 pi i / (lambda L)) exp(-i pi X^2 / (lambda L)) int_0^b exp(-i pi rho^2 / (lambda L))
J0(2 pi rho X / (lambda L)) rho drho,
summed by Simpson's rule on 2001 radii, with J0 of _e3_10b. The intensity I / I_A = |E_disc|^2, I_A that of the open
wave, is found at the distances X = 0 to 4.25 mm from the axis in steps of 0.004 mm.

(a) The shadow face on, X and Y from -3 to 3 mm, painted as rings of grey (linear in I, gamma encoded, 24 steps,
white at 1.6), the rim of the disc a thin dashed white circle. (b) I / I_A against X from -3 to 3 mm, the rim
dashed at +-1.5 mm.

Asserted: at X = 0 the sum gives E_hole = 1 - exp(-i pi N_F) to 1e-9, so I(0) = 1 to 1e-6 (the spot is as bright as
the open wave); the first dark ring round the spot (the minimum, found by golden section) lies at 0.326 mm (the
caption's 0.33 mm), within 0.01 mm of 0.3827 lambda L / b = 0.332 mm, the zero of J0 of the far-axis approximation,
and falls to 0.013, nearly dark; the brightest fringe outside the rim reaches 1.36 at X = 2.49 mm.
"""

import math

import numpy as np

from _e3_07 import grey
from _e3_10b import W, j0, radial, simpson
from phb.figlib import figure, style
from phb.figlib import physics as ph

LAM, L, B = 650e-6, 2000.0, 1.5     # mm
LL = LAM * L
NF = B ** 2 / LL
assert round(NF, 2) == 1.73
_U, _WS = simpson(2001)
_RHO = B * _U


def e_hole(X):
    k = np.exp(-1j * math.pi * _RHO ** 2 / LL) * _RHO * B * _WS
    out = []
    for x in np.atleast_1d(np.asarray(X, float)):
        s = np.sum(k * j0(2 * math.pi * _RHO * x / LL))
        out.append(2j * math.pi / LL * np.exp(-1j * math.pi * x ** 2 / LL) * s)
    return np.array(out)


assert abs(complex(e_hole(0.0)[0]) - (1 - np.exp(-1j * math.pi * NF))) < 1e-9
RS = np.arange(0.0, 4.25 + 1e-9, 0.004)
I = np.abs(1 - e_hole(RS)) ** 2
assert abs(I[0] - 1) < 1e-6
_k = int(np.argmax((I[1:-1] < I[:-2]) & (I[1:-1] <= I[2:]))) + 1      # the first minimum
_lo, _hi = float(RS[_k - 1]), float(RS[_k + 1])
for _ in range(40):                                                   # golden section on the minimum
    _m1, _m2 = _hi - 0.618034 * (_hi - _lo), _lo + 0.618034 * (_hi - _lo)
    if abs(1 - e_hole(_m1)[0]) < abs(1 - e_hole(_m2)[0]):
        _hi = _m2
    else:
        _lo = _m1
Z1 = 0.5 * (_lo + _hi)
IMIN = float(abs(1 - e_hole(Z1)[0]) ** 2)
assert round(Z1, 3) == 0.326 and abs(Z1 - 0.3827 * LL / B) < 0.01 and round(IMIN, 3) == 0.013, (Z1, IMIN)
_out = RS > B
TOP, XTOP = float(I[_out].max()), float(RS[_out][np.argmax(I[_out])])
assert round(TOP, 2) == 1.36 and round(XTOP, 2) == 2.49, (TOP, XTOP)
WHITE = 1.6


def prof(r):
    v = float(np.interp(r, RS, I))
    return grey(round(24 * min(1.0, v / WHITE)) / 24)


ALT = ("Two panels. (a) The shadow of a round disc 3.0 millimetres across, seen face on from minus 3 to 3 "
       "millimetres both ways: a dark round shadow inside a dashed circle at the rim, with bright fringes round its "
       "edge outside and faint rings inside, and a small bright spot at its centre. (b) The irradiance relative to "
       "the open beam against the distance X from the axis, from minus 3 to 3 millimetres. Inside the rim, marked by "
       "dashed lines at minus 1.5 and 1.5, the curve is low except for a narrow peak at the centre that reaches 1, "
       "the spot, falling nearly to zero 0.33 millimetres from the axis. Outside the rim it rises in fringes to "
       "about 1.4.")


@figure("e3-10-poisson", size=(W(1.0), 2.6), panels=2, ratios=(1.0, 1.25), share=False, alt=ALT)
def poisson(a, b):
    k = 0.5
    radial(a, prof, 3.0, k, 3.0 * math.sqrt(2) + 0.01, lambda r: 0.004 if r < 3.0 else 0.008)
    a.circle((0.0, 0.0), B * k, color="white", width=style.CONSTR, dash="dashed")
    f = ph.Frame(a, (-3.0, 3.0), (-3.0, 3.0), box=(-1.5, -1.5, 1.5, 1.5))
    f.axes("X", "Y", "mm", "mm", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[-3, -2, -1, 0, 1, 2, 3], grid=False,
           over=0.12)
    a.caption = "face on"
    xs = np.concatenate([-RS[::-1], RS[1:]])
    ys = np.concatenate([I[::-1], I[1:]])
    keep = np.abs(xs) <= 3.0
    g = ph.Frame(b, (-3.0, 3.0), (0.0, 1.6), box=(0, 0, 3.4, 2.3))
    g.axes("X", r"I/I_\mathrm{A}", xunit="mm", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[0, 0.5, 1, 1.5], grid=False,
           over=0.12)
    for s in (-1, 1):
        b.segment(g(s * B, 0.0), g(s * B, 1.6), color="ink", width=style.CONSTR, dash="dashed")
        b.text(g(s * B, 1.6), "rim", pos="above", gap=2)
    g.curve((xs[keep], ys[keep]), color="accent", width=style.CURVE)
    b.text(g(0.0, 1.0), "spot", pos="above", gap=3)                     # over the peak, between the rims
    b.caption = "across the shadow"
