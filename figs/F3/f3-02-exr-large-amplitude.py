"""F3, Chapter 2, fig:ser-exr-large-amplitude. The period near 180 degrees (@exr:ser-large-amplitude).

T/T0 against theta0 from 90 to 179.9 degrees. The exact ratio 1/AGM(1, cos(theta0/2)) (@eq:ser-period-agm) is solid;
the series s4 = 1 + theta0^2/16 + 11 theta0^4/3072 is dashed; the logarithm (2/pi) ln(8/(pi - theta0)) of the
exercise is dashed in a second, longer pattern. At 150, 170 and 179 degrees they are 1.7622, 2.4394, 3.9011 (exact),
1.5966, 1.8277, 1.9511 (s4) and 1.7357, 2.4351, 3.9010 (log); the other form (2/pi) ln(4/kappa') with
kappa' = cos(theta0/2) gives 1.7430, 2.4359 and 3.9010 and is not drawn. At 90 degrees the logarithm gives 1.0363
against the exact 1.1803 (all asserted). The series fails near 180 degrees and the logarithm near 90. The figure shows
the curves, not the values that part (c) asks for.
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph


def agm(a, b):
    while abs(a - b) > 1e-15 * a:
        a, b = 0.5 * (a + b), math.sqrt(a * b)
    return a


def exact(deg):
    return 1 / agm(1.0, math.cos(math.radians(deg) / 2))


def s4(deg):
    t = math.radians(deg)
    return 1 + t ** 2 / 16 + 11 * t ** 4 / 3072


def log8(deg):
    return 2 / math.pi * math.log(8 / (math.pi - math.radians(deg)))


def log4(deg):
    return 2 / math.pi * math.log(4 / math.cos(math.radians(deg) / 2))


VALUES = {150: (1.7622, 1.5966, 1.7357, 1.7430), 170: (2.4394, 1.8277, 2.4351, 2.4359),
          179: (3.9011, 1.9511, 3.9010, 3.9010)}
for th, want in VALUES.items():
    got = (exact(th), s4(th), log8(th), log4(th))
    assert all(round(g, 4) == w for g, w in zip(got, want, strict=True)), (th, got)
assert round(log8(90), 4) == 1.0363 and round(exact(90), 4) == 1.1803
YTOP = exact(179.9)
assert 5.3 < YTOP < 5.5

ALT = ("A graph of T over T0, from 1 to 5.5, against the amplitude theta 0 from 90 to 180 degrees. The exact ratio, "
       "solid, starts at 1.18 at 90 degrees, rises slowly, then steeply near 180 degrees, to 5.4 at 179.9 degrees. "
       "The series to theta 0 to the fourth, dashed, starts on it but bends away below it and rises only to about 2 "
       "at 180 degrees. The logarithm, dashed with longer dashes, starts below the exact curve at 1.04 at 90 "
       "degrees, approaches it, and lies on it beyond about 160 degrees. A key at the upper left names the three "
       "curves.")


@figure("f3-02-exr-large-amplitude", size=(4.4, 2.6), alt=ALT)
def large(c):
    f = ph.Frame(c, (90, 180), (1.0, 5.5), box=(0, 0, 3.8, 2.4))
    f.axes("\\theta_0", "T/T_0", "^\\circ", "", xticks=[90, 120, 150, 180], yticks=[1, 2, 3, 4, 5], over=0.25)
    xs = np.linspace(90, 179.9, 600)
    xs = np.concatenate([xs[xs < 175], 180 - np.geomspace(5, 0.1, 200)])
    f.curve((xs, [s4(x) for x in xs]), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((xs, [log8(x) for x in xs]), color="ink", width=style.VECTOR, dash="dash pattern=on 7pt off 2.5pt")
    f.curve((xs, [exact(x) for x in xs]), color="accent", width=style.CURVE)
    key = (("exact", "accent", style.CURVE, "solid"), ("series to $\\theta_0^4$", "ink", style.VECTOR, "dashed"),
           ("logarithm", "ink", style.VECTOR, "dash pattern=on 7pt off 2.5pt"))
    for k, (name, col, w, dash) in enumerate(key):
        y = 5.1 - 0.5 * k
        c.segment(f(95, y), f(107, y), color=col, width=w, dash=dash)
        c.text(f(108, y), name, pos="right", size="footnotesize", gap=2)
