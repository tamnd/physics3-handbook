"""E1, Chapter 6, fig:cur-current-scale. Currents from a watch to a lightning stroke, on a log scale.

The values are round sizes, worked out from the rating of each device where it has one: a quartz watch, about
1 microampere; a red LED, 20 mA (its usual rating); a phone charger, 2 A at 5 V (10 W); a kettle of 2 kW on 230 V,
8.7 A; the starter motor of a car, about 200 A; the peak of a typical lightning stroke, about 30 kA [rakov2003].
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _e1_06 import log_axis

ITEMS = [(1e-6, "quartz watch"), (0.02, "LED"), (2.0, "phone charger"), (2000 / 230, "kettle"),
         (200.0, "car starter"), (3e4, "lightning stroke")]
assert abs(2000 / 230 - 8.7) < 0.01

ALT = ("A horizontal log scale of current from 10 to the minus 7 to 10 to the 5 amperes. Marks show a quartz "
       "watch at about 1 microampere, an LED at 20 milliamperes, a phone charger at 2 amperes, a kettle at about 9 "
       "amperes, the starter motor of a car at about 200 amperes and a lightning stroke at about 30 kiloamperes.")


@figure("e1-06-current-scale", size=(FULL, 1.25), alt=ALT)
def scale(c):
    f = ph.Frame(c, (-7, 5), (0, 1), box=(0, 0, 12, 1))
    c.path([f(-7, 0), f(5, 0) + (0.3, 0)], color="ink", width=style.AXIS, arrow="->")
    log_axis(c, f, "x", -7, 5, 0, every=2)
    c.label(f(5, 0) + (0.3, 0), r"I\ (\mathrm{A})", pos="right", gap=3)
    for k, (i, name) in enumerate(ITEMS):
        x = math.log10(i)
        y = 0.55 if k % 2 == 0 else 1.25
        c.path([f(x, 0), f(x, y)], color="muted", width=style.CTRL)
        c.point(f(x, 0), color="accent", r=2.2)
        c.text(f(x, y), name, pos="above", size="footnotesize")
