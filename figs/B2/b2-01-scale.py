"""B2, Chapter 1, fig:enu-scale, Section 1 (units). Energies from a phone charge to the world in a year, on one
logarithmic axis in kilowatt-hours. A phone battery of 15 W h (a model value); a kettle of 2.0 kW for 3.0 minutes,
0.10 kW h; 2000 kcal of food, 2.32 kW h; the primary energy of one person in Vietnam in 2025 for a day, 35.2 kW h, and
for the year, 12 847 kW h; a power station of 1.0 GW for a year, 8.76 TW h; the primary energy of Vietnam in 2025,
1305 TW h, and of the world, 166 754 TW h, from data/B2/owid-energy. The asserts check the electricity of Vietnam in
2025, 310 TW h, a number of the text that the figure does not draw."""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_01 import FOOD_W, num, row  # noqa: E402

from phb.figlib import figure  # noqa: E402

VN, WD = row("Vietnam", 2025), row("World", 2025)
ITEMS = [("phone charge", 0.015), ("kettle", 2.0 * 3 / 60), ("food, a day", FOOD_W * 24 / 1000),
         ("one person, a day", num(VN["energy_per_person_kwh"]) / 365),
         ("one person, a year", num(VN["energy_per_person_kwh"])), ("1 GW, a year", 1e6 * 8760),
         ("Vietnam", num(VN["energy_twh"]) * 1e9),
         ("world", num(WD["energy_twh"]) * 1e9)]
V = dict(ITEMS)
assert abs(V["food, a day"] - 2.32) < 0.005 and abs(V["one person, a day"] - 35.2) < 0.05
assert abs(num(VN["elec_twh"]) - 310.0) < 0.5 and abs(V["Vietnam"] / 1e9 - 1305.3) < 0.05
assert abs(V["world"] / 1e9 - 166754) < 1
LEVEL = [0.55, -0.6, 1.15, -1.15, 0.55, -0.6, 0.55, -0.6]
TEXT = ["15 W h", "0.10 kW h", "2.32 kW h", "35.2 kW h", "12 847 kW h", "8.76 TW h", "1305 TW h", "166 754 TW h"]

ALT = ("A horizontal axis of energy in kilowatt-hours on a logarithmic scale, from ten to the minus two to ten to the "
       "fifteen, with a tick at every power of ten and numbers at 1, 10 to the 3, 6, 9, 12 and 15. Dots on the "
       "axis, labelled above and below it, from left to right: phone charge, 15 W h; kettle, 0.10 kW h; food, a day, "
       "2.32 kW h; one person, a day, 35.2 kW h; one person, a year, 12 847 kW h; 1 GW, a year, 8.76 TW h; Vietnam, "
       "1305 TW h; world, 166 754 TW h.")


@figure("b2-01-scale", size=(5.2, 2.3), aspect="auto", alt=ALT)
def scale(c):
    x0, x1 = -2.6, 15.6
    c.arrow((x0, 0), (x1, 0), width=0.5)
    for e in range(-2, 16):
        c.segment((e, -0.06 if e % 3 else -0.12), (e, 0.06 if e % 3 else 0.12), width=0.5)
        if e % 3 == 0:
            c.label((e, -0.12), "1" if e == 0 else ("10" if e == 1 else f"10^{{{e}}}"), pos="below", tick=True)
    c.label((x1, 0.12), r"E\ (\mathrm{kW\,h})", pos="above left")
    for (name, v), lev, t in zip(ITEMS, LEVEL, TEXT, strict=True):
        x = math.log10(v)
        c.point((x, 0), r=2.2, color="accent")
        up = 1 if lev > 0 else -1
        c.segment((x, 0.04 * up), (x, lev), color="ink", width=0.4)
        c.text((x, lev), t, pos="above" if up > 0 else "below")
        c.text((x, lev + 0.24 * up), name, pos="above" if up > 0 else "below")
