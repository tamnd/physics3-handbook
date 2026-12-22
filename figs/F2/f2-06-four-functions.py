"""F2, Chapter 6, fig:prp-four-functions. The same band of input, u(x) = 0.25, through four functions.

Each panel draws the curve, its tangent at a point (dashed), the band of x from the axis up to the tangent, and the
band of y that the tangent makes of it, across to the vertical axis. (a) y = x^2 at x = 2. (b) y = sqrt(x) at x = 2.
(c) y = 1/x at x = 2 and at x = 0.5: within the band at 0.5 the curve bends away from the tangent. (d) y = sin x (x in
radians, ticks in degrees) at 30 and 90 degrees: at 90 degrees the tangent is flat and the band of y has zero width.
The asserts check those claims.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

UX = 0.25
R = math.pi / 180

# function, derivative, points, x range, y range, x ticks, x tick labels, y ticks, curve label, caption, where the
# curve label goes
PANELS = (
    (lambda x: x * x, lambda x: 2 * x, (2.0,), (0, 3), (0, 9), (0, 1, 2, 3), None, (0, 4, 8), r"y = x^2",
     "a square", "left"),
    (math.sqrt, lambda x: 0.5 / math.sqrt(x), (2.0,), (0, 3), (0, 2), (0, 1, 2, 3), None, (0, 1, 2),
     r"y = \sqrt{x}", "a square root", "left"),
    (lambda x: 1 / x, lambda x: -1 / x ** 2, (2.0, 0.5), (0, 3), (0, 4.5), (0, 1, 2, 3), None, (0, 2, 4),
     r"y = 1/x", "a reciprocal", "right"),
    (math.sin, math.cos, (30 * R, 90 * R), (0, math.pi), (0, 1.35), (0, 30 * R, 90 * R, math.pi),
     ("0", r"30^\circ", r"90^\circ", r"180^\circ"), (0, 0.5, 1), r"y = \sin x", "a sine", "right"),
)

# (c): at the low edge of the band the curve leaves the tangent by about u(y) at x = 0.5, by under a fifth of u(y)
# at x = 2
_uy = {x: UX / x ** 2 for x in (0.5, 2.0)}
_gap = {x: 1 / (x - UX) - (1 / x + _uy[x]) for x in (0.5, 2.0)}
assert _gap[0.5] > 0.9 * _uy[0.5] and _gap[2.0] < 0.2 * _uy[2.0]
# (d): the slope at 90 degrees is zero
assert abs(math.cos(90 * R)) < 1e-12

ALT = ("Four graphs, each with a curve, a dashed tangent at a marked point, a grey band of x rising from the "
       "horizontal axis to the tangent, and a shaded band of y running from the tangent to the vertical axis; the "
       "band of x has the same width in every panel. (a) y = x squared at x = 2: a wide band of y. (b) y = square "
       "root of x at x = 2: a narrow band of y. (c) y = 1 over x at x = 2, with a thin band of y, and at x = 0.5, "
       "with a wide band of y; there the curve rises well above the tangent at the left edge of the band. "
       "(d) y = sine x from 0 to 180 degrees, at 30 degrees with a band of y, and at 90 degrees, where the tangent "
       "is flat and a single line runs across to the vertical axis.")


def tangent_band(c, f, x0, y0, m, u, xr, yr):
    xs = np.linspace(max(xr[0], x0 - 0.9), min(xr[1], x0 + 0.9), 200)
    ys = y0 + m * (xs - x0)
    keep = (ys >= yr[0]) & (ys <= yr[1])
    c.segment(f(xs[keep][0], ys[keep][0]), f(xs[keep][-1], ys[keep][-1]), color="ink", width=style.VECTOR,
              dash="dashed")
    c.region([f(x0 - u, yr[0]), f(x0 + u, yr[0]), f(x0 + u, y0 + m * u), f(x0 - u, y0 - m * u)], color="muted",
             k=0.7)
    lo, hi = sorted(((x0 - u, y0 - m * u), (x0 + u, y0 + m * u)), key=lambda p: p[1])
    if hi[1] - lo[1] > 1e-12:
        c.region([f(xr[0], lo[1]), f(*lo), f(*hi), f(xr[0], hi[1])], color="accent", k=0.7)
    else:
        c.segment(f(xr[0], y0), f(x0 - u, y0), color="accent", width=style.VECTOR)


@figure("f2-06-four-functions", size=(FULL, 3.4), panels=4, cols=2, share=False, alt=ALT)
def four_functions(*cs):
    for c, (fn, dfn, pts, xr, yr, xt, xl, yt, lab, cap, side) in zip(cs, PANELS):
        f = ph.Frame(c, xr, yr, box=(0, 0, 2.0, 1.05))
        f.axes("x", "y", "", "", xticks=xt, xticklabels=xl, yticks=yt, grid=False, over=0.1)
        for x0 in pts:
            tangent_band(c, f, x0, fn(x0), dfn(x0), UX, xr, yr)
        lo = xr[0] + 1e-3
        while fn(lo) > yr[1]:
            lo += 1e-3
        f.curve(fn, lo, xr[1], color="accent", width=style.CURVE)
        for x0 in pts:
            c.point(f(x0, fn(x0)), color="ink")
        if side == "left":
            c.label(f(xr[0], yr[1]) + (0.15, 0), lab, pos="below right", gap=0)
        else:
            c.label(f(xr[1], yr[1]), lab, pos="below left", gap=0)
        c.caption = cap
