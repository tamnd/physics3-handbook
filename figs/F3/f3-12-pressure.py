"""F3, Chapter 12, fig:fod-pressure. The pressure of the air against the height, the data and the model.

From data/F3/ussa1976, every kilometre from 0 to 20 km. (a) The pressure (ink dots) and the isothermal model
p0 exp(-z/H) of eq:fod-barometric at 288.15 K, H = 8.435 km (accent; asserted), with p0 = 101325 Pa; the level p0/2
(dotted) is met at 5.846 km by the model and at 5.479 km by the data, from the logarithm between the rows of 5 and 6
km (asserted). (b) The temperature of the standard (ink), which falls by 6.5 K per km to 216.65 K at 11 km and then
stays, against the 288.15 K of the model (accent, dashed).
"""

import math

import numpy as np
from _f3_12 import scale_height, ussa

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

Z, T, P = ussa()
m = Z <= 20
Z, T, P = Z[m], T[m], P[m]
H = scale_height(288.15)
P0 = 101325.0
i = int(np.argmax(P < P0 / 2))
Z_DATA = Z[i - 1] + math.log(P[i - 1] / (P0 / 2)) / math.log(P[i - 1] / P[i]) * (Z[i] - Z[i - 1])
assert round(H, 3) == 8.435 and round(H * math.log(2), 3) == 5.846 and round(Z_DATA, 3) == 5.479

ALT = ("(a) A graph of the pressure of the air in kilopascals against the height from 0 to 20 kilometres. Dots of "
       "the standard atmosphere fall from 101 at the ground to about 5.5 at 20 km. A smooth curve of the model with "
       "one temperature starts at the same point but falls more slowly and lies above the dots, by more and more "
       "with height. A dotted level at half the pressure at the ground meets the dots near 5.5 km and the curve near "
       "5.8 km. (b) The temperature of the standard atmosphere against the height: it falls in a straight line from "
       "288 kelvin at the ground to 217 kelvin at 11 km and then stays level, while a dashed vertical line at 288 "
       "kelvin shows the model.")


@figure("f3-12-pressure", size=(FULL, 2.2), panels=2, ratios=(1.3, 1.0), share=False, alt=ALT)
def pressure(a, b):
    f = ph.Frame(a, (0, 20), (0, 110), box=(0, 0, 2.6, 1.7))
    f.axes("z", "p", "km", "kPa", xticks=[0, 5, 10, 15, 20], yticks=[0, 25, 50, 75, 100], grid=False)
    a.segment(f(0, P0 / 2e3), f(20, P0 / 2e3), color="muted", width=style.CONSTR, dash="dotted")
    for zz in (Z_DATA, H * math.log(2)):
        a.segment(f(zz, 0), f(zz, P0 / 2e3), color="muted", width=style.CONSTR, dash="dotted")
    f.curve(lambda z: P0 / 1e3 * math.exp(-z / H), 0, 20, color="accent")
    for z, p in zip(Z, P):
        f.point(z, p / 1e3, r=1.6)
    a.caption = "the pressure"

    g = ph.Frame(b, (200, 300), (0, 20), box=(0, 0, 1.6, 1.7))
    g.axes("T", "z", "K", "km", xticks=[200, 250, 300], yticks=[0, 5, 10, 15, 20], grid=False)
    b.segment(g(288.15, 0), g(288.15, 20), color="accent", width=style.CURVE, dash="dashed")
    g.curve((T, Z), color="ink", width=style.CURVE)
    b.caption = "the temperature"
