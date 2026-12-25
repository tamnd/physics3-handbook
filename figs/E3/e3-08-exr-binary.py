"""E3, Chapter 8, exr:coh-binary, fig:coh-exr-binary. The visibility of the fringes of Michelson's stellar
interferometer against the spacing d of its outer mirrors, as x = d alpha / lambda from 0 to 2.5, with u = pi x:
- a double star of two equal points alpha apart, along the line of the mirrors: V = |cos u|, zeros at x = 0.5 and
  1.5 (asserted), and back to 1 at x = 1 and 2;
- a uniform disc of angular diameter alpha (eq:coh-disc): V = |2 J1(u) / u|, first zero at x = 3.8317 / pi = 1.2197,
  which rounds to 1.22 (asserted), then a small second lobe, 0.132 at its top (asserted to 0.002).
J1 is computed from its integral J1(u) = (1/pi) int_0^pi cos(t - u sin t) dt by the trapezoid rule on 257 points,
checked against its series at u = 0.5.
The double star in the accent (solid), the disc in ink (dashed), with a legend above the curves; dots mark the
zeros, and 1.22 has a tick of its own.
"""

import math

import numpy as np

from _e3_07 import W
from phb.figlib import figure, style
from phb.figlib import physics as ph

XM = 2.5
_T = np.linspace(0.0, math.pi, 257)
_WT = np.full(_T.size, _T[1] - _T[0])
_WT[[0, -1]] *= 0.5


def j1(u):
    """The Bessel function J1 by its integral (see the docstring); u a number or an array."""
    u = np.atleast_1d(np.asarray(u, float))
    return (np.cos(_T[None, :] - u[:, None] * np.sin(_T)[None, :]) @ _WT) / math.pi


def v_double(x):
    return np.abs(np.cos(math.pi * np.asarray(x, float)))


def v_disc(x):
    u = math.pi * np.atleast_1d(np.asarray(x, float))
    out = np.ones_like(u)
    nz = u != 0
    out[nz] = 2 * j1(u[nz]) / u[nz]
    return np.abs(out)


def _zero(f, lo, hi):
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if f(lo) * f(mid) > 0 else (lo, mid)
    return 0.5 * (lo + hi)


_u = 0.5
assert abs(float(j1(_u)[0]) - (_u / 2 - _u ** 3 / 16 + _u ** 5 / 384 - _u ** 7 / 18432)) < 1e-8
X_DISC = _zero(lambda u: float(j1(u)[0]), 3.0, 4.5) / math.pi
assert round(X_DISC, 2) == 1.22
assert all(float(v_double(z)) < 1e-12 for z in (0.5, 1.5))
_xs = np.linspace(1.3, 2.2, 901)
assert abs(float(v_disc(_xs).max()) - 0.132) < 0.002

ALT = ("A graph of the visibility of the fringes, from 0 to 1, against d alpha over lambda, from 0 to 2.5. A solid "
       "curve for a double star of two equal points alpha apart starts at 1, falls to zero at 0.5, rises back to 1 "
       "at 1, falls to zero again at 1.5 and returns to 1 at 2: the fringes vanish and return. A dashed curve for a "
       "uniform disc of angular diameter alpha starts at 1, falls to zero at 1.22 and then stays below about 0.13 in "
       "a small second lobe. Dots mark the zeros at 0.5, 1.22 and 1.5.")


@figure("e3-08-exr-binary", size=(W(0.75), 2.0), alt=ALT)
def exr_binary(c):
    f = ph.Frame(c, (0, XM), (0, 1), box=(0, 0, 3.3, 1.6))
    f.axes(r"d\alpha/\lambda", r"\mathcal{V}", xticks=[0, 0.5, 1, 1.22, 1.5, 2, 2.5],
           yticks=[0, 0.5, 1], grid=False)
    x = np.linspace(0, XM, 1001)
    f.curve((x, v_double(x)), color="accent", width=style.CURVE)
    f.curve((x, v_disc(x)), color="ink", width=style.CURVE, dash="dashed")
    for z in (0.5, 1.5):
        f.point(z, 0.0, color="accent", r=2.2)
    f.point(X_DISC, 0.0, color="ink", r=2.2)
    for x0, col, dash, name in ((0.3, "accent", "solid", "double star"), (1.4, "ink", "dashed", "uniform disc")):
        c.segment(f(x0, 1.22), f(x0 + 0.25, 1.22), color=col, width=style.CURVE, dash=dash)
        c.text(f(x0 + 0.25, 1.22), name, pos="right", gap=3)
