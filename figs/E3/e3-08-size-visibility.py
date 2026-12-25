"""E3, Chapter 8, fig:coh-size-visibility. The visibility of the fringes of two pinholes against x = d theta_s / lambda,
from 0 to 3, with u = pi x:
- a strip source of even brightness and angular width theta_s (eq:coh-strip): V = |sin u / u|, zeros at x = 1, 2, 3;
- a round source of even brightness and angular diameter theta_s (eq:coh-disc): V = |2 J1(u) / u|, first zero at
  u = 3.8317 (the first zero of J1), x = 1.2197, which rounds to 1.22 (asserted).
J1 is computed here from its integral J1(u) = (1/pi) int_0^pi cos(t - u sin t) dt by the trapezoid rule on 257
points (exact to rounding for these u, since the integrand is smooth and periodic); it is checked against the series
u/2 - u^3/16 + u^5/384 - u^7/18432 at u = 0.5 and against the visibility 2 J1(u)/u = 0.91 at u = 0.857 of
ex:coh-sun-width.
The strip in the accent (solid), the disc in ink (dashed); the first zeros are marked by dots at 1 and 1.22, and
1.22 has a tick of its own.
"""

import math

import numpy as np

from _e3_07 import W
from phb.figlib import figure, style
from phb.figlib import physics as ph

XM = 3.0
_T = np.linspace(0.0, math.pi, 257)
_WT = np.full(_T.size, _T[1] - _T[0])
_WT[[0, -1]] *= 0.5


def j1(u):
    """The Bessel function J1 by its integral (see the docstring); u a number or an array."""
    u = np.atleast_1d(np.asarray(u, float))
    return (np.cos(_T[None, :] - u[:, None] * np.sin(_T)[None, :]) @ _WT) / math.pi


def v_strip(x):
    return np.abs(np.sinc(np.asarray(x, float)))          # numpy sinc is sin(pi x)/(pi x)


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
assert round(float(2 * j1(0.857)[0] / 0.857), 2) == 0.91
U0 = _zero(lambda u: float(j1(u)[0]), 3.0, 4.5)
X_DISC = U0 / math.pi
assert abs(U0 - 3.8317) < 1e-4 and round(X_DISC, 2) == 1.22
assert float(v_strip(1.0)) < 1e-15

ALT = ("A graph of the visibility of the fringes of two pinholes, from 0 to 1, against d theta s over lambda, from 0 "
       "to 3. A solid curve for a strip source starts at 1, falls to zero at 1, rises to a small lobe of about 0.22, "
       "falls to zero again at 2 and to a smaller lobe before 3. A dashed curve for a uniform round source of angular "
       "diameter theta s starts at 1, falls a little more slowly, reaches zero at 1.22 and then rises to a small lobe "
       "of about 0.13. Dots mark the first zeros at 1 and 1.22.")


@figure("e3-08-size-visibility", size=(W(1.0), 2.0), alt=ALT)
def size_visibility(c):
    f = ph.Frame(c, (0, XM), (0, 1), box=(0, 0, 4.6, 1.6))
    f.axes(r"d\theta_\mathrm{s}/\lambda", r"\mathcal{V}", xticks=[0, 1, 1.22, 2, 3],
           yticks=[0, 0.5, 1], grid=False)
    x = np.linspace(0, XM, 901)
    f.curve((x, v_strip(x)), color="accent", width=style.CURVE)
    f.curve((x, v_disc(x)), color="ink", width=style.CURVE, dash="dashed")
    f.point(1.0, 0.0, color="accent", r=2.2)
    f.point(X_DISC, 0.0, color="ink", r=2.2)
    c.text(f(0.7, float(v_strip(0.7))), "strip source", pos="below left", color="accent", gap=3)
    c.text(f(0.75, float(v_disc(0.75)[0])), "uniform disc", pos="above right", gap=3)
