"""B2, Chapter 1, fig:enu-lab-sankey, Section 6 (home lab). The simulated day of the sample record of the lab as a
Sankey diagram to scale: 10.6 kWh from the meter split into the air conditioner (8 h x 0.65 kWh), the water heater
(2.5 kW x 0.5 h), the fridge (1.10 kWh), cooking (2 x 0.12 + 2 x 0.32 kWh) and the rest (10.6 - 8.43 kWh). All
values are simulated, not measured."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_sankey import Bands  # noqa: E402

from phb.figlib import figure  # noqa: E402

DAY = 10.6
PARTS = [("air conditioner", 8 * 0.65), ("rest of the home", None), ("water heater", 2.5 * 0.5),
         ("fridge", 1.10), ("cooking", 2 * 0.12 + 2 * 0.32)]
KNOWN = sum(v for _, v in PARTS if v is not None)
PARTS = [(n, DAY - KNOWN if v is None else v) for n, v in PARTS]
assert round(KNOWN, 2) == 8.43 and [round(v, 2) for _, v in PARTS] == [5.20, 2.17, 1.25, 1.10, 0.88]

K = 0.2            # inch-units of the drawing per kWh
GAP = 0.22
X0, XS, X1 = 0.0, 1.2, 3.2

ALT = ("A Sankey diagram drawn to scale. One band at the left, labelled meter 10.6 kWh, splits into five bands that "
       "end at the right: air conditioner 5.20, rest of the home 2.17, water heater 1.25, fridge 1.10 and cooking "
       "0.88, all in kilowatt-hours. A note says the values are simulated.")


@figure("b2-01-lab-sankey", size=(4.6, 2.6), aspect="equal", alt=ALT)
def lab_sankey(c):
    b = Bands(c, K)
    top = DAY * K
    b.ribbon(X0, top, XS, top, DAY, "series4")
    b.node(XS, top, DAY)
    total = sum(v * K for _, v in PARTS) + GAP * (len(PARTS) - 1)
    y_in, y_out = top, top / 2 + total / 2
    for name, v in PARTS:
        w = v * K
        b.ribbon(XS + b.nw, y_in, X1, y_out, v, "series4")
        c.text((X1 + 0.06, y_out - w / 2), f"{name} {v:.2f}", pos="right")
        y_in -= w
        y_out -= w + GAP
    c.text((X0 - 0.06, top / 2), "meter 10.6", pos="left")
    c.text((X0, top / 2 - total / 2 - 0.05), "kW h in a simulated day", pos="below right")
