"""F4, Chapter 6, fig:pde-mean-value. The mean-value rule on the plate of fig:pde-plate.

(a) The plate near the right end of the heater, -1.2 <= x <= 3.2 cm and 0 <= y <= 2.8 cm, shaded as in
fig:pde-plate (_f4_06b), with the circle of radius 1 cm round the point (1.5, 1.5) cm (accent), its centre (dot) and
its radius to the angle 0. (b) The temperature on that circle against the angle theta from the x direction
(accent): it runs from 24.308 C at 318.19 degrees to 38.000 C at 221.81 degrees, and its mean (dashed) is
29.0225 C, the temperature at the centre (asserted).
"""

import math

import numpy as np
from _f4_06b import A, plate_t, shade_plate

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

BOX = (-1.2, 3.2, 0.0, 2.8)
X0, Y0, R = 1.5, 1.5, 1.0
TH = np.linspace(0.0, 360.0, 361)
TC = plate_t(X0 + R * np.cos(np.radians(TH)), Y0 + R * np.sin(np.radians(TH)))
MID = float(plate_t(X0, Y0))
_fine = np.linspace(0.0, 2 * math.pi, 20001)[:-1]
_v = plate_t(X0 + R * np.cos(_fine), Y0 + R * np.sin(_fine))
assert round(MID, 4) == 29.0225 and abs(float(_v.mean()) - MID) < 1e-9
assert round(float(_v.min()), 3) == 24.308 and round(float(_v.max()), 3) == 38.000
assert BOX[0] < X0 - R and X0 + R < BOX[1] and BOX[2] < Y0 - R and Y0 + R < BOX[3]

ALT = ("(a) Part of the shaded plate near the right end of the heater, with grey arcs of equal temperature. A "
       "coloured circle of radius 1 centimetre is drawn round a point inside, marked with a dot. (b) A graph of the "
       "temperature on that circle against the angle round it, from 0 to 360 degrees. It rises from about 25 "
       "degrees to a peak of 38 near 220 degrees, on the side towards the heater, and falls to a low of 24 near 320 "
       "degrees. A dashed level line at 29.02 degrees, the mean, equals the temperature at the centre.")


@figure("f4-06-mean-value", size=(FULL, 1.9), panels=2, ratios=(1.25, 1.0), share=False, alt=ALT)
def mean_value(a, b):
    a.view(-1.3, 3.3, -0.4, 2.9)
    shade_plate(a, BOX, [25, 30, 40, 50], [0.90, 0.80, 0.66, 0.52])
    a.path([(BOX[0], 0.0), (BOX[1], 0.0)], color="ink", width=style.AXIS)
    a.path([(-A, 0.0), (A, 0.0)], color="ink", width=3.0)
    a.label((0.0, 0.0), "60\\,\\mathrm{°C}", pos="below", size="small", gap=4)
    a.label((2.6, 0.0), "20\\,\\mathrm{°C}", pos="below", size="small", gap=3)
    a.circle((X0, Y0), R, color="accent", width=style.CURVE)
    a.path([(X0, Y0), (X0 + R, Y0)], color="ink", width=style.CTRL)
    a.label((X0 + R / 2, Y0), "r", pos="below", size="small", gap=1.5)
    a.point((X0, Y0), r=1.8)
    a.label((X0 + 0.3 * R, Y0), "29.02\\,\\mathrm{°C}", pos="above", size="small", gap=3)
    a.caption = "a circle in the plate"

    f = ph.Frame(b, (0, 360), (20, 40), box=(0, 0, 2.3, 1.55))
    f.axes("\\theta", "T", "°", "°C", xticks=[0, 90, 180, 270, 360], yticks=[20, 25, 30, 35, 40], grid=False)
    b.path([f(0, MID), f(360, MID)], color="ink", width=style.CTRL, dash="dashed")
    b.label(f(60, MID), "29.02\\,\\mathrm{°C}", pos="above", size="small", gap=2)
    f.curve((TH, TC), color="accent", width=style.CURVE)
    b.caption = "around the circle"
