"""B1, Chapter 7, fig:bol-pressure-height, Section 1 (the standard atmosphere). The pressure of the air against the
height from 0 to 10 km: the US Standard Atmosphere 1976 below 11 km (eq:bol-standard, solid) and the isothermal
model at 288.15 K with H = 8435 m (eq:bol-isothermal, dashed), from _b1_07. The dots mark the four places of the
chapter on the standard curve. The asserts check the pressures of ex:bol-fansipan-pressure and tbl:bol-places, and
the gap of 4.0 kPa on Everest."""

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_07 import PLACES, isothermal, standard

P = {name: standard(z) for name, z in PLACES}
assert [round(P[n], 2) for n, _ in PLACES] == [101.20, 84.56, 68.86, 31.50]
assert round(isothermal(3143.0), 2) == 69.80 and round(69.80 - 68.86, 2) == 0.94
assert round(isothermal(8849.0) - standard(8849.0), 1) == 4.0

ALT = ("A graph of the pressure of the air in kilopascals, from 0 to 110, against the height in kilometres, from 0 "
       "to 10. A solid curve falls from 101 kPa at 0 km to about 26 kPa at 10 km. A dashed curve starts at the same "
       "point and stays above it, reaching about 31 kPa at 10 km. Four dots on the solid curve mark Hanoi at 101.2 "
       "kPa, Đà Lạt at 84.6 kPa, Fansipan at 68.9 kPa and Everest at 31.5 kPa.")

SIDE = {"Hanoi": "above right", "Đà Lạt": "above right", "Fansipan": "above right", "Everest": "below left"}


@figure("b1-07-pressure-height", size=(4.4, 2.6), aspect="auto", alt=ALT)
def pressure_height(c):
    ph.plot_frame(c, 0, 10, 0, 110, x="z", xunit="km", y="p", yunit="kPa",
                  xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 20, 40, 60, 80, 100])
    c.curve([(z / 1000, isothermal(z)) for z in range(0, 10001, 100)], color="muted", width=1.0, dash="dashed")
    c.curve([(z / 1000, standard(z)) for z in range(0, 10001, 100)], color="accent", width=1.4)
    for name, z in PLACES:
        c.point((z / 1000, P[name]), color="accent", r=2.0)
        c.text((z / 1000, P[name]), name, pos=SIDE[name])
