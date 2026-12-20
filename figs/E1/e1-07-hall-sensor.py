"""E1, Chapter 7, fig:mag-hall-sensor. A computed example of the second measurement of lab:mag-earth-field. It is
not a measurement.

A disc magnet of NdFeB (grade N42, remanence Br = 1.30 T), 10 mm across and 3 mm thick, faces a linear Hall sensor
(an SS49E) on its axis. On the axis of a uniformly magnetized disc of radius R and thickness L, at the distance z
from its face, the field is B(z) = (Br/2) [(z + L)/sqrt(R^2 + (z + L)^2) - z/sqrt(R^2 + z^2)]; chapters 8 and 9 explain
where this comes from. The sensor gives the change of voltage dV = s B, with the sensitivity s = 13.5 mV/mT (the data
sheet gives 1.0 to 1.75 mV per gauss, so 10 to 17.5 mV/mT). The readings have a scatter of 0.3 mV (a multimeter)
and the distance an uncertainty of 0.5 mm, a fixed seed. (a) dV against z on logarithmic scales; far from the magnet
the points become parallel to the line of the dipole field (drawn at half size), which falls as 1/z^3. (b) dV against the model field B(z): a
straight line through the origin, and its slope is the sensitivity. The numbers in the text are asserted here.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

BR, R, L = 1.30, 5.0, 3.0                # T, mm, mm
S_TRUE = 13.5                            # mV/mT
SV, SZ = 0.3, 0.5                        # mV, mm


def bfield(z):
    """The field on the axis in mT at the distance z (mm) from the face of the disc."""
    return 1e3 * BR / 2 * ((z + L) / np.sqrt(R ** 2 + (z + L) ** 2) - z / np.sqrt(R ** 2 + z ** 2))


def bdipole(z):
    """The field on the axis of a point dipole with the same moment, at the centre of the disc."""
    return 1e3 * BR / 2 * R ** 2 * L / (z + L / 2) ** 3


rng = np.random.default_rng(11)
Z = np.arange(15.0, 61.0, 5.0)
BZ = bfield(Z)
DV = S_TRUE * bfield(Z + rng.normal(0, SZ, len(Z))) + rng.normal(0, SV, len(Z))
SLOPE = np.abs(np.gradient(BZ, Z))
ERR = np.sqrt(SV ** 2 + (S_TRUE * SLOPE * SZ) ** 2)
FIT = ph.linear_fit(BZ, DV, ERR)

assert abs(bfield(20) - 4.57) < 0.01 and abs(bfield(60) - 0.208) < 0.001
assert abs(bdipole(60) / bfield(60) - 1) < 0.02 and bdipole(15) / bfield(15) > 1.1
assert round(FIT.slope, 1) == 13.3 and round(FIT.slope_err, 1) == 0.4, (FIT.slope, FIT.slope_err)
assert abs(FIT.intercept) < 2 * FIT.intercept_err

ALT = ("Two panels of computed data, not measured. The first is a plot of the change of the sensor voltage against "
       "the distance from the magnet, both on logarithmic scales. The points fall from about 130 millivolts at 15 "
       "millimetres to about 3 millivolts at 60 millimetres. A solid curve, the field of the disc, goes through them, "
       "and a dashed straight line below them, drawn at half size, falls as one over the cube of the distance and is "
       "parallel to the points at the larger distances. The second panel is a plot of the same voltages against the field "
       "that the model gives. The points lie on a straight line through the origin with a slope of about 13 "
       "millivolts per millitesla.")

LX = (math.log10(14), math.log10(65))
LY = (math.log10(2), math.log10(250))


@figure("e1-07-hall-sensor", size=(FULL * 0.95, 2.7), panels=2, share=False, alt=ALT)
def hall_sensor(a, b):
    f = ph.Frame(a, LX, LY, box=(0, 0, 2.8, 2.6))
    xt = [15, 20, 30, 40, 60]
    yt = [3, 10, 30, 100]
    f.axes("z", r"\Delta V", xunit="mm", yunit="mV", xticks=[math.log10(x) for x in xt],
           yticks=[math.log10(y) for y in yt], xticklabels=[str(x) for x in xt], yticklabels=[str(y) for y in yt],
           grid=True)
    zz = np.linspace(14, 65, 200)
    a.path(f.pts(np.log10(zz), np.log10(S_TRUE * bfield(zz))), color="accent", width=style.CURVE)
    zd = np.linspace(14, 48, 100)       # the dipole field, drawn at half its size so that it does not hide the data
    a.path(f.pts(np.log10(zd), np.log10(0.5 * S_TRUE * bdipole(zd))), color="muted", width=style.CURVE, dash="dashed")
    a.text(f(math.log10(22), math.log10(0.5 * S_TRUE * bdipole(22))), r"$\propto 1/z^3$", pos="below left",
           size="footnotesize", color="muted")
    f.errorbars(np.log10(Z), np.log10(DV), yerr=ERR / (DV * math.log(10)), r=1.8)
    a.caption = "against the distance"

    g = ph.Frame(b, (0, 10.5), (0, 140), box=(0, 0, 2.8, 2.6))
    g.axes(r"B_\mathrm{model}", r"\Delta V", xunit="mT", yunit="mV", xticks=[0, 2, 4, 6, 8, 10],
           yticks=[0, 40, 80, 120], grid=True)
    g.fit_line(FIT, 0, 10.2, color="accent")
    g.errorbars(BZ, DV, yerr=ERR, r=1.8)
    b.label(g(5.2, FIT(5.2)), r"s = 13.3\;\mathrm{mV/mT}", pos="below right", size="footnotesize", color="accent")
    b.caption = "against the field"
