"""F2, Chapter 6, fig:prp-surface. The model g = 4 pi^2 L / T^2 of the pendulum (ex:prp-pendulum, _f2_06) and its
tangent plane.

(a) Contour lines of g = 6, 8, 10, 12 and 14 m/s^2 over L from 0.2 to 1.4 m and T from 1.0 to 2.6 s, far wider than
u(L) = 2 mm and u(T) = 2 ms: the curves T = 2 pi sqrt(L/g) fan out. A dot marks the estimates L = 0.800 m and
T = 1.794 s. (b) The patch of +-3 standard uncertainties about the dot, with the contours of g (solid) and of its
tangent plane g + c_L (L - L0) + c_T (T - T0) (dashed) at 9.73 to 9.89 m/s^2 in steps of 0.04. The asserts check
that the two sets of contours differ by far less than a step inside the patch.
"""

import math

import numpy as np

from _f2_06 import C_L, C_T, G, L, PI, T, U_L, U_T

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

WIDE_L, WIDE_T, WIDE_G = (0.2, 1.4), (1.0, 2.6), (6, 8, 10, 12, 14)
ZL, ZT = (L - 3 * U_L, L + 3 * U_L), (T - 3 * U_T, T + 3 * U_T)
ZG = (9.73, 9.77, 9.81, 9.85, 9.89)


def g_of(x, t):
    return 4 * PI ** 2 * x / t ** 2


def g_lin(x, t):
    return G + C_L * (x - L) + C_T * (t - T)


_grid = [(x, t) for x in np.linspace(*ZL, 25) for t in np.linspace(*ZT, 25)]
assert max(abs(g_of(x, t) - g_lin(x, t)) for x, t in _grid) < 0.05 * (ZG[1] - ZG[0])
_gs = [g_of(x, t) for x, t in _grid]
assert min(_gs) < ZG[0] and max(_gs) > ZG[-1]
assert f"{L:.3f}" == "0.800" and f"{T:.3f}" == "1.794"

ALT = ("Two contour maps with L in metres across and T in seconds up. (a) L from 0.2 to 1.4 and T from 1.0 to 2.6: "
       "five curved contour lines labelled 6, 8, 10, 12 and 14 metres per second squared rise from the lower left "
       "and spread apart toward the upper right; a dot marks L = 0.800, T = 1.794. (b) A small patch, L from 0.794 "
       "to 0.806 and T from 1.788 to 1.800, around the same dot: five straight, parallel solid lines labelled 9.73 "
       "to 9.89, each with a dashed line lying on it.")


def trace(f, fn, xr, yr, n=300):
    """The points (x, fn(x)) that fall inside the frame."""
    xs = np.linspace(*xr, n)
    ys = np.array([fn(x) for x in xs])
    keep = (ys >= yr[0]) & (ys <= yr[1])
    return f.pts(xs[keep], ys[keep]), xs[keep][-1], ys[keep][-1]


@figure("f2-06-surface", size=(FULL, 2.45), panels=2, share=False, alt=ALT)
def surface(a, b):
    f = ph.Frame(a, WIDE_L, WIDE_T, box=(0, 0, 2.0, 1.8))
    f.axes("L", "T", "m", "s", xticks=(0.2, 0.6, 1.0, 1.4), yticks=(1.0, 1.8, 2.6), grid=False, over=0.12)
    for g in WIDE_G:
        pts, xe, te = trace(f, lambda x, g=g: 2 * PI * math.sqrt(x / g), WIDE_L, WIDE_T)
        a.path(pts, color="accent", width=style.VECTOR)
        a.label(pts[-1], f"{g}", pos="right" if xe > WIDE_L[1] - 1e-9 else "above", gap=2, size="footnotesize",
                tick=True)
    a.point(f(L, T), color="ink")
    a.label(f(WIDE_L[0], WIDE_T[1]) + (0.12, 0), r"g\;(\mathrm{m/s^2})", pos="below right", gap=0)
    a.caption = "a wide range"

    f = ph.Frame(b, ZL, ZT, box=(0, 0, 1.8, 1.8))
    f.axes("L", "T", "m", "s", xticks=(ZL[0], L, ZL[1]), xticklabels=[f"{v:.3f}" for v in (ZL[0], L, ZL[1])],
           yticks=(ZT[0], T, ZT[1]), yticklabels=[f"{v:.3f}" for v in (ZT[0], T, ZT[1])], grid=False, over=0.12)
    for g in ZG:
        pts, xe, te = trace(f, lambda x, g=g: 2 * PI * math.sqrt(x / g), ZL, ZT)
        b.path(pts, color="accent", width=style.CURVE)
        lin, _, _ = trace(f, lambda x, g=g: T + (g - G - C_L * (x - L)) / C_T, ZL, ZT)
        b.path(lin, color="ink", width=style.CTRL, dash="dashed")
        b.label(pts[-1], f"{g:.2f}", pos="right" if xe > ZL[1] - 1e-9 else "above", gap=2, size="footnotesize",
                tick=True)
    b.point(f(L, T), color="ink")
    b.caption = "three standard uncertainties each way"
