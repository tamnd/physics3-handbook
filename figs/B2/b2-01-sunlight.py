"""B2, Chapter 1, fig:enu-sunlight, Section 5 (estimates). Two squares to scale: the area of Vietnam, 331 338.3 km^2
(refs/nso2025yearbook), and the area that receives the primary energy of Vietnam in 2025, 1305.3 TWh, at the model
value of 1600 kWh per square metre a year (refs/gsa2026): 816 km^2. The sides are 575.6 and 28.6 km, a ratio of 20."""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_01 import num, row  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

AREA = 331338.3                                       # km^2
E25 = num(row("Vietnam", 2025)["energy_twh"])
SUN = 1600 * AREA * 1e6 / 1e9                         # TWh a year
SMALL = AREA * E25 / SUN
A, B = math.sqrt(AREA) / 100, math.sqrt(SMALL) / 100  # sides in units of 100 km
assert round(E25, 1) == 1305.3 and round(SUN) == 530141 and round(SUN / E25) == 406
assert round(SMALL) == 816 and round(100 * A, 1) == 575.6 and round(100 * B, 1) == 28.6 and round(A / B) == 20

ALT = ("Two squares drawn to the same scale. A large square with sides of 575.6 km is labelled Vietnam, 331 338 "
       "square kilometres. At its lower right corner, outside it, a small square with sides of 28.6 km is "
       "labelled 816 square kilometres, the sunlight of a year equal to the primary energy of 2025.")


@figure("b2-01-sunlight", size=(3.8, 2.6), aspect="equal", alt=ALT)
def sunlight(c):
    c.region([(0, 0), (A, 0), (A, A), (0, A)], color="series2", k=0.85, edge="series2", width=0.6)
    c.region([(A + 0.15, 0), (A + 0.15 + B, 0), (A + 0.15 + B, B), (A + 0.15, B)], color="series2", k=0.2,
             edge="series2", width=0.6)
    c.text((A / 2, A / 2 + 0.25), "Vietnam", pos="center")
    c.label((A / 2, A / 2 - 0.2), "331\\,338\\ \\mathrm{km^2}", pos="center")
    ph.dimension(c, (0, A), (A, A), label="575.6\\ \\mathrm{km}", offset=0.25)
    c.text((A + 0.15, B + 0.95), "the sunlight of a year", pos="right")
    c.text((A + 0.15, B + 0.62), "equal to the primary", pos="right")
    c.text((A + 0.15, B + 0.29), "energy of 2025", pos="right")
    c.label((A + 0.2 + B, B / 2), "816\\ \\mathrm{km^2},\\ 28.6\\ \\mathrm{km}", pos="right")
