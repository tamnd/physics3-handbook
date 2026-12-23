"""T1, Chapter 9, fig:frg-predict. The question of the chapter: a fridge with its door open in a closed kitchen.

The kitchen of _t1_09 from above, not to scale, at 28 °C on a hot day. The door of the fridge stands open and the
fridge stays plugged in. A drawing, with no numbers to assert.
"""

from _t1_09 import kitchen

from phb.figlib import WIDE, figure

ALT = ("A closed kitchen seen from above, with a fridge in the middle and its door swung wide open. A cable runs "
       "from the fridge to a socket on the wall. The air of the kitchen is at 28 degrees Celsius.")


@figure("t1-09-predict", size=(0.8 * WIDE, 2.2), alt=ALT)
def predict(c):
    p = kitchen(c, door=100.0)
    c.text((0.1, 1.9), "kitchen", pos="below right", gap=0)
    c.text((1.5, 1.2), "fridge", pos="center")
    c.text(p["tip"], "open door", pos="left", gap=3)
    c.label((2.3, 0.5), r"28\,^\circ\mathrm{C}", pos="center")
    c.text(p["socket"], "socket", pos="below left", gap=4)
