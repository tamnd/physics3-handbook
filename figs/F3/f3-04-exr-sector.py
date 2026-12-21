"""F3, Chapter 4, fig:mul-exr-sector. The centre of mass of a sector of a disc (exr:mul-sector).

(a) A uniform sector of radius R between the angles -alpha and alpha about the x axis, drawn for alpha = 60 degrees
(grey), with its centre of mass on the axis (accent dot) at x_cm = 2R sin(alpha)/(3 alpha) = 0.551R; the integral of
r cos(phi) r dr dphi over the area alpha R^2 is computed by quadrature and agrees (asserted). (b) x_cm/R =
2 sin(alpha)/(3 alpha) against alpha from 0 to pi in rad (solid, accent): it starts at 2/3 = 0.667 as alpha -> 0 (open
circle, alpha = 0 is excluded), passes 4/(3 pi) = 0.424 at pi/2 (the half disc, dot) and reaches 0 at pi (the whole
disc). An eighth of a pizza of radius 15 cm, alpha = pi/8, has its centre of mass 9.74 cm from the tip (asserted, not
drawn).
"""

import math

import numpy as np
from phb.figlib import figure, style, tint
from phb.figlib import physics as ph


def xcm(a):
    return 2 * np.sin(a) / (3 * a)


XG, WG = np.polynomial.legendre.leggauss(48)    # Gauss-Legendre nodes and weights on [-1, 1]


def quad(f, a, b):
    """The integral of f from a to b by Gauss-Legendre quadrature of 48 points."""
    x = (a + b) / 2 + (b - a) / 2 * XG
    return (b - a) / 2 * float(np.dot(WG, [f(t) for t in x]))


def dbl(f, a, b, lo, hi):
    """The integral of f(y, x) for y from lo(x) to hi(x) and x from a to b."""
    return quad(lambda x: quad(lambda y: f(y, x), lo(x), hi(x)), a, b)


AL = math.radians(60)
NUM = dbl(lambda r, p: r * math.cos(p) * r, -AL, AL, lambda p: 0.0, lambda p: 1.0)
assert abs(NUM / AL - xcm(AL)) < 1e-10 and round(xcm(AL), 3) == 0.551
assert round(2 / 3, 3) == 0.667 and abs(xcm(1e-8) - 2 / 3) < 1e-12
assert abs(xcm(math.pi / 2) - 4 / (3 * math.pi)) < 1e-15 and round(4 / (3 * math.pi), 3) == 0.424
assert abs(xcm(math.pi)) < 1e-15 and round(15 * xcm(math.pi / 8), 2) == 9.74

ALT = ("(a) A grey sector of a disc of radius R, with its tip at the left and symmetric about the horizontal x axis, "
       "opening by the angle alpha on each side of the axis, here 60 degrees. An accent dot on the axis marks the "
       "centre of mass, a little more than half way from the tip to the arc. (b) The distance of the centre of mass "
       "from the tip, in units of R, against alpha from 0 to pi radians. The curve starts at two thirds, at an open "
       "circle since alpha = 0 is excluded, falls slowly at first and then faster, passes 0.424 at pi over 2, a dot "
       "labelled half disc, and reaches 0 at pi, labelled whole disc.")


@figure("f3-04-exr-sector", size=(3.7, 1.9), panels=2, ratios=(0.85, 1.5), share=False, alt=ALT)
def sector(a, b):
    t = np.linspace(-AL, AL, 121)
    a.polygon(np.vstack([[(0, 0)], np.stack([np.cos(t), np.sin(t)], axis=1)]), fill=tint("ink", 0.78),
              width=style.VECTOR)
    a.segment((-0.15, 0), (1.25, 0), color="muted", width=style.CONSTR, dash="dashed")
    a.label((1.25, 0), "x", pos="right", gap=2)
    a.angle((0, 0), (1, 0), (math.cos(AL), math.sin(AL)), label="\\alpha", r=13)
    a.label((0.5 * math.cos(AL), 0.5 * math.sin(AL)), "R", pos="above left", gap=2)
    a.point((xcm(AL), 0), color="accent", r=2.2)
    a.caption = "the sector"

    f = ph.Frame(b, (0, math.pi), (0, 0.72), box=(0, 0, 3.0, 1.9))
    f.axes("\\alpha", "x_\\mathrm{cm}/R", "rad", xticks=[0, math.pi / 4, math.pi / 2, 3 * math.pi / 4, math.pi],
           xticklabels=["0", "\\pi/4", "\\pi/2", "3\\pi/4", "\\pi"], yticks=[0, 0.2, 0.4, 0.6], over=(0.3, 0.2))
    f.curve(lambda x: xcm(x), 1e-6, math.pi, color="accent", width=style.CURVE)
    f.point(0, 2 / 3, hollow=True, r=2.0)
    b.label(f(0, 2 / 3), "\\tfrac23", pos="below right", gap=3)
    f.point(math.pi / 2, xcm(math.pi / 2), r=2.0)
    b.text(f(math.pi / 2, xcm(math.pi / 2)), "half disc", pos="above right", gap=2)
    f.point(math.pi, 0, r=2.0)
    b.construction(f(3.08, 0.03), f(2.95, 0.24))
    b.text(f(2.95, 0.24), "whole disc", pos="above", gap=1)
    b.caption = "the centre of mass"
