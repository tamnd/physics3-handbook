"""B1, Chapter 7, fig:bol-vapour-pressure, Section 3 (the saturation vapour pressure). The saturation vapour pressure
of water against the temperature from 0.01 °C to 125 °C, from data/B1/water-properties (NIST WebBook, IAPWS-95)
through _b1_07. The dotted lines mark the pressure of the standard atmosphere at the four places of the chapter
(eq:bol-standard); each meets the curve at the boiling point of the place. The asserts check the pressures that the
text prints, the ratio 1.78 from 25 °C to 35 °C and the four boiling points."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_07 import M_W, P_KPA, PLACES, R, T_C, boiling_point, saturation, standard

assert [round(saturation(t), n) for t, n in ((0.01, 3), (20, 2), (60, 1), (100, 1), (120, 1))] == \
    [0.612, 2.34, 19.9, 101.4, 198.7]
assert (round(saturation(25), 3), round(saturation(35), 3)) == (3.170, 5.629)
assert round(5.629 / 3.170, 2) == 1.78
X = 2430e3 * M_W / R * (1 / 298.15 - 1 / 308.15)
assert (round(X, 3), round(math.exp(round(X, 3)), 2)) == (0.573, 1.77)
TB = {name: boiling_point(standard(z)) for name, z in PLACES}
assert [round(TB[n], 1) for n, _ in PLACES] == [99.9, 95.0, 89.5, 70.2]
assert 11 < math.log(2) / math.log(saturation(25.5) / saturation(24.5)) < 13

ALT = ("A graph of the saturation vapour pressure of water in kilopascals, from 0 to 240, against the temperature "
       "in degrees Celsius, from 0 to 125. The curve stays near zero up to about 40 °C, then rises more and more "
       "steeply, through 101 kPa at 100 °C to about 232 kPa at 125 °C. Four dotted horizontal lines run from the "
       "left at 101.2, 84.6, 68.9 and 31.5 kPa to dots on the curve. From each dot a dotted line drops to the "
       "temperature axis: at 99.9, 95.0, 89.5 and 70.2 °C. The names Hanoi, Đà Lạt and Fansipan stand in a "
       "column to the right of the curve, each at the height of its line, and Everest stands to the right of and "
       "below its dot.")

TOP = 125.0
# The names: a column right of the drop line of Hanoi, at the height of each line; Everest beside its dot.
LX = {"Hanoi": 103.0, "Đà Lạt": 103.0, "Fansipan": 103.0, "Everest": 71.2}
POS = {"Hanoi": "right", "Đà Lạt": "right", "Fansipan": "right", "Everest": "below right"}


@figure("b1-07-vapour-pressure", size=(4.4, 3.0), aspect="auto", alt=ALT)
def vapour_pressure(c):
    ph.plot_frame(c, 0, TOP, 0, 240, x="T", xunit="°C", y=r"p_\mathrm{s}", yunit="kPa",
                  xticks=[0, 20, 40, 60, 80, 100, 120], yticks=[0, 40, 80, 120, 160, 200, 240], grid=False)
    for name, z in PLACES:
        p, tb = standard(z), TB[name]
        c.segment((0, p), (tb, p), color="muted", width=0.6, dash="dotted")
        c.segment((tb, 0), (tb, p), color="muted", width=0.6, dash="dotted")
        c.point((tb, p), color="accent", r=1.8)
        c.text((LX[name], p), name, pos=POS[name])
    c.curve([(t, p) for t, p in zip(T_C, P_KPA) if t <= TOP], color="accent", width=1.4)
