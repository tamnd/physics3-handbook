"""F2, Chapter 6, fig:prp-tangent. The rule of one input, u(y) = |f'(x)| u(x), as a tangent line, for y = x^2.

Two panels at one scale, each 1 wide in x and 3 high in y, so that the slopes compare. (a) At x = 1 with u(x) =
0.25: a shaded band of x from the axis up to the tangent (dashed), and a shaded band of y from the tangent across to
the axis, y = 1 with u(y) = 0.5. (b) The same band of x at x = 2.5 gives y = 6.25 with u(y) = 1.25. At both ends of
the band the curve lies above the tangent by u^2(x) = 0.0625, marked at the right end; that is 12.5 percent of u(y) in
(a) and 5 percent in (b). The asserts check the printed numbers.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

UX = 0.25
# x, y, u(y), x range, y range, x ticks, y ticks, the gap as a percentage of u(y)
CASES = ((1.0, "1", "0.5", (0.5, 1.5), (0.0, 3.0), (0.5, 1, 1.5), (0, 1, 2, 3), "12.5"),
         (2.5, "6.25", "1.25", (2.0, 3.0), (4.75, 7.75), (2, 2.5, 3), (5, 6, 7), "5"))
GAP = UX ** 2

for _x, _y, _u, _xr, _yr, _xt, _yt, _pc in CASES:
    assert f"{_x * _x:g}" == _y and f"{2 * _x * UX:g}" == _u and _xr[1] - _xr[0] == 1 and _yr[1] - _yr[0] == 3
    for _s in (-1, 1):       # the curve leaves the tangent by u^2 at both ends of the band
        assert abs((_x + _s * UX) ** 2 - (_x * _x + 2 * _x * _s * UX) - GAP) < 1e-12
    assert f"{100 * GAP / (2 * _x * UX):g}" == _pc
assert f"{GAP:g}" == "0.0625"

ALT = ("Two graphs at the same scale of the curve y = x squared, each with a dashed tangent line at one point. "
       "(a) x from 0.5 to 1.5: at x = 1 a grey band of x from 0.75 to 1.25 rises from the horizontal axis to the "
       "tangent, and a shaded band of y from 0.5 to 1.5 runs from the tangent across to the vertical axis. Below: "
       "x = 1, u(x) = 0.25; y = 1, u(y) = 0.5. (b) x from 2 to 3: at x = 2.5 the band of x from 2.25 to 2.75 meets "
       "a steeper tangent and gives a wider band of y, from 5 to 7.5. Below: x = 2.5, u(x) = 0.25; y = 6.25, u(y) = "
       "1.25. In both panels the curve lies a little above the tangent at the two ends of the band; the gap at the "
       "right end is labelled u squared of x.")


def tangent_band(c, f, x0, y0, m, u, xr, yr):
    """The tangent at (x0, y0) of slope m, the band of x from the axis up to it, and the band of y across to the
    axis."""
    xs = np.linspace(*xr, 400)
    ys = y0 + m * (xs - x0)
    keep = (ys >= yr[0]) & (ys <= yr[1])
    c.segment(f(xs[keep][0], ys[keep][0]), f(xs[keep][-1], ys[keep][-1]), color="ink", width=style.VECTOR,
              dash="dashed")
    lo, hi = (x0 - u, y0 - m * u), (x0 + u, y0 + m * u)
    c.region([f(x0 - u, yr[0]), f(x0 + u, yr[0]), f(*hi), f(*lo)], color="muted", k=0.7)
    c.region([f(xr[0], lo[1]), f(*lo), f(*hi), f(xr[0], hi[1])], color="accent", k=0.7)


@figure("f2-06-tangent", size=(FULL, 2.7), panels=2, share=False, alt=ALT)
def tangent(a, b):
    for c, (x0, ys, us, xr, yr, xt, yt, _), cap in zip((a, b), CASES, ("a shallow slope", "a steeper slope")):
        f = ph.Frame(c, xr, yr, box=(0, 0, 2.0, 1.8))
        f.axes("x", "y", "", "", xticks=xt, yticks=yt, grid=False, over=0.12)
        tangent_band(c, f, x0, x0 * x0, 2 * x0, UX, xr, yr)
        lo = max(xr[0], yr[0] ** 0.5)
        hi = min(xr[1], yr[1] ** 0.5)
        f.curve(lambda x: x * x, lo, hi, color="accent", width=style.VECTOR)
        c.point(f(x0, x0 * x0), color="ink")
        xe = x0 + UX
        tip = f(xe + 0.1, xe * xe - GAP / 2 - 0.5)       # below the tangent, right of the band
        c.segment(f(xe, xe * xe - GAP / 2), tip, color="ink", width=style.CTRL)
        c.label(tip, r"u^2(x)", pos="below right", gap=1)
        mid = (xr[0] + xr[1]) / 2
        c.label(f(mid, yr[0]) + (0, -0.42), rf"x = {x0:g},\ u(x) = {UX:g}", pos="below", gap=0)
        c.label(f(mid, yr[0]) + (0, -0.8), rf"y = {ys},\ u(y) = {us}", pos="below", gap=0)
        c.caption = cap
