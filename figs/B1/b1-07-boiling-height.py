"""B1, Chapter 7, fig:bol-boiling-height, Section 3 (boiling on a mountain). The boiling point of water against the
height from 0 to 10 km, at the pressure of the US Standard Atmosphere 1976 (eq:bol-standard): from the data of
data/B1/water-properties (solid) and from eq:bol-cc-boiling with L_v = 2256 kJ/kg (dashed), through _b1_07. The dots
are the places of tbl:bol-places; the open circle is the boiling point at 33.7 kPa, the pressure measured on the top
of Everest in October 1981 (west1983). The asserts check the table, ex:bol-fansipan-boiling, the rule of 3.3 K per
kilometre, the storm of 3 kPa and the 71.8 °C of Everest."""

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_07 import PLACES, boiling_point, cc_boiling_point, standard

P = [standard(z) for _, z in PLACES]
assert [round(p, 2) for p in P] == [101.20, 84.56, 68.86, 31.50]
assert [round(boiling_point(round(p, 2)), 2) for p in P] == [99.94, 94.98, 89.50, 70.22]
assert [round(cc_boiling_point(round(p, 2)), 2) for p in P] == [99.93, 94.89, 89.28, 69.42]
assert round(boiling_point(68.86) - cc_boiling_point(68.86), 2) == 0.22
assert round(12.0 / 3620 * 1000, 1) == 3.3 and round(boiling_point(standard(600)), 1) == 98.0
assert round(boiling_point(101.325) - boiling_point(98.325), 2) == 0.84
TW = boiling_point(33.7)
assert round(TW, 1) == 71.8

ALT = ("A graph of the boiling point of water in degrees Celsius, from 65 to 100, against the height in kilometres, "
       "from 0 to 10. A solid curve falls from 100 °C at sea level to about 66 °C at 10 km, bending down a little. "
       "A dashed curve starts at the same point and lies just under it, about 1 K lower at 10 km. Dots "
       "on the solid curve mark Hanoi, Đà Lạt, Fansipan at 89.5 °C and Everest at 70.2 °C. An open circle above "
       "the Everest dot marks 71.8 °C, labelled 33.7 kPa.")

SIDE = {"Hanoi": "above right", "Đà Lạt": "above right", "Fansipan": "above right", "Everest": "below left"}


@figure("b1-07-boiling-height", size=(4.4, 2.6), aspect="auto", alt=ALT)
def boiling_height(c):
    ph.plot_frame(c, 0, 10, 65, 104, x="z", xunit="km", y=r"T_\mathrm{b}", yunit="°C",
                  xticks=[0, 2, 4, 6, 8, 10], yticks=[65, 70, 75, 80, 85, 90, 95, 100])
    zs = range(0, 10001, 100)
    c.curve([(z / 1000, cc_boiling_point(standard(z))) for z in zs], color="muted", width=1.0, dash="dashed")
    c.curve([(z / 1000, boiling_point(standard(z))) for z in zs], color="accent", width=1.4)
    for (name, z), p in zip(PLACES, P):
        c.point((z / 1000, boiling_point(p)), color="accent", r=2.0)
        c.text((z / 1000, boiling_point(p)), name, pos=SIDE[name])
    c.point((8.849, TW), color="accent", r=2.0, hollow=True)
    c.text((8.849, TW), "33.7 kPa", pos="above")
