"""T1, Chapter 9, fig:frg-lab-setup. The kit of lab:frg-fridge-cop, not to scale.

A fridge in cross-section from the side, its door on the left and its back on the right, drawn by cabinet() of
_t1_09. Six bottles of warm water stand in the box, three on the floor and three on the shelf. The probe of a
kitchen thermometer sits in the middle bottle of the floor, and its thin cable runs out under the seal of the
door to the display. The plug of the fridge goes into an energy meter, and the meter into the wall socket. A
drawing, with no numbers to assert.
"""

from _t1_06 import rect
from _t1_09 import FOAM, bottle, cabinet

from phb.figlib import WIDE, figure, style

ALT = ("A drawing of a fridge in cross-section from the side, with its door on the left. Six bottles of water stand "
       "in the box, three on the floor and three on a shelf. A probe sits in the middle bottle of the floor, and "
       "its thin cable runs out between the door and the box to a small thermometer outside. On the right, the "
       "cable of the fridge goes to an energy meter plugged into a socket on the wall.")


@figure("t1-09-lab-setup", size=(WIDE, 2.6), alt=ALT)
def lab_setup(c):
    x0, y0, x1, y1 = cabinet(c, 0.0, 0.0, 1.4, 2.4)
    rect(c, -0.16, 0.0, -0.02, 2.4, FOAM)                   # the door
    c.path([(0.0, 0.05), (0.0, 2.35)], color="ink", width=2.0)  # the seal
    c.path([(x0, 1.1), (x1, 1.1)], color="ink", width=style.VECTOR)  # the shelf
    for k in range(3):
        bottle(c, 0.38 + 0.32 * k, y0)
        bottle(c, 0.38 + 0.32 * k, 1.1)
    # the probe in the middle bottle on the floor, and its cable out under the seal
    c.path([(0.70, 0.2), (0.70, 0.5)], color="ink", width=2.2)
    c.path([(0.70, 0.5), (0.70, 0.75), (0.2, 0.75), (0.2, 0.06), (-0.5, 0.06), (-0.5, 0.3)], color="ink",
           width=style.CTRL)
    c.rounded_rect(-0.85, 0.3, -0.25, 0.65, 0.04, fill="white", color="ink", width=style.VECTOR)
    c.text((-0.55, 0.65), "thermometer", pos="above", gap=2)
    c.text((-0.16, 1.7), "door", pos="left", gap=3)
    c.text((0.70, 0.75), "probe", pos="above", gap=2)
    c.text((0.70, 2.0), "box", pos="center")
    # the cable of the fridge, the meter and the socket
    c.path([(2.85, 0.0), (2.85, 2.4)], color="ink", width=2.0)
    c.path([(1.4, 0.3), (2.05, 0.3), (2.05, 0.5)], color="ink", width=style.VECTOR)
    c.rounded_rect(1.85, 0.5, 2.7, 1.05, 0.04, fill="white", color="ink", width=style.VECTOR)
    rect(c, 1.95, 0.72, 2.6, 0.95, "white", width=style.CTRL)
    c.label((2.275, 0.835), r"\mathrm{kW\,h}", pos="center")
    c.path([(2.7, 0.78), (2.85, 0.78)], color="ink", width=2.4)
    c.text((2.275, 1.05), "energy meter", pos="above", gap=2)
    c.text((2.85, 1.6), "socket", pos="left", gap=3)
