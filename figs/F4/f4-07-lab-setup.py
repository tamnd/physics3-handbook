"""F4, Chapter 7, fig:sep-lab-setup. The wiring of the lab of the heated rod.

The board on the left gives three wires: 5 V, the data pin D2 and the ground. A resistor of 4.7 kohm pulls the data
wire up to 5 V. Four DS18B20 sensors below the wires each join the ground, the data wire and 5 V with their three
legs (dots mark the joints); under each is its height on the rod, 7.5, 15, 22.5 and 30 cm. Circuit drawing only; no
numbers to check.
"""

from _f4_07 import X_SENS

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

Y5, YD, YG = 1.75, 1.25, 0.75
XB, XR, XS = 1.6, 2.3, (3.25, 4.0, 4.75, 5.5)
assert len(XS) == len(X_SENS)

ALT = ("A circuit diagram. A box on the left marked Arduino has three terminals on its right side, marked 5 volt, D2 "
       "and GND, from top to bottom. Three long horizontal wires run from them to the right. Near the board a "
       "resistor of 4.7 kilo-ohm joins the 5 volt wire to the D2 wire. Further right, four small sensors sit in a "
       "row below the wires, each with three legs going up: the left leg joins the ground wire, the middle one the "
       "data wire and the right one the 5 volt wire, with dots at the joints. Under the sensors are their heights on "
       "the rod: 7.5, 15, 22.5 and 30 centimetres.")


@figure("f4-07-lab-setup", size=(FULL, 1.7), alt=ALT)
def lab_setup(c):
    c.view(-0.3, 6.1, -0.55, 2.2)
    c.polygon([(0, 0.45), (XB, 0.45), (XB, 2.05), (0, 2.05)], fill="white", color="ink", width=style.VECTOR)
    c.text((0.45, 1.25), "Arduino", pos="center", size="small")
    for y, name in ((Y5, "5\\,\\mathrm{V}"), (YD, "\\mathrm{D2}"), (YG, "\\mathrm{GND}")):
        c.point((XB, y), hollow=True, r=2.0)
        c.label((XB, y), name, pos="left", size="small", gap=4)
        ph.wire(c, [(XB, y), (5.85, y)])
    ph.resistor(c, (XR, Y5), (XR, YD), label="4.7\\,\\mathrm{k}\\Omega", size=0.34, side=1)
    ph.junction(c, (XR, Y5))
    ph.junction(c, (XR, YD))
    for x, h in zip(XS, X_SENS):
        c.polygon([(x - 0.27, 0.0), (x + 0.27, 0.0), (x + 0.27, 0.32), (x - 0.27, 0.32)], fill="white", color="ink",
                  width=style.VECTOR)
        for dx, y in ((-0.15, YG), (0.0, YD), (0.15, Y5)):
            c.path([(x + dx, 0.32), (x + dx, y)], color="ink", width=style.VECTOR)
            ph.junction(c, (x + dx, y))
        c.label((x, 0.0), f"{100 * h:g}\\,\\mathrm{{cm}}", pos="below", size="small", gap=3)
