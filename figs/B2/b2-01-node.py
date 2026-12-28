"""B2, Chapter 1, fig:enu-node, Section 4 (flows), ex:enu-node. The node of the fuel power stations of Vietnam in 2023,
to scale, from FLOW of _b2_01.py (data/B2/vietnam-balance): coal 397.3, gas 52.9, biomass 13.6 and oil 7.4 TWh enter,
471.2 in all; 154.6 TWh of electricity leaves at the right, and 316.6 TWh of rejected energy turns up. The moving
figure interactive/enu-sankey draws the same node for an efficiency set by the reader; at 0.328 it is this picture."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_01 import COLOR, FLOW  # noqa: E402
from _b2_sankey import Bands  # noqa: E402

from phb.figlib import figure  # noqa: E402

IN = FLOW["plants_in"]
ORDER = ("coal", "gas", "biomass", "oil")
FUEL, EL = sum(IN.values()), FLOW["plants_out"]
assert [round(IN[s], 1) for s in ORDER] == [397.3, 52.9, 13.6, 7.4]
assert round(FUEL, 1) == 471.2 and round(EL, 1) == 154.6 and round(FUEL - EL, 1) == 316.6
assert round(EL / FUEL, 3) == 0.328
K, GAP, X0, XN, X1, Y0, TOP = 1 / 200, 0.16, 0.0, 1.6, 3.3, 2.5, 3.0
NAMES = {"coal": "coal", "gas": "gas", "biomass": "biomass", "oil": "oil"}

ALT = ("A Sankey diagram of one node, drawn to scale, in terawatt-hours. Four bands enter at the left: coal 397.3, "
       "gas 52.9, biomass 13.6 and oil 7.4. They join at a black bar labelled power stations 471.2. A band of "
       "electricity, 154.6, leaves at the right, and a grey band of rejected energy, 316.6, turns up. The words "
       "efficiency 0.328 stand under the electricity.")


@figure("b2-01-node", size=(4.4, 2.6), aspect="equal", alt=ALT)
def node(c):
    b = Bands(c, K)
    y, yin = Y0, Y0
    for s in ORDER:
        b.node(X0 - b.nw, y, IN[s])
        b.ribbon(X0, y, XN, yin, IN[s], COLOR[s])
        c.text((X0 - b.nw - 0.05, y - IN[s] * K / 2), f"{NAMES[s]} {IN[s]:.1f}", pos="left")
        y -= IN[s] * K + GAP
        yin -= IN[s] * K
    b.node(XN, Y0, FUEL)
    c.text((XN + b.nw / 2, Y0 + 0.03), f"power stations {FUEL:.1f}", pos="above left")
    xr = b.turn_up(XN + b.nw, Y0, FUEL - EL, TOP)
    c.text((xr, TOP + 0.02), f"rejected {FUEL - EL:.1f}", pos="above")
    ye = Y0 - (FUEL - EL) * K
    b.ribbon(XN + b.nw, ye, X1, ye, EL, COLOR["electricity"])
    c.text((X1 + 0.05, ye - EL * K / 2), f"electricity {EL:.1f}", pos="right")
    c.text(((XN + X1) / 2 + 0.1, ye - EL * K - 0.05), f"efficiency {EL / FUEL:.3f}", pos="below")
    c.text((X0 - 1.3, TOP + 0.1), "Vietnam 2023, TW h", pos="right")
