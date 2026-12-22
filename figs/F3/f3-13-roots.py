"""F3, Chapter 13, fig:sod-roots. The roots of the characteristic equation as the damping grows, and the motions.

(a) The roots of s^2 + 2 gamma s + omega0^2 = 0 with omega0 = 1 1/s in the complex plane. For gamma from 0 to 1 the
pair -gamma +- i sqrt(1 - gamma^2) runs along the unit circle from +-i to -1 (accent, solid); for gamma from 1 to 2
the two real roots -gamma +- sqrt(gamma^2 - 1) run from -1 to -0.268 and to -3.732 (accent, dashed). Dots: the roots
for gamma = 0.25 (-0.25 +- 0.968 i), 1 (-1, double) and 1.5 (-0.382 and -2.618), all asserted. (b) The solutions
with x(0) = 1 and x'(0) = 0 for the same three values: gamma = 0.25 (solid), 1 (dashed) and 1.5 (dotted), from 0 to
12 s. Each is checked against the differential equation by finite differences.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

GAMMAS = [0.25, 1.0, 1.5]
DASH = ["solid", "dashed", "dotted"]


def roots(g: float):
    d = g * g - 1
    if d < 0:
        return complex(-g, math.sqrt(-d)), complex(-g, -math.sqrt(-d))
    return complex(-g + math.sqrt(d), 0), complex(-g - math.sqrt(d), 0)


def motion(g: float):
    if g < 1:
        wd = math.sqrt(1 - g * g)
        return lambda t: math.exp(-g * t) * (math.cos(wd * t) + g / wd * math.sin(wd * t))
    if g == 1:
        return lambda t: (1 + t) * math.exp(-t)
    s1, s2 = (r.real for r in roots(g))
    return lambda t: (s2 * math.exp(s1 * t) - s1 * math.exp(s2 * t)) / (s2 - s1)


assert [round(roots(0.25)[0].imag, 3), round(roots(1.5)[0].real, 3), round(roots(1.5)[1].real, 3)] == \
    [0.968, -0.382, -2.618]
assert round(roots(2.0)[0].real, 3) == -0.268 and round(roots(2.0)[1].real, 3) == -3.732
for _g in GAMMAS:
    _x, _h = motion(_g), 1e-4
    assert abs(_x(0) - 1) < 1e-12 and abs(_x(_h) - _x(-_h)) / (2 * _h) < 1e-6
    for _t in (0.7, 3.1):
        _acc = (_x(_t + _h) - 2 * _x(_t) + _x(_t - _h)) / _h ** 2
        _vel = (_x(_t + _h) - _x(_t - _h)) / (2 * _h)
        assert abs(_acc + 2 * _g * _vel + _x(_t)) < 1e-5

ALT = ("(a) The complex plane with the real part of the root across and the imaginary part up. Two arcs of the unit "
       "circle run from plus i and minus i down to minus 1 on the real axis, where they meet; from there two dashed "
       "segments run along the real axis, one right toward minus 0.27 and one left toward minus 3.7. Dots mark a "
       "pair on the arcs near minus 0.25 plus and minus 0.97 i, one dot at minus 1, and a pair on the real axis at "
       "minus 0.38 and minus 2.6. (b) Three motions from 1 at rest against the time from 0 to 12 seconds: a solid "
       "curve that swings past zero several times inside a falling envelope, a dashed curve that falls to zero "
       "without crossing it, and a dotted curve that falls more slowly, also without crossing.")


@figure("f3-13-roots", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def roots_fig(a, b):
    f = ph.Frame(a, (-4, 0.6), (-1.3, 1.3), box=(0, 0, 2.3, 1.3))
    f.axes("\\mathrm{Re}\\,s", "\\mathrm{Im}\\,s", "", "", xticks=[-4, -3, -2, -1], yticks=[-1, 1],
           grid=False, xat=0, yat=0, over=0.15)
    n = 120
    for sgn in (1, -1):
        pts = [f(-math.sin(k * math.pi / (2 * n)), sgn * math.cos(k * math.pi / (2 * n))) for k in range(n + 1)]
        a.path(pts, color="accent", width=style.CURVE)
    r1, r2 = roots(2.0)
    a.segment(f(-1, 0), f(r1.real, 0), color="accent", width=style.CURVE, dash="dashed")
    a.segment(f(-1, 0), f(r2.real, 0), color="accent", width=style.CURVE, dash="dashed")
    for g in GAMMAS:
        for r in roots(g):
            f.point(r.real, r.imag, r=2.1, color="ink")
    a.caption = "roots"

    g_ = ph.Frame(b, (0, 12), (-0.6, 1.05), box=(0, 0, 2.3, 1.3))
    g_.axes("t", "x", "s", "", xticks=[0, 4, 8, 12], yticks=[-0.5, 0, 0.5, 1], grid=False)
    b.segment(g_(0, 0), g_(12, 0), color="muted", width=style.CONSTR)
    for g, d in zip(GAMMAS, DASH):
        g_.curve(motion(g), 0, 12, color="accent", dash=d, n=400)
    b.caption = "motions"
