"""T1, Chapter 4, fig:cal-heating-curve. The heating curve of 1.0 kg of ice from -20 °C, on a heater of 2.0 kW.

A model with no loss: the heater gives all its 2.0 kW to the body, at a fixed pressure of one atmosphere. The specific
heat capacities are 2100 J/(kg K) for ice and 4186 J/(kg K) for water, and the latent heats are L_f = 334 kJ/kg and
L_v = 2256 kJ/kg (NIST, lemmon2026, 2675.6 - 419.2 kJ/kg at 100 °C). Asserted: the ice reaches 0 °C at 21 s, it has
melted at 188 s, the water reaches 100 °C at 397 s, and all of it is steam at 1525 s; the boiling takes 6.75 times as
long as the melting.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

P, M = 2000.0, 1.0
C_ICE, C_W, LF, LV = 2100.0, 4186.0, 334e3, 2256e3
T1 = M * C_ICE * 20 / P
T2 = T1 + M * LF / P
T3 = T2 + M * C_W * 100 / P
T4 = T3 + M * LV / P
assert (round(T1), round(T2), round(T3), round(T4)) == (21, 188, 397, 1525)
assert round(LV / LF, 2) == 6.75
CORNERS = [(0, -20), (T1, 0), (T2, 0), (T3, 100), (T4, 100)]

ALT = ("A graph of the temperature in degrees Celsius, from minus 20 to 110, against the time in seconds, from 0 to "
       "1600, for one kilogram of ice on a heater of 2 kilowatts. The line climbs from minus 20 to 0 degrees in 21 "
       "seconds. It stays flat at 0 degrees while the ice melts, up to 188 seconds. It climbs again to 100 degrees at "
       "397 seconds. Then it stays flat at 100 degrees while the water boils, up to 1525 seconds. The flat part at "
       "100 degrees is almost seven times as long as the flat part at 0 degrees.")


@figure("t1-04-heating-curve", size=(WIDE, 2.4), alt=ALT)
def heating_curve(c):
    f = ph.Frame(c, (0, 1650), (-20, 110), box=(0, 0, 3.5, 2.0))
    f.axes("t", r"\theta", "s", r"^\circ C", xticks=[0, 400, 800, 1200, 1600], yticks=[-20, 0, 20, 40, 60, 80, 100],
           over=0.15)
    f.curve(([t for t, _ in CORNERS], [y for _, y in CORNERS]), color="accent", width=style.CURVE)
    for t, y in CORNERS[1:]:
        f.point(t, y, color="ink", r=1.5)
    c.text(f((T1 + T2) / 2, 0), "melting", pos="below right", gap=4)
    c.label(f((T1 + T2) / 2, 0), r"mL_\mathrm{f}", pos="above", gap=3)
    c.text(f((T2 + T3) / 2, 50), "water warms", pos="right", gap=4)
    c.text(f((T3 + T4) / 2, 100), "boiling", pos="below", gap=4)
    c.label(f((T3 + T4) / 2, 100), r"mL_\mathrm{v}", pos="above", gap=3)
