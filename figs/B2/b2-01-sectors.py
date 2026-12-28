"""B2, Chapter 1, fig:enu-sectors, Section 4 (flows). The final energy of Vietnam in 2023 by sector and by carrier, in
TWh, from the balance of the UNSD (data/B2/vietnam-balance) through bal() of _b2_01.py: industry 444.5, transport
178.2, households 123.5 and other 80.5 (agriculture, commerce and other consumers), 826.6 in all. Coal joins coal and
coal products, oil crude and products. Non-energy use, 31.0, is left out."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_01 import COLOR, FUELS, SECTORS, bal  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

CARRIERS = ("coal", "oil", "gas", "biomass", "electricity")
COLS = {**FUELS, "electricity": ("electricity",)}
ROWS = ("industry", "transport", "households", "other")
PART = {r: {k: sum(bal(f, *COLS[k]) for f in SECTORS[r]) for k in CARRIERS} for r in ROWS}
TOT = {r: sum(PART[r].values()) for r in ROWS}
assert [round(TOT[r], 1) for r in ROWS] == [444.5, 178.2, 123.5, 80.5]
assert round(sum(TOT.values()), 1) == 826.6 and round(sum(PART[r]["electricity"] for r in ROWS), 1) == 252.0
assert round(PART["industry"]["electricity"], 1) == 125.2 and PART["transport"]["electricity"] == 0
NAMES = {"industry": "industry", "transport": "transport", "households": "homes", "other": "other"}
WORDS = {"coal": "coal", "oil": "oil", "gas": "gas", "biomass": "biomass", "electricity": "electricity"}

ALT = ("A bar chart of the final energy of Vietnam in 2023 in terawatt-hours, with an axis from 0 to 400. Four "
       "horizontal bars are split by carrier, with a legend above them: coal, oil, gas, biomass and electricity. "
       "Industry, 444.5, is about half coal, with a large part of electricity and smaller parts of biomass, oil "
       "and gas. Transport, 178.2, is almost all oil. Homes, 123.5, are mostly electricity, with oil and biomass. "
       "Other, 80.5, is about half electricity and a large part of oil.")


@figure("b2-01-sectors", size=(4.8, 2.4), aspect="auto", alt=ALT)
def sectors(c):
    ph.plot_frame(c, 0, 480, 0, 5.0, x="E", y="", xunit="TW\\,h", yunit="", xticks=[0, 100, 200, 300, 400],
                  yticks=[], grid=False)
    for i, r in enumerate(ROWS):
        y, x = 3.5 - i * 1.0, 0.0
        for k in CARRIERS:
            v = PART[r][k]
            if v > 0:
                c.region([(x, y - 0.3), (x + v, y - 0.3), (x + v, y + 0.3), (x, y + 0.3)], color=COLOR[k], k=0.45,
                         edge=COLOR[k], width=0.3)
            x += v
        c.text((-4, y), NAMES[r], pos="left")
        c.text((x + 3, y), f"{TOT[r]:.1f}", pos="right")
    for k, x in zip(CARRIERS, [10, 85, 150, 215, 320]):
        c.region([(x, 4.45), (x + 14, 4.45), (x + 14, 4.75), (x, 4.75)], color=COLOR[k], k=0.45, edge=COLOR[k],
                 width=0.3)
        c.text((x + 17, 4.6), WORDS[k], pos="right")
