"""E3, Chapter 5, fig:pol-exr-stack (an exercise). Linear light along x meets five ideal sheets with their axes at 18,
36, 54, 72 and 90 degrees from x, each turned 18 degrees more than the one before; the last is along y (asserted). The
sheets are seen face on (sheet of _e3_05), in order from left to right, with thin grey arrows for the order. Behind
sheet n the field is along its axis with the amplitude cos^n(18 deg) of the first (Malus's law for the amplitude):
1, 0.951, 0.905, 0.860, 0.818, 0.778; the swing of E (a double arrow, stroke of _e3_05) is drawn with the half
length 0.5 cos^n(18 deg) of the radius of a sheet. The irradiance cos^10(18 deg) = 0.605 is the answer of the
exercise and is not written.
"""

import math

import numpy as np

from _e3_05 import W, sheet, stroke, unit
from phb.figlib import figure, style
from phb.figlib import physics as ph

STEP, N = 18.0, 5
ANGLES = [STEP * (n + 1) for n in range(N)]
assert ANGLES == [18.0, 36.0, 54.0, 72.0, 90.0]
AMPS = [math.cos(math.radians(STEP)) ** n for n in range(N + 1)]
assert [round(a, 3) for a in AMPS] == [1.0, 0.951, 0.905, 0.86, 0.818, 0.778]
R, GAP, HALF = 1.0, 2.6, 0.5
assert HALF * R < 0.62 * R          # the arrows stay inside the short lines of the sheets

ALT = ("A row of six small drawings, seen along the beam. At the left, small x and y axes and a double arrow along x: "
       "the field of the light that comes in. Then five round sheets, in order from left to right, with short "
       "lines near their rims that show their axes, at 18, 36, 54, 72 and 90 degrees from x; the last is along y. "
       "On each sheet a double arrow along its axis shows the field behind it, a little shorter each time.")


@figure("e3-05-exr-stack", size=(W(1.0), 1.45), alt=ALT)
def exr_stack(c):
    # the light that comes in, with the axes
    ph.coord_axes(c, (-0.95, -0.95), length=0.75)
    stroke(c, (0.0, 0.0), HALF * R * AMPS[0] * unit(0.0), width=style.CURVE)
    c.label((0.0, 0.0), r"\mathbf{E}", pos="above", gap=3.0)
    for n, ang in enumerate(ANGLES, start=1):
        x = GAP * n
        c.arrow((x - GAP + 0.7 if n == 1 else x - GAP + 1.1, 0.0), (x - 1.1, 0.0), color="muted", width=style.CONSTR)
        sheet(c, (x, 0.0), R, ang)
        stroke(c, (x, 0.0), HALF * R * AMPS[n] * unit(ang), width=style.CURVE)
        c.label((x, -R), f"{ang:.0f}^\\circ", pos="below", gap=3.0)
    assert np.allclose(unit(ANGLES[-1]), (0, 1))
