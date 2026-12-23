"""T1, Chapter 9, fig:frg-opening. A year of a heat pump at a house in Northumberland.

The year of system 372 of heatpumpmonitor.org [@heatpumpmonitor2026], from 1 December 2025 to 30 November 2026,
from data/T1/heatpumpmonitor/extract/daily-372.csv: 4968 kWh of electrical energy and 19481 kWh of heat to the house,
so by the first law 14513 kWh of heat from the outside air. A drawing, not to scale: the unit in the garden, the
house, and broad arrows as wide as the energies. Asserted: the three energies from the daily readings.
"""

from _t1_06 import band
from _t1_07 import FILL
from _t1_09 import hpm

from phb.figlib import FULL, figure, style

DAYS = hpm("daily-372")
QH = round(sum(float(r["heat_kWh"]) for r in DAYS))
W = round(sum(float(r["elec_kWh"]) for r in DAYS))
QC = QH - W
assert (QH, W, QC) == (19481, 4968, 14513)
S = 0.45 / QH                       # the width of an arrow for each kilowatt hour
Y = 0.55                            # the height of the arrows of heat


def kwh(v):
    return f"{v}" + r"\,\mathrm{kW\,h}"


ALT = ("A drawing of a house and, in its garden, the box of a heat pump with a fan. A broad blue arrow of 14513 "
       "kilowatt hours comes from the outside air on the left into the box. A narrow grey arrow of 4968 kilowatt "
       "hours comes down into the box from the mains. A broader red arrow of 19481 kilowatt hours goes from the "
       "box into the house.")


@figure("t1-09-opening", size=(FULL, 2.2), alt=ALT)
def opening(c):
    c.path([(-1.8, 0), (3.6, 0)], color="ink", width=style.VECTOR)
    # the house
    c.path([(1.5, 0), (1.5, 1.3), (2.5, 2.0), (3.5, 1.3), (3.5, 0)], color="ink", width=style.CURVE)
    c.polygon([(2.9, 0), (3.2, 0), (3.2, 0.6), (2.9, 0.6)], color="ink", width=style.CTRL)
    # the unit in the garden, with its fan
    c.rounded_rect(0.2, 0.0, 0.95, 1.0, 0.04, fill="white", color="ink", width=style.CURVE)
    c.circle((0.575, Y), 0.25, color="ink", width=style.VECTOR)
    for k in range(3):
        c.path([(0.575, Y), (0.575 + 0.2 * (1, -0.5, -0.5)[k], Y + 0.2 * (0, 0.866, -0.866)[k])], color="ink",
               width=style.CTRL)
    band(c, (-1.6, Y), (0.18, Y), S * QC, FILL["cold"], length=0.16)
    c.label((-0.7, Y + S * QC * 0.8), kwh(QC), pos="above", gap=2)
    c.text((-0.7, Y - S * QC * 0.8), "from the air", pos="below", gap=2)
    band(c, (0.575, 1.85), (0.575, 1.02), S * W, FILL["work"], length=0.14)
    c.label((0.575 - S * W * 0.8, 1.5), kwh(W), pos="left", gap=2)
    c.text((0.575 + S * W * 0.8, 1.5), "from the mains", pos="right", gap=2)
    band(c, (0.97, Y), (2.4, Y), S * QH, FILL["hot"], length=0.16)
    c.label((2.5, 1.35), kwh(QH), pos="center")
    c.text((2.5, 1.12), "to the house", pos="center")
