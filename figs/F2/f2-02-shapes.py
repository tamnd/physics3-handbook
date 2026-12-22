"""F2, Chapter 2, fig:ins-shapes. Four densities with the same half-width a, drawn at one scale with a = 1.

Rectangular (u = a/sqrt(3) = 0.577a), triangular (u = a/sqrt(6) = 0.408a), U-shaped (u = a/sqrt(2) = 0.707a, the
curve cut off at the top of the frame) and normal with sigma = a/3, so that 99.7 percent lies inside +-a (u = a/3).
On each the band of +-u under the curve is shaded. The values of u are asserted to the digits of the caption.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

A = 1.0
YMAX = 1.3
SIG = A / 3


def rect(x):
    return 1 / (2 * A) if abs(x) <= A else 0.0


def tri(x):
    return max(0.0, (1 - abs(x) / A) / A)


def ushape(x):
    return min(YMAX, 1 / (math.pi * math.sqrt(A * A - x * x))) if abs(x) < A else 0.0


def normal(x):
    return math.exp(-0.5 * (x / SIG) ** 2) / (SIG * math.sqrt(2 * math.pi))


SHAPES = [
    ("rectangular", rect, A / math.sqrt(3), "u = 0.577a", 0.577),
    ("triangular", tri, A / math.sqrt(6), "u = 0.408a", 0.408),
    ("U-shaped", ushape, A / math.sqrt(2), "u = 0.707a", 0.707),
    ("normal", normal, A / 3, "u = a/3", 1 / 3),
]
for _, _, u, _, shown in SHAPES:
    assert round(u, 3) == round(shown, 3)
assert round(math.erf(3 / math.sqrt(2)), 3) == 0.997
# The U-shaped density with u = a/sqrt(2): check the variance by numbers (x = a sin(theta), theta uniform).
assert abs(np.mean(np.sin(np.linspace(0, 2 * math.pi, 100_001)) ** 2) - 0.5) < 1e-4

ALT = ("Four graphs at one scale, each against x from -a to a with 0 in the middle. Rectangular: a flat top from "
       "-a to a, labelled u = 0.577a. Triangular: a peak at 0 falling to zero at -a and a, labelled u = 0.408a. "
       "U-shaped: lowest at 0 and rising steeply at -a and a, labelled u = 0.707a. Normal: a bell centred on 0, "
       "nearly zero at -a and a, labelled u = a/3. On each, the band from -u to u under the curve is shaded.")


def curve_pts(g, fn, x0, x1, n=240):
    return [g(x, fn(x)) for x in np.linspace(x0, x1, n)]


@figure("f2-02-shapes", size=(FULL, 2.9), panels=4, cols=2, alt=ALT)
def shapes(*cs):
    for c, (name, fn, u, lab, _) in zip(cs, SHAPES, strict=True):
        g = ph.Frame(c, (-1.3, 1.3), (0, YMAX), box=(0, 0, 2.2, 1.0))
        g.axes("", "", xticks=[-A, 0, A], xticklabels=["-a", "0", "a"], yticks=[], grid=False, yat=-1.3, over=0.1)
        c.region([g(-u, 0)] + curve_pts(g, fn, -u, u, 120) + [g(u, 0)], color="accent", k=0.6)
        if fn is rect:
            c.path([g(-1.3, 0), g(-A, 0), g(-A, rect(0)), g(A, rect(0)), g(A, 0), g(1.3, 0)], color="accent",
                   width=style.CURVE)
        elif fn is ushape:
            xc = math.sqrt(A * A - 1 / (math.pi * YMAX) ** 2)
            c.path(curve_pts(g, fn, -xc, xc), color="accent", width=style.CURVE)
        else:
            c.path(curve_pts(g, fn, -1.3, 1.3), color="accent", width=style.CURVE)
        for s in (-1, 1):
            c.helper(g(s * u, 0), g(s * u, min(YMAX, fn(s * u)) + 0.15))
        if fn is ushape:  # above the low middle, clear of the steep sides
            c.label(g(0, 0.8), lab, pos="center")
        else:
            c.label(g(0.45, 1.15), lab, pos="right")
        c.caption = name
