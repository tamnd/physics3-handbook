"""M3, Chapter 2, fig:lag-hoop-potential. The effective potential @eq:lag-hoop-ueff of a bead on a turning hoop, in
units of m g R: U_eff/(m g R) = -cos theta - (1/2) w^2 sin^2 theta with w = Omega/Omega_c, at w = 0.5, 1, 1.5 and 2,
for theta from -180 to 180 degrees. The dots mark the minima: theta = 0 for w <= 1, and cos theta_b = 1/w^2 on either
side for w > 1. The four curves use the series colours and dashes, so the figure draws nothing in the accent."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

WS = (0.5, 1.0, 1.5, 2.0)
DASH = ("solid", "dashed", "dotted", "dash dot")


def ueff(th, w):
    return -math.cos(th) - 0.5 * w * w * math.sin(th) ** 2


assert abs(ueff(math.acos(0.25), 2.0) + 2.125) < 1e-12
ALT = ("A graph of the effective potential in units of m g R, from minus 2.5 to 1.5, against the angle theta from "
       "minus 180 to 180 degrees, for four rates. At half the critical rate the curve is a single bowl with its "
       "lowest point minus 1 at theta equals 0. At the critical rate the bowl is flatter at the bottom. At 1.5 and "
       "2 times the critical rate the bottom is a hump at minus 1, and two hollows lie on either side: at plus and "
       "minus 63.6 degrees, about minus 1.4 deep, and at plus and minus 75.5 degrees, minus 2.1 deep. All four "
       "curves meet at 1 at plus and minus 180 degrees.")


@figure("m3-02-hoop-potential", size=(0.8 * FULL, 2.6), alt=ALT)
def potential(c):
    f = ph.Frame(c, (-180, 180), (-2.5, 1.5), box=(0, 0, 3.6, 2.2))
    f.axes(r"\theta", r"U_\mathrm{eff}/(mgR)", yunit="", xunit=r"^\circ", xticks=[-180, -90, 0, 90, 180],
           yticks=[-2, -1, 0, 1], xat=-2.5, yat=-180)
    for i, w in enumerate(WS):
        col = f"series{i + 1}"
        f.curve(lambda d, w=w: ueff(math.radians(d), w), -180, 180, color=col, dash=DASH[i], width=style.VECTOR)
        if w <= 1:
            f.point(0, ueff(0, w), color=col, r=2.0)
        else:
            tb = math.degrees(math.acos(1 / (w * w)))
            for s in (1, -1):
                f.point(s * tb, ueff(math.radians(tb), w), color=col, r=2.0)
    # a legend in the empty top middle, where every curve is below -0.2
    for i, w in enumerate(WS):
        y = 1.25 - 0.36 * i
        c.path([f(-50, y), f(-22, y)], color=f"series{i + 1}", width=style.VECTOR, dash=DASH[i])
        c.label(f(-18, y), f"{w:g}" + r"\,\Omega_\mathrm{c}", pos="right", gap=2, color=f"series{i + 1}")
