"""E3, Chapter 1, fig:lit-fields. The field amplitude of some common light against its irradiance.

E0 = sqrt(2 I / (c eps0)) (_e3_01.field, eq:lit-irradiance) as a line of slope 1/2 on logarithmic scales, with seven
points. Sirius (V = -1.46) and the full Moon (V = -12.7) from their magnitudes against the Sun (V = -26.74, 1361 W/m^2),
as if their light had the spectrum of the Sun: 1361 x 10^(-0.4 (V + 26.74)) = 1.05e-7 and 3.3e-3 W/m^2 (asserted).
The desk: 15.9 lx at 300 lm/W, 0.053 W/m^2 (ex:lit-lamp). The pointer: 1.0 mW on a disc 1.0 mm across, 1273 W/m^2
(ex:lit-pointer-field). Sunlight above the air: 1361 W/m^2 [kopp2011]. On the retina: the image of the Sun, 3 mW in a
disc 0.16 mm across, 1.5e5 W/m^2, and the pointer in a spot 30 um across, 1.4e6 W/m^2 (asserted).
"""

import math

import numpy as np

from _e3_01 import field
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

SUN = 1361.0


def mag(v):
    return SUN * 10 ** (-0.4 * (v + 26.74))


POINTER = 1.0e-3 / (math.pi * 0.5e-3**2)
RET_SUN = 3e-3 / (math.pi * 0.08e-3**2)
RET_PTR = 1.0e-3 / (math.pi * 15e-6**2)
assert round(mag(-1.46) * 1e7, 2) == 1.05 and round(mag(-12.7) * 1e3, 1) == 3.3
assert round(POINTER) == 1273 and round(RET_SUN / 1e5, 1) == 1.5 and round(RET_PTR / 1e6, 1) == 1.4

PTS = [(mag(-1.46), "Sirius", "below right"), (mag(-12.7), "full Moon", "above left"),
       (0.053, "desk under a lamp", "below right"), (POINTER, "pointer", "above left"),
       (SUN, "sunlight", "below right"), (RET_SUN, "Sun on the retina", "below right"),
       (RET_PTR, "pointer on the retina", "above left")]

ALT = ("A graph of the field amplitude in volts per metre against the irradiance in watts per square metre, both on "
       "logarithmic scales, the irradiance from 10 to the minus 8 to 10 to the 7. A straight line rises across the "
       "graph, the field growing as the square root of the irradiance. Seven points lie on it: Sirius at 1 times 10 "
       "to the minus 7 watts per square metre and about 0.009 volts per metre, the full Moon at 0.003, a desk under a "
       "lamp at 0.05, a pointer and sunlight together near 1300 with about 1000 volts per metre, the image of the Sun "
       "on the retina at 1.5 times 10 to the 5, and a pointer focused on the retina at 1.4 times 10 to the 6, with "
       "about 30 000 volts per metre.")


@figure("e3-01-fields", size=(FULL * 0.9, 2.6), alt=ALT)
def fields(c):
    f = ph.Frame(c, (-8.0, 7.0), (-3.0, 5.0), box=(0.0, 0.0, 8.0, 4.0))
    f.axes("I", "E_0", "W/m^2", "V/m", xticks=list(range(-8, 8, 2)), yticks=list(range(-3, 6, 2)),
           xticklabels=[rf"10^{{{k}}}" for k in range(-8, 8, 2)], yticklabels=[rf"10^{{{k}}}" for k in range(-3, 6, 2)])
    xs = np.linspace(-8.0, 7.0, 50)
    f.curve((xs, np.log10(field(10**xs))), color="muted", width=style.CURVE)
    for irr, name, pos in PTS:
        x, y = math.log10(irr), math.log10(float(field(irr)))
        f.point(x, y, None, color="accent")
        c.text(f(x, y), name, pos=pos)
