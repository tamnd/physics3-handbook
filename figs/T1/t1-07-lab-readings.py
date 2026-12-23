"""T1, Chapter 7, fig:sdl-lab-readings. Simulated readings of lab:sdl-peltier, from the tables of the lab.

The readings come from a model, not from a measurement: a module with alpha = 0.048 V/K, an inner resistance of
2.0 ohm and a conductance of 0.54 W/K between thermal resistances of 0.50 K/W (cup side) and 0.40 K/W (sink side),
150 g of water in the cup, 2.0 kg in the bowl, a loss to the room of 0.12 W/K, and probes rounded to 0.0625 K.
(a) Part 1, the module as an engine: the cup cools from 80 °C and the bowl warms from 15 °C. (b) Part 1: the
voltage across the 3.3 ohm resistor falls from 1.206 V to 0.707 V. (c) Part 2, the module as a fridge at 5.00 V:
the cup falls from 21 °C to 10.5 °C and the bowl warms to 22.5 °C. Asserted: the readings sit on the 0.0625 K steps
of the probe, the power 1.027^2/3.3 = 0.320 W at minute 3, and the end points of part 2.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

STEP = 0.0625
T1 = list(range(11))
CUP1 = [80.0, 76.75, 73.75, 70.8125, 68.125, 65.5, 63.0625, 60.75, 58.5625, 56.4375, 54.5]
BOWL1 = [15.0, 15.1875, 15.375, 15.5, 15.6875, 15.8125, 16.0, 16.125, 16.25, 16.375, 16.5]
V1 = [1.206, 1.143, 1.083, 1.027, 0.973, 0.923, 0.875, 0.830, 0.787, 0.746, 0.707]
T2 = [0, 2, 4, 6, 8, 10]
CUP2 = [21.0, 18.3125, 16.0, 13.9375, 12.125, 10.5]
BOWL2 = [21.0, 21.3125, 21.6875, 21.9375, 22.25, 22.5]
assert all(abs(x / STEP - round(x / STEP)) < 1e-9 for x in CUP1 + BOWL1 + CUP2 + BOWL2)
assert round(V1[3] ** 2 / 3.3, 3) == 0.320 and CUP2[-1] == 10.5 and BOWL2[-1] == 22.5

ALT = ("Simulated readings, three graphs against the time in minutes, from 0 to 10. (a) The temperature in degrees "
       "Celsius: the cup starts at 80 and cools along a gentle curve to 54.5; the bowl starts at 15 and warms to "
       "16.5. (b) The voltage across the resistor, which falls from 1.21 volts to 0.71 volts. (c) Part 2: the cup "
       "and the bowl both start at 21 degrees; the cup falls to 10.5 and the bowl rises to 22.5.")

BOX = (0, 0, 1.6, 1.6)


@figure("t1-07-lab-readings", size=(FULL, 2.3), panels=3, alt=ALT)
def lab_readings(a, b, c):
    f = ph.Frame(a, (0, 10), (0, 90), box=BOX)
    f.axes("t", "T", "min", r"^\circ\mathrm{C}", xticks=[0, 5, 10], yticks=[0, 30, 60, 90], grid=True, over=0.12)
    for t, x, y in zip(T1, CUP1, BOWL1):
        f.point(t, x, color="accent", r=1.7)
        f.point(t, y, color="ink", r=1.7, hollow=True)
    a.text(f(4, 68.125), "cup", pos="above right", gap=3)
    a.text(f(4, 15.6875), "bowl", pos="above", gap=4)
    a.caption = "part 1"
    g = ph.Frame(b, (0, 10), (0, 1.5), box=BOX)
    g.axes("t", "V", "min", "V", xticks=[0, 5, 10], yticks=[0, 0.5, 1, 1.5], grid=True, over=0.12)
    for t, v in zip(T1, V1):
        g.point(t, v, color="accent", r=1.7)
    b.caption = "part 1"
    h = ph.Frame(c, (0, 10), (0, 30), box=BOX)
    h.axes("t", "T", "min", r"^\circ\mathrm{C}", xticks=[0, 5, 10], yticks=[0, 10, 20, 30], grid=True, over=0.12)
    for t, x, y in zip(T2, CUP2, BOWL2):
        h.point(t, x, color="accent", r=1.7)
        h.point(t, y, color="ink", r=1.7, hollow=True)
    c.text(h(6, 13.9375), "cup", pos="below left", gap=3)
    c.text(h(6, 21.9375), "bowl", pos="above", gap=4)
    c.caption = "part 2"
