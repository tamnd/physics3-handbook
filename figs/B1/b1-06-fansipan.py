"""B1, Chapter 6, fig:cok-fansipan, Section 3 (eggs on a mountain). The boiling point of water against the height,
from the pressure of the US Standard Atmosphere 1976 (_b1_06.pressure) and the saturation curve of water from
data/B1/water-properties (NIST WebBook, IAPWS-95). The dot marks the top of Fansipan, 3143 m: 68.9 kPa and 89.5 °C.
The asserts check these and the hard-boiled time there, 24.2 min (ex:cok-fansipan)."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_06 import boiling_point, first_term_time, pressure, tau

Z = 3143.0
P, TB = pressure(Z), boiling_point(pressure(Z))
assert (round(P, 1), round(TB, 1)) == (68.9, 89.5)
assert round(tau(60.0) * first_term_time((round(TB, 1) - 85) / (round(TB, 1) - 4)) / 60, 1) == 24.2

ALT = ("A graph of the boiling point of water in degrees Celsius, from 82 to 100, against the height above the sea "
       "in metres, from 0 to 5000. A nearly straight line falls from 100 °C at the sea to about 83.6 °C at "
       "5000 metres. A dot on it marks Fansipan, at 3143 metres and 89.5 °C.")


@figure("b1-06-fansipan", size=(4.2, 2.4), aspect="auto", alt=ALT)
def fansipan(c):
    ph.plot_frame(c, 0, 5000, 82, 100, x="z", xunit="m", y=r"T_\mathrm{b}", yunit="°C",
                  xticks=[0, 1000, 2000, 3000, 4000, 5000], yticks=[82, 85, 88, 91, 94, 97, 100])
    c.curve([(z, boiling_point(pressure(z))) for z in range(0, 5001, 50)], color="accent")
    c.segment((Z, 82), (Z, TB), color="muted", width=0.5, dash="dotted")
    c.segment((0, TB), (Z, TB), color="muted", width=0.5, dash="dotted")
    c.point((Z, TB), color="accent", r=2.2)
    c.text((Z, TB), "Fansipan", pos="above right")
