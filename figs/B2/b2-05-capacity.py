"""B2, Chapter 5, fig:bld-capacity, Section 2. The full capacity and the electrical power of the Daikin FTKF12A
against the outdoor temperature, for a room at 27 °C (the rows from 10 °C to 40 °C of the table of refs/daikin2024,
p. 19, through _b2_05.py), and the load of the standard season of ISO 16358-1, eq:bld-load, zero at 20 °C and 3.52
kW at 35 °C. At 25 °C the load is 1.17 kW, 0.30 of the capacity of 3.85 kW (asserts of _b2_05.py)."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _b2_05 import COOL, PHI35, load  # noqa: E402

from phb.figlib import figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ROWS = [r for r in COOL if r[0] <= 40]
assert len(ROWS) == 7 and load(35) == PHI35

ALT = ("A graph of power in kilowatts, from 0 to 6, against the outdoor temperature, from 10 to 40 °C. The full "
       "capacity falls from 5.2 kW at 10 °C to 3.4 kW at 40 °C. The electrical power lies low and rises gently "
       "from 0.74 to 1.04 kW. A dashed straight line, the load of the standard season, starts at zero at 20 °C "
       "and rises to meet the capacity at 35 °C, marked with a dot.")


@figure("b2-05-capacity", size=(4.55, 3.0), aspect="auto", alt=ALT)
def capacity(c):
    ph.plot_frame(c, 10, 42, 0, 6, x="t", xunit="°C", y="P", yunit="kW", xticks=[10, 15, 20, 25, 30, 35, 40],
                  yticks=[0, 1, 2, 3, 4, 5, 6], grid=False)
    c.curve([(r[0], r[1]) for r in ROWS], color="series1", width=style.CURVE)
    for r in ROWS:
        c.point((r[0], r[1]), color="series1")
        c.point((r[0], r[3]), color="series2")
    c.text((13, 5.0), "full capacity", pos="above right")
    c.curve([(r[0], r[3]) for r in ROWS], color="series2", width=style.CURVE)
    c.text((13, 0.75), "electrical power", pos="above right")
    c.curve([(20, 0), (40, load(40))], color="ink", width=style.VECTOR, dash="dashed")
    c.point((35, PHI35), color="ink", r=2.2)
    c.text((29.5, load(29.5)), "load of the", pos="right", gap=8)
    c.text((29.5, load(29.5) - 0.42), "standard season", pos="right", gap=8)
