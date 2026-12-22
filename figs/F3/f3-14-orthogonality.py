"""F3, Chapter 14, fig:fsr-orthogonality. Orthogonality as areas that cancel.

(a) sin x sin 2x on one period 0 to 2 pi: the parts above and below the axis have the same area, so the integral is 0.
(b) sin^2 x: always above the axis, with the mean 1/2, so the integral is pi (asserted by the midpoint rule).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X = np.linspace(0, 2 * math.pi, 721)
P = np.sin(X) * np.sin(2 * X)
Q = np.sin(X) ** 2
_m = (np.arange(4000) + 0.5) * 2 * math.pi / 4000
assert abs(np.sum(np.sin(_m) * np.sin(2 * _m)) * 2 * math.pi / 4000) < 1e-12
assert abs(np.sum(np.sin(_m) ** 2) * 2 * math.pi / 4000 - math.pi) < 1e-12
XT = (0, math.pi / 2, math.pi, 3 * math.pi / 2, 2 * math.pi)
XL = ("0", r"\pi/2", r"\pi", r"3\pi/2", r"2\pi")

ALT = ("Two graphs over one period from 0 to 2 pi. (a) sin x and sin 2x as thin grey curves, and their product in "
       "the accent colour. The areas between the product and the axis are shaded: two lobes above the axis and "
       "two below, of the same total size, so they cancel. (b) sin squared x, two humps that never go below the "
       "axis, shaded, with a dashed line at the mean value one half; the shaded area is pi.")


def lobes(c, f, y):
    """Shade the area between y and the axis: the accent tint above the axis and a grey tint below."""
    up = [f(X[0], 0)] + [f(u, max(v, 0.0)) for u, v in zip(X, y)] + [f(X[-1], 0)]
    down = [f(X[0], 0)] + [f(u, min(v, 0.0)) for u, v in zip(X, y)] + [f(X[-1], 0)]
    c.region(up, color="accent", k=0.8, edge=None)
    if y.min() < 0:
        c.region(down, color="ink", k=0.85, edge=None)


@figure("f3-14-orthogonality", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def orthogonality(a, b):
    f = ph.Frame(a, (0, 2 * math.pi), (-1.2, 1.2), box=(0, 0, 2.4, 1.7))
    f.axes("", "", xticks=XT, yticks=(-1, 0, 1), xticklabels=XL, xat=-1.2)
    a.path([f(0, 0), f(2 * math.pi, 0)], color="muted", width=style.CTRL)
    a.label(f(2 * math.pi, -1.2) + (0.25, 0), r"x", pos="right", gap=2)
    lobes(a, f, P)
    f.curve((X, np.sin(X)), color="muted", width=style.CTRL)
    f.curve((X, np.sin(2 * X)), color="muted", width=style.CTRL, dash="dashed")
    f.curve((X, P), color="accent", width=style.CURVE)
    for x, s in ((math.pi / 3, "+"), (math.pi * 2 / 3 + 0.35, "-"), (4 * math.pi / 3 - 0.35, "-"), (5 * math.pi / 3, "+")):
        a.label(f(x, 0.32 if s == "+" else -0.32), s, pos="center", gap=0)
    a.caption = r"$\sin x\,\sin 2x$: total area 0"

    g = ph.Frame(b, (0, 2 * math.pi), (-1.2, 1.2), box=(0, 0, 2.4, 1.7))
    g.axes("", "", xticks=XT, yticks=(-1, 0, 0.5, 1), xticklabels=XL, xat=-1.2)
    b.path([g(0, 0), g(2 * math.pi, 0)], color="muted", width=style.CTRL)
    b.label(g(2 * math.pi, -1.2) + (0.25, 0), r"x", pos="right", gap=2)
    lobes(b, g, Q)
    b.path([g(0, 0.5), g(2 * math.pi, 0.5)], color="ink", width=style.CTRL, dash="dashed")
    g.curve((X, Q), color="accent", width=style.CURVE)
    b.caption = r"$\sin^2 x$: area $\pi$"
