"""B2, Chapter 4, fig:pwp-combined, Section 4. The flows of a combined-cycle plant with one OGT5-4000F, in MW, drawn
to scale: the gas burnt, 329 MW / 0.41 = 802 MW (refs/omterra2026ogt5); the work of the gas turbine, 329 MW; its
exhaust, 473 MW; the heat that the heat recovery steam generator takes in when it cools the exhaust, 724 kg/s of
nitrogen, from 599 °C to 90 °C, 551 kJ/kg by the JANAF tables (refs/chase1998), 399 MW; the stack, 74 MW; the work of
the steam turbine, 485 - 329 = 156 MW (the plant of the maker gives 485 MW); the condenser, 243 MW (ex:pwp-combined).
The asserts check the numbers of the example."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_sankey import Bands  # noqa: E402

from phb.figlib import figure  # noqa: E402

FUEL = 329 / 0.41
EXH = FUEL - 329
h872 = 15.046   # JANAF nitrogen, H - H(298.15 K) in kJ/mol, between the rows of 800 K and 900 K
h872 = 15.046 + (872.15 - 800) / 100 * (18.223 - 15.046)
h363 = 0.054 + (363.15 - 300) / 100 * (2.971 - 0.054)
HRSG = 724 * (h872 - h363) / 0.0280134 / 1000
ST = 485 - 329
COND = HRSG - ST
STACK = EXH - HRSG
assert round(FUEL) == 802 and round(EXH) == 473 and round(HRSG) == 399 and round(STACK) == 74
assert round(COND) == 243 and round(485 / FUEL, 3) == 0.604 and round(HRSG / EXH, 2) == 0.84

K = 0.0021                     # drawing units for one MW
NW = 0.07
TOP = 2.3
XG, XH, XS = 1.0, 2.0, 3.0     # the nodes: gas turbine, boiler, steam turbine
X1, X2 = 3.9, 4.2              # where the ribbons end and where the arrows end
HT, ST_TOP = 1.36, 1.41        # the tops of the boiler and the steam turbine
ENDS = {"gt": 2.45, "st": 1.45, "cond": 0.95, "stack": 0.30}
LABEL = {"gt": "work, 329", "st": "work, 156", "cond": "condenser, 243", "stack": "stack, 74"}

ALT = ("A Sankey diagram drawn to scale, in megawatts. A broad band from the left, gas, 802, runs into a black bar, the "
       "gas turbine. From it a coloured band of 329 goes to the right to an arrow, work, 329, and a band of "
       "473, exhaust, runs down into a second bar, the boiler. From the boiler a band of 399, steam, runs to a third "
       "bar, the steam turbine, and a thin grey band of 74 runs to an arrow at the bottom right, stack, 74. From the "
       "steam turbine a coloured band goes to an arrow, work, 156, and a grey band to an arrow, condenser, "
       "243.")


def head(c, y, v, color):
    w = v * K
    c.region([(X1, y), (X2, y), (X2, y - w), (X1, y - w)], color=color, k=0.45, edge=color, width=0.25)
    c.region([(X2, y + 0.04), (X2 + 0.12, y - w / 2), (X2, y - w - 0.04)], color=color, k=0.45, edge=color,
             width=0.25)


@figure("b2-04-combined", size=(5.3, 2.5), aspect="equal", alt=ALT)
def combined(c):
    b = Bands(c, K, nw=NW)
    w = FUEL * K
    c.region([(0.2, TOP), (XG, TOP), (XG, TOP - w), (0.2, TOP - w)], color="series2", k=0.45, edge="series2",
             width=0.25)
    c.text((0.6, TOP - w / 2), "gas, 802", pos="center")
    b.node(XG, TOP, FUEL)
    c.text((XG + NW / 2, TOP - w - 0.05), "gas turbine", pos="below")
    # the work of the gas turbine and its exhaust
    b.ribbon(XG + NW, TOP, X1, ENDS["gt"], 329, "series1")
    y_exh = TOP - 329 * K
    b.ribbon(XG + NW, y_exh, XH, HT, EXH, "series2", k=0.7)
    c.text((1.5, (y_exh + HT) / 2 - EXH * K / 2), "exhaust, 473", pos="center")
    b.node(XH, HT, EXH)
    c.text((XH + NW / 2, HT + 0.05), "boiler", pos="above")
    # the steam and the stack
    b.ribbon(XH + NW, HT, XS, ST_TOP, HRSG, "series2", k=0.8)
    c.text((2.53, (HT + ST_TOP) / 2 - HRSG * K / 2), "steam, 399", pos="center")
    b.ribbon(XH + NW, HT - HRSG * K, X1, ENDS["stack"], STACK, "muted")
    b.node(XS, ST_TOP, HRSG)
    c.text((XS + NW / 2, ST_TOP + 0.05), "steam turbine", pos="above")
    # the work of the steam turbine and the condenser
    b.ribbon(XS + NW, ST_TOP, X1, ENDS["st"], ST, "series1")
    b.ribbon(XS + NW, ST_TOP - ST * K, X1, ENDS["cond"], COND, "muted")
    for name, v, color in (("gt", 329, "series1"), ("st", ST, "series1"), ("cond", COND, "muted"),
                           ("stack", STACK, "muted")):
        head(c, ENDS[name], v, color)
        c.text((X2 + 0.16, ENDS[name] - v * K / 2), LABEL[name], pos="right")
