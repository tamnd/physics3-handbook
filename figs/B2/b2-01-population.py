"""B2, Chapter 1, fig:enu-population, Section 2 (one person). The countries of the world in 2024 as bars side by side,
sorted by their primary power per person: the width of each bar is the population, the height the power per person in
kilowatts, so the area of each bar is the energy of the country. Every country of countries.csv of data/B2/owid-energy
with a population and an energy above zero in 2024 (physical energy content), power = kWh per person times 1/8784, a
year of 366 days. Bars above 12 kW (small countries such as Iceland and Qatar) are cut at the top. A dashed line marks
the world mean, 164 494 TW h over 8.162 billion people, 2.29 kW. The asserts check the numbers of the text."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_01 import COUNTRIES, num, row  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

HOURS_2024 = 8784
ROWS = sorted(((r["country"], num(r["population"]) / 1e9, num(r["energy_per_person_kwh"]) / HOURS_2024)
               for r in COUNTRIES if r["year"] == "2024" and r["population"] and num(r["energy_twh"] or "0")),
              key=lambda t: t[2])
TOTAL = sum(p for _, p, _ in ROWS)
WORLD = num(row("World", 2024)["energy_twh"]) / (num(row("World", 2024)["population"]) / 1e9) / HOURS_2024
CUT = 12.0
assert len(ROWS) == 210 and abs(TOTAL - 8.156) < 0.001 and abs(WORLD - 2.294) < 0.001
below = sum(p for _, p, k in ROWS if k < WORLD) / TOTAL
assert abs(below - 0.614) < 0.001                     # 61 percent of the people live below the world mean
half, used, mid = 0.0, 0.0, ""
for name, p, k in ROWS:
    if half < TOTAL / 2:
        half, used, mid = half + p, used + p * k, name
assert mid == "Indonesia" and abs(used / sum(p * k for _, p, k in ROWS) - 0.133) < 0.001
# the label of a country: the point (population axis, kW) of the foot of its label, joined to the top of its bar
TAGS = {"Nigeria": (0.8, 1.0), "Pakistan": (1.9, 1.15), "India": (2.9, 1.15), "Indonesia": (3.4, 3.4),
        "Vietnam": (4.2, 4.3), "Brazil": (4.9, 3.4), "China": (6.2, 4.2), "United States": (7.0, 9.6)}

ALT = ("Bars side by side across the width, one for each country, sorted from the lowest power per person on "
       "the left to the highest on the right. The horizontal axis is the population, 0 to 8 billion; the "
       "vertical axis is the power per person in kilowatts, 0 to 12. The bars stay below 1 kW for the first "
       "3.5 billion people, among them Nigeria, Pakistan and the wide bar of India, then rise through "
       "Indonesia, Vietnam and Brazil, between 1.2 and 1.7 kW. The wide bar of China stands at about 3.5 kW, "
       "and the United States at about 8.4 kW near the right end. A dashed level line at 2.29 kW is labelled "
       "world mean. The bar of Vietnam is in a second colour.")


@figure("b2-01-population", size=(5.0, 2.8), aspect="auto", alt=ALT)
def population(c):
    ph.plot_frame(c, 0, 8.4, 0, 13.0, x="N", y="p", xunit="10^9", yunit="kW", xticks=[0, 2, 4, 6, 8],
                  yticks=[0, 3, 6, 9, 12], grid=False)
    x = 0.0
    for name, p, k in ROWS:
        h = min(k, CUT)
        col = "series2" if name == "Vietnam" else "series1"
        c.region([(x, 0), (x + p, 0), (x + p, h), (x, h)], color=col, k=0.6,
                 edge=col if p > 0.1 or name == "Vietnam" else None, width=0.3)
        if name in TAGS:
            c.segment((x + p / 2, h), TAGS[name], width=0.4)
            c.text(TAGS[name], name, pos="above")
        x += p
    c.segment((0, WORLD), (8.4, WORLD), color="ink", dash="dashed", width=0.6)
    c.text((0.1, WORLD), "world mean", pos="above right")
