"""E1, Chapter 11, fig:lac-predict. Henry's two lamps: a battery and a switch feed two branches in parallel. Branch A
is a large coil with an iron core and a lamp; branch B is a resistor with the same resistance as the coil, and an equal
lamp. The text asks which lamp lights first when the switch closes, and what happens when it opens."""

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

XA, XB, TOP, MID = 2.0, 3.6, 2.0, 1.0

ALT = ("A circuit. A battery and a switch on the left feed two branches side by side. Branch A has a coil with an "
       "iron core above a lamp. Branch B has a resistor above an equal lamp. The coil and the resistor have the same "
       "resistance.")


@figure("e1-11-predict", size=(WIDE, 2.1), alt=ALT)
def predict(c):
    ph.battery(c, (0, 0), (0, TOP), r"\mathcal{E}", side=1)
    ph.switch(c, (0, TOP), (1.1, TOP), "S", side=1)
    ph.wire(c, [(1.1, TOP), (XB, TOP)])
    ph.wire(c, [(0, 0), (XB, 0)])
    ph.junction(c, (XA, TOP))
    ph.junction(c, (XA, 0))
    ph.inductor(c, (XA, TOP), (XA, MID), "L", size=0.7, loops=5, side=-1)
    for dx in (0.2, 0.26):          # the iron core: two lines beside the coil
        c.segment((XA + dx, TOP - 0.18), (XA + dx, MID + 0.18), color="ink", width=0.8)
    ph.lamp(c, (XA, MID), (XA, 0))
    ph.resistor(c, (XB, TOP), (XB, MID), "R", size=0.6, side=-1)
    ph.lamp(c, (XB, MID), (XB, 0))
    c.text((XA - 0.3, 0.5), "A", pos="left")
    c.text((XB - 0.3, 0.5), "B", pos="left")
