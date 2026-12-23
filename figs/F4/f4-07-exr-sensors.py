"""F4, Chapter 7, fig:sep-exr-sensors (exr:sep-sensors). The top of a copper rod 25 cm long standing in water at 70 C.

The rod of the opening made of copper: D = 1.16e-4 m^2/s, L = 0.25 m, the top insulated, the start 20 C, so
tau1 = 4 L^2/(pi^2 D) = 218.36 s. quarter() of _f4_07 at x = L, read every 2 min and rounded to 0.1 C: 20.0, 33.4, 48.8,
57.8, 62.9, 65.9, 67.6, 68.6, 69.2, 69.5 and 69.7 C (asserted). The gaps at 6 and 12 min, 12.2 K and 2.4 K, give
tau1 = 360 s/ln(12.2/2.4) = 221.4 s (asserted).
"""

import math

import numpy as np
from _f4_07 import quarter

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

L, D = 0.25, 1.16e-4
TAU = 4 * L * L / (math.pi ** 2 * D)
assert round(TAU, 2) == 218.36
TM = np.arange(0, 21, 2)
READ = [20.0] + [round(float(quarter(L, 60.0 * m, L=L, D=D)), 1) for m in TM[1:]]
assert READ == [20.0, 33.4, 48.8, 57.8, 62.9, 65.9, 67.6, 68.6, 69.2, 69.5, 69.7]
assert round(360 / math.log((70 - READ[3]) / (70 - READ[6])), 1) == 221.4
TT = np.linspace(0.05, 20, 400)
CURVE = np.array([float(quarter(L, 60.0 * t, L=L, D=D)) for t in TT])

ALT = ("The reading at the top of a copper rod in degrees Celsius against the time from 0 to 20 minutes, with a thin "
       "line at 70 degrees. Eleven dots, one every 2 minutes, start at 20 degrees, rise steeply to 48.8 at 4 minutes "
       "and then more slowly, to 69.7 at 20 minutes, on a smooth curve.")


@figure("f4-07-exr-sensors", size=(WIDE, 1.9), alt=ALT)
def exr_sensors(c):
    f = ph.Frame(c, (0, 20), (15, 75), box=(0, 0, 3.0, 1.6))
    f.axes("t", "T", "min", "^\\circ C", xticks=[0, 4, 8, 12, 16, 20], yticks=[20, 40, 60, 70], grid=False)
    c.path([f(0, 70), f(20, 70)], color="muted", width=style.CTRL)
    f.curve((np.concatenate([[0.0], TT]), np.concatenate([[20.0], CURVE])), color="accent", width=style.VECTOR)
    for m, v in zip(TM, READ):
        f.point(float(m), v, r=2.0)
