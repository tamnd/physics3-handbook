"""A1, Chapter 13, fig:exo-microlens. A microlensing light curve: the magnification of a far star as a red dwarf with
a planet passes in front of it, for a lens like OGLE-2005-BLG-390 (beaulieu2006), with an inset that magnifies the
spike of the planet.

The lens (binary_magnification of _a1_13.py, and rays below): the Einstein time t_E = 11.03 d, the closest
approach u0 = 0.359, the ratio of the masses q = 7.6e-5, the distance of the planet from the star s = 1.610 and
the radius of the source rho = 0.0257, all in Einstein radii (the fit of beaulieu2006, Table 1). The source moves
on a straight line that passes u0 from the centre of mass at t = 0 and crosses the planetary caustic, on the side
of the planet at s - 1/s from the star, at t_c = t_E sqrt((s - 1/s)^2 - u0^2). Within 1.2 days of t_c the curve
is that of a source disk of radius rho, found by inverse ray shooting; elsewhere that of a point source and a single
lens, which differs from the binary lens by less than 0.5 percent there.

Numbers checked below: the peak 2.92 at t = 0; t_c = 10.16 d; the spike reaches 1.56 against 1.36 for the star
with no planet, about 15 percent more, and lasts under a day.
"""

import math

import numpy as np
from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

import _a1_13 as s

TE, U0, Q, S, RHO = 11.03, 0.359, 7.6e-5, 1.610, 0.0257
M2 = Q / (1 + Q)
XC = -S * M2 + (S - 1 / S)
TAUC = math.sqrt(XC * XC - U0 * U0)
ALPHA = -math.atan2(U0, TAUC)
TC = TE * TAUC
assert abs(TC - 10.16) < 0.005, TC


def zeta(t):
    tau = np.asarray(t, float) / TE
    return (tau * math.cos(ALPHA) - U0 * math.sin(ALPHA)) + 1j * (tau * math.sin(ALPHA) + U0 * math.cos(ALPHA))


def single(t):
    return s.single_magnification(np.abs(zeta(t)))


M1 = 1 / (1 + Q)
Z1, Z2 = -S * M2, S * M1
H = 0.0004
BOXES = ((1.61, 0.35), (-0.62, 0.25))


def rays(path):
    """The magnification of a uniform source disk of radius RHO at each point of path, by inverse ray shooting:
    rays on a square grid of spacing H in the lens plane, over the two boxes that hold every image of a source near
    the planetary caustic, are mapped back to the source plane; the rays that land within RHO of a point, divided
    by the rays that would land there with no lens, are the magnification."""
    lo, hi = path.real.min() - 2 * RHO, path.real.max() + 2 * RHO
    ylo, yhi = path.imag.min() - 2 * RHO, path.imag.max() + 2 * RHO
    hits = []
    for cx, w in BOXES:
        y = np.arange(-w, w, H)
        for x in np.arange(cx - w, cx + w, H):
            zc = np.conj(x + 1j * y)
            src = x + 1j * y - M1 / (zc - Z1) - M2 / (zc - Z2)
            hits.append(src[(src.real > lo) & (src.real < hi) & (src.imag > ylo) & (src.imag < yhi)])
    src = np.concatenate(hits)
    unit = math.pi * RHO * RHO / (H * H)
    return np.array([np.count_nonzero(np.abs(src - p) < RHO) for p in path]) / unit


TI = np.linspace(TC - 1.2, TC + 1.2, 241)
AI = rays(zeta(TI))
assert np.abs(np.diff(AI, 2)).max() < 0.02
EDGE = TI[[0, -1]]
assert np.all(np.abs(s.binary_magnification(zeta(EDGE), S, Q) / single(EDGE) - 1) < 0.005)
assert np.all(np.abs(AI[[0, -1]] / single(EDGE) - 1) < 0.005), (AI[[0, -1]], single(EDGE))
T = np.linspace(-20, 20, 801)
NEAR = np.abs(T - TC) < 1.2
A = single(T)
A[NEAR] = np.interp(T[NEAR], TI, AI)
assert abs(A.max() - 2.92) < 0.005 and abs(T[np.argmax(A)]) < 0.06
SPIKE = float(AI.max())
BASE = float(single(TI[np.argmax(AI)]))
assert 1.5 < SPIKE < 1.65 and abs(BASE - 1.355) < 0.005, (SPIKE, BASE)
HIGH = TI[AI > single(TI) * 1.05]
assert 0.5 < HIGH[-1] - HIGH[0] < 1.5, HIGH

ALT = ("A graph of the magnification of a far star, from 1 to 3, against time from minus 20 to 20 days. A smooth, "
       "symmetric bump rises from 1 to a peak of 2.9 at day 0 and falls back. Near day 10, on the falling side, a "
       "narrow spike less than a day wide rises from 1.36 to 1.56. An inset at the upper right magnifies the "
       "spike, over two days, with a dashed line for the curve of a star with no planet.")


@figure("a1-13-microlens", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def microlens(c):
    f = ph.Frame(c, (-20.0, 20.0), (1.0, 3.1), box=(0, 0, 7.6, 3.6))
    f.axes("t", "A", "d", "", xticks=[-20, -10, 0, 10, 20], yticks=[1.0, 1.5, 2.0, 2.5, 3.0],
           yticklabels=["1.0", "1.5", "2.0", "2.5", "3.0"], grid=True)
    f.curve((T, A), color="accent", width=style.CURVE)
    lo, hi = TI[0], TI[-1]
    c.path([f(lo, 1.25), f(hi, 1.25), f(hi, 1.65), f(lo, 1.65)], color="ink", width=style.CONSTR, closed=True)
    g = ph.Frame(c, (lo, hi), (1.25, 1.65), box=(5.0, 2.0, 7.4, 3.5))
    c.path([g(lo, 1.25), g(hi, 1.25), g(hi, 1.65), g(lo, 1.65)], color="ink", width=style.AXIS, closed=True)
    g.curve((TI, single(TI)), color="ink", width=style.CTRL, dash="dashed")
    g.curve((TI, AI), color="accent", width=style.CURVE)
