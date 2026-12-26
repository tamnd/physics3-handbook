"""E3, Chapter 7, fig:ifr-rings. The circular fringes of a Michelson, for light of 632.8 nm and two equal beams:
eq:ifr-michelson-path and eq:ifr-two-beam give

    I = 2 I_1 (1 + cos(4 pi d cos(theta) / lambda)),   I / I_max = cos^2(2 pi d cos(theta) / lambda),

with the exact cosine. The field of view is theta <= 0.25 rad.

(a) The rings for d = 0.10 mm, in grey: 2 d (1 - cos 0.25) / lambda = 9.8 orders across the field.
(b) The same field for d = 0.05 mm: 4.9 orders, so fewer and wider rings.
(c) I / I_max across the middle, from the centre out to theta = 0.25 rad, for (a) solid and (b) dashed.
With a bright centre the first ring lies at theta_1 = sqrt(lambda / d) = 0.080 rad for d = 0.10 mm (eq:ifr-ring-angle,
asserted); the exact cosine gives the same to two figures.
"""

import math

import numpy as np

from _e3_07 import LAM_HENE, W, grey
from phb.figlib import figure, style
from phb.figlib import physics as ph

LAM = LAM_HENE * 1e-6       # mm
TMAX = 0.25                 # rad, the field of view
DS = (0.10, 0.05)           # mm


def irr(theta, d):
    """I / I_max for two equal beams at the angle theta and the distance d (mm)."""
    return np.cos(2 * math.pi * d * np.cos(theta) / LAM) ** 2


def orders(d):
    return 2 * d * (1 - math.cos(TMAX)) / LAM


assert round(math.sqrt(LAM / 0.10), 3) == 0.080
assert round(math.acos(1 - LAM / (2 * 0.10)), 3) == 0.080        # the exact cosine, bright centre
assert 8 <= orders(0.10) <= 10 and round(orders(0.10), 1) == 9.8 and round(orders(0.05), 1) == 4.9

ALT = ("Three panels. (a) Circular fringes for a distance d of 0.10 millimetres, light of 632.8 nanometres: a bright "
       "centre and about ten bright rings out to an angle of 0.25 radian. The rings crowd together farther out. (b) "
       "The same field of view for d = 0.05 millimetres: about five rings, fewer and wider. (c) The irradiance over "
       "its largest value, from 0 to 1, against the angle theta from 0 to 0.25 radian, for both distances. The solid "
       "curve for 0.10 millimetres swings about twice as often as the dashed curve for 0.05 millimetres.")


def rings(c, d):
    """The rings on the screen, in theta units: discs painted from the outside in, 24 to an order."""
    k0 = 2 * d / LAM                                    # the order at the centre
    k1 = 2 * d * math.cos(TMAX) / LAM                   # the order at the edge
    ks = np.arange(k1, k0, 1.0 / 24)
    ks = np.append(ks, k0)
    for i in range(len(ks) - 1):
        r = math.acos(ks[i] * LAM / (2 * d))
        v = float(irr(math.acos(min(1.0, 0.5 * (ks[i] + ks[i + 1]) * LAM / (2 * d))), d))
        c.circle((0, 0), r, color=None, fill=grey(v))
    c.circle((0, 0), TMAX, color="ink", width=style.CONSTR)
    y = -TMAX - 0.04
    c.segment((-TMAX, y), (TMAX, y), color="ink", width=style.AXIS)
    for t in (-0.2, 0.0, 0.2):
        c.tick((t, y), (0, 1))
        c.label((t, y), f"{t:g}", pos="below", gap=2.6, tick=True)
    c.label((0.0, y), r"\theta\;(\mathrm{rad})", pos="below", gap=17)


@figure("e3-07-rings", size=(W(1.0), 2.3), panels=3, ratios=(0.9, 0.9, 1.6), share=False, alt=ALT)
def rings_fig(a, b, c):
    rings(a, DS[0])
    rings(b, DS[1])
    a.caption = r"$d = 0.10\ \mathrm{mm}$"
    b.caption = r"$d = 0.05\ \mathrm{mm}$"
    f = ph.Frame(c, (0, TMAX), (0, 1), box=(0, 0, 2.6, 2.1))
    f.axes(r"\theta", r"I/I_\mathrm{max}", r"rad", xticks=[0, 0.05, 0.1, 0.15, 0.2, 0.25], yticks=[0, 0.5, 1],
           xticklabels=["0", "", "0.1", "", "0.2", ""], grid=False)
    ts = np.linspace(0, TMAX, 1601)
    f.curve((ts, irr(ts, DS[0])), color="accent", width=style.VECTOR)
    f.curve((ts, irr(ts, DS[1])), color="ink", width=style.VECTOR, dash="dashed")
    x = 1.05
    for i, (d, col, dash) in enumerate(zip(DS, ("accent", "ink"), ("solid", "dashed"))):
        y = 2.75 - 0.3 * i
        c.segment((x, y), (x + 0.3, y), color=col, width=style.VECTOR, dash=dash)
        c.label((x + 0.3, y), rf"d = {d:.2f}\ \mathrm{{mm}}", pos="right", gap=2)
    c.caption = "across the middle"
