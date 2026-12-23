"""F4, Chapter 5, fig:lpl-unstable. A stick balanced on its end has a pole at s = +2.

A point mass on a light rod of length l = g/4 = 2.4525 m (g = 9.81 m/s^2) over a pivot: theta'' = (g/l) theta, so
H(s) = 1/(s^2 - 4) with the poles +-2 1/s. (a) A sketch of the tilted stick. (b) The s plane with the poles at -2 and
+2 (accent crosses); the left half plane shaded. (c) The tilt theta = theta_0 cosh 2t from theta_0 = 1 mrad (accent)
up to 100 mrad, reached at t = arccosh(100)/2 = 2.6491 s (asserted, dot). By then the
falling part theta_0 e^(-2t)/2 is below 0.003 mrad.
"""

import math

import numpy as np
from _f4_05 import cross, splane

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

G = 9.81
LEN = G / 4
assert round(LEN, 4) == 2.4525 and math.sqrt(G / LEN) == 2.0
TE = math.acosh(100) / 2
assert round(TE, 4) == 2.6491
T = np.linspace(0, TE, 601)
TH = np.cosh(2 * T)

ALT = ("(a) A sketch of a thin stick standing on a pivot with a ball on top, tilted a little from the vertical by "
       "the angle theta. (b) A plane with the axes Re s and Im s, two crosses on the real axis at minus 2 and plus 2, "
       "the left half shaded. (c) A graph of the tilt in milliradians against time from 0 to about 2.6 seconds: a "
       "coloured curve that stays near 1 for a second and then shoots up to a dot at 100.")


@figure("f4-05-unstable", size=(FULL, 1.9), panels=3, ratios=(0.55, 0.95, 1.4), share=False, alt=ALT)
def unstable(a, b, c):
    a.view(-0.9, 0.9, -0.35, 2.4)
    ang = math.radians(12)
    top = (1.9 * math.sin(ang), 1.9 * math.cos(ang))
    a.path([(-0.5, 0.0), (0.5, 0.0)], color="ink", width=style.VECTOR)
    a.path([(0, 0), top], color="ink", width=style.CURVE)
    a.circle(top, 0.12, color="ink", fill="white", width=style.VECTOR)
    a.path([(0, 0), (0, 1.9)], color="muted", width=style.CTRL, dash="dashed")
    a.arc((0, 0), 1.3, 90 - 12, 90, color="ink", width=style.CTRL)
    a.label((1.55 * math.cos(math.radians(84)), 1.55 * math.sin(math.radians(84))), "\\theta", pos="center",
            size="small")
    a.point((0, 0), r=1.8)
    a.caption = "the stick"

    b.view(-2.8, 3.9, -1.6, 2.0)
    b.region([(-2.6, -1.3), (0.0, -1.3), (0.0, 1.3), (-2.6, 1.3)], color="muted", k=0.85)
    splane(b, -2.6, 2.5, -1.3, 1.3, xticks=[-2, 2], yticks=[], zero="")
    for x in (-2.0, 2.0):
        cross(b, (x, 0.0), 0.16)
    b.caption = "the poles $\\pm 2$"

    f = ph.Frame(c, (0, 3), (0, 110), box=(0, 0, 2.7, 1.55))
    f.axes("t", "\\theta", "s", "mrad", xticks=[0, 1, 2, 3], yticks=[0, 50, 100], grid=False)
    f.curve((T, TH), color="accent", width=style.CURVE)
    f.point(TE, 100, r=1.8)
    c.label(f(TE, 100), "2.65\\,\\mathrm{s}", pos="right", size="small", gap=4)
    c.caption = "the tilt from $1\\,\\mathrm{mrad}$"
