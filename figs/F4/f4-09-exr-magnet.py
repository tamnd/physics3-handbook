"""F4, Chapter 9, fig:lgd-exr-magnet. A bar magnet on the axis of a phone's magnetometer, exr:lgd-magnet-phone.

On log scales, against r from 3 to 40 cm: the dipole field on the axis, B = mu0 m/(2 pi r^3) with m = 0.1 A m^2, in
microtesla 2e4/r^3 for r in cm (accent), with dots at 10, 15, 20 and 30 cm: 20, 5.93, 2.50 and 0.741 uT (asserted).
The model of two poles 2 cm apart (dashed) is the dipole value times (1 - 1/r^2)^-2 for r in cm; it is 5 % above
the dipole at r = 6.44 cm (asserted). The thin line is the field of the Earth in Hanoi, 46 uT, which equals the
dipole field at 7.58 cm (asserted). The slope of the dipole line is -3.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

MU0 = 1.25663706127e-6
M = 0.1


def dip(r):
    """The dipole field on the axis in microtesla, r in cm."""
    return MU0 * M / (2 * math.pi * (r / 100) ** 3) * 1e6


def two(r):
    return dip(r) * (1 - 1 / r ** 2) ** -2


DOTS = (10, 15, 20, 30)
for r, b in zip(DOTS, (20.0, 5.93, 2.50, 0.741)):
    assert abs(dip(r) / b - 1) < 0.002
R5 = 1 / math.sqrt(1 - 1.05 ** -0.5)
assert abs(R5 - 6.44) < 0.005 and abs(two(R5) / dip(R5) - 1.05) < 1e-12
RE = 100 * (MU0 * M * 1e6 / (2 * math.pi * 46)) ** (1 / 3)
assert abs(dip(RE) - 46) < 1e-9 and abs(RE - 7.58) < 0.005
R = np.geomspace(3, 40, 600)
LG = np.log10

ALT = ("Log scales: the distance from 3 to 40 centimetres across and the field from below 1 to 1000 microtesla up. "
       "The highlighted dipole field is a straight line falling with slope minus 3, from about 740 at 3 centimetres "
       "to 0.31 at 40, with dots at 10, 15, 20 and 30 centimetres. The dashed two-pole model lies on it at large "
       "distances and rises above it below about 6 centimetres. A thin horizontal line at 46 microtesla, the "
       "Earth, crosses the dipole line near 7.6 centimetres.")


@figure("f4-09-exr-magnet", size=(WIDE, 2.4), alt=ALT)
def exr_magnet(c):
    f = ph.Frame(c, (LG(3), LG(40)), (-0.7, 3.1), box=(0, 0, 3.0, 1.8))
    f.axes("r", "B\\;(\\mu\\mathrm{T})", "cm", "", xticks=[LG(t) for t in (3, 5, 10, 20, 40)], yticks=[0, 1, 2, 3],
           xticklabels=["3", "5", "10", "20", "40"], yticklabels=["1", "10", "100", "1000"], grid=False)
    c.path([f(LG(3), LG(46)), f(LG(40), LG(46))], color="muted", width=style.CONSTR)
    c.text(f(LG(40), LG(46)), "Earth", pos="above left", size="small")
    f.curve((LG(R), LG(two(R))), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((LG(R), LG(dip(R))), color="accent", width=style.CURVE)
    for r in DOTS:
        f.point(LG(r), LG(dip(r)), color="accent")
