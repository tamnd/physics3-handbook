"""T1, Chapter 9, fig:frg-lab-readings. Simulated readings of lab:frg-fridge-cop, from tbl:frg-lab.

The readings come from a model, not from a measurement: 9.0 kg of water in six bottles at 40.0 °C cool towards the
box at 4.0 °C with a time constant of 4.0 h, and the fridge moves their heat with K_fr = 1.6 on top of its base use
of 0.60 kWh a day. The probe reads in steps of 0.1 °C and the meter in steps of 0.01 kWh. (a) The temperature of
the water. (b) The reading of the meter, with the base use 0.60 t/24 kWh dashed. Asserted: the heat
9.0 x 4186 x (40.0 - 4.1) J = 0.376 kWh, the extra 0.24 kWh at 24 h, and their ratio 1.57.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

HOURS = list(range(0, 25, 2))
TEMP = [40.0, 25.8, 17.2, 12.0, 8.9, 7.0, 5.7, 5.1, 4.7, 4.4, 4.2, 4.2, 4.1]
METER = [0.00, 0.14, 0.25, 0.33, 0.40, 0.47, 0.52, 0.58, 0.63, 0.68, 0.74, 0.79, 0.84]
BASE = 0.60
Q = 9.0 * 4186 * (TEMP[0] - TEMP[-1]) / 3.6e6
EXTRA = METER[-1] - BASE
assert round(Q, 3) == 0.376 and round(EXTRA, 2) == 0.24 and round(Q / EXTRA, 2) == 1.57

ALT = ("Simulated readings, two graphs against the time in hours, from 0 to 24. (a) The temperature of the water in "
       "degrees Celsius falls quickly from 40 and levels off near 4, the temperature of the box: 25.8 at 2 hours, "
       "12.0 at 6, 5.7 at 12 and 4.1 at 24. (b) The reading of the meter in kilowatt hours rises from 0 to 0.84 at "
       "24 hours, steeply at first. A dashed straight line, the base use of the fridge, rises to 0.60. The gap "
       "between them at the end is 0.24.")


@figure("t1-09-lab-readings", size=(FULL, 2.3), panels=2, alt=ALT)
def lab_readings(a, b):
    f = ph.Frame(a, (0, 24), (0, 40), box=(0, 0, 2.0, 1.6))
    f.axes("t", "T", "h", r"^\circ\mathrm{C}", xticks=[0, 6, 12, 18, 24], yticks=[0, 10, 20, 30, 40], grid=True,
           over=0.12)
    for t, x in zip(HOURS, TEMP):
        f.point(t, x, color="series1", r=1.7)
    a.caption = "water"
    g = ph.Frame(b, (0, 24), (0, 1.0), box=(0, 0, 2.0, 1.6))
    g.axes("t", "E", "h", r"\mathrm{kW\,h}", xticks=[0, 6, 12, 18, 24], yticks=[0, 0.25, 0.5, 0.75, 1],
           grid=True, over=0.12)
    g.curve(lambda t: BASE * t / 24, 0, 24, color="ink", width=style.VECTOR, dash="dashed")
    for t, e in zip(HOURS, METER):
        g.point(t, e, color="series1", r=1.7)
    b.path([g(24, BASE), g(24, METER[-1])], color="series5", width=style.CURVE, arrow="<->")
    b.label(g(24, 0.5 * (BASE + METER[-1])), "0.24", pos="right", gap=3)
    b.text(g(16, BASE * 16 / 24), "base use", pos="below right", gap=2)
    b.caption = "meter"
