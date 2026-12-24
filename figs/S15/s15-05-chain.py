"""S15, Chapter 5, fig:pwr-chain (ex:pwr-chain), the still version of the moving figure pwr-sankey. The Sankey
diagram of a coal power station (eta = 0.42), the power lines (0.95) and the motor of ex:pwr-motor (0.654), for one
lift (CH_* of _s15_05b.py): 751.88 J of chemical energy of the coal; 436.09 J wasted at the station, 15.79 J in the
lines and 103.8 J in the motor; 196.2 J (26 %) ends as U_g of the load. Drawn to scale with sankey_chain of
_s15_05b.py, 0.00133 units for each joule, so the thin band of the lines is 0.021 units wide.
"""

from _s15_05b import CH_COAL, CH_ETA, CH_WLINE, CH_WMO, CH_WST, MO_UG, sankey_chain

from phb.figlib import figure

S = 0.00133
XS = (0.8, 1.95, 2.55)          # where the station, the lines and the motor split off their waste
assert round(CH_COAL) == 752 and round(CH_WST) == 436 and f"{CH_WLINE:.1f}" == "15.8"
assert round(CH_WMO) == 104 and round(MO_UG) == 196 and round(100 * CH_ETA) == 26

ALT = ("A Sankey diagram drawn as broad bands. A band 752 J wide enters from the left, marked chemical energy of "
       "the coal. At the power station a band of 436 J bends down as thermal energy, and a narrower grey band of "
       "electrical energy runs on. At the power lines a very thin band of 15.8 J bends down. At the motor a band "
       "of 104 J bends down. The rest, U_g = 196 J or 26 %, runs on to an arrow head on the right. The names of "
       "the three machines stand above the band where each one splits off its waste.")


@figure("s15-05-chain", size=(5.0, 2.2), alt=ALT)
def chain_fig(c):
    steps = [(XS[0], CH_WST, "elec", "Eth"), (XS[1], CH_WLINE, "elec", "Eth"), (XS[2], CH_WMO, "Ug", "Eth")]
    tip, tips = sankey_chain(c, (0.0, 0.0), CH_COAL, steps, S, 3.2, 0.75, "chem")
    w = S * CH_COAL
    for x, words in zip(XS, ("power station", "power lines", "motor")):
        c.text((x, w + 0.06), words, pos="above")
    c.text((-0.08, w / 2 + 0.1), "chemical energy", pos="left")
    c.label((-0.08, w / 2 - 0.1), r"\text{of the coal, } 752\,\mathrm{J}", pos="left")
    c.label((tip[0] + 0.08, tip[1] + 0.1), r"U_g = 196\,\mathrm{J}", pos="right")
    c.label((tip[0] + 0.08, tip[1] - 0.1), r"(26\,\%)", pos="right")
    for (x, y), val in zip(tips, (r"436\,\mathrm{J}", r"15.8\,\mathrm{J}", r"104\,\mathrm{J}")):
        c.label((x, y - 0.02), val, pos="below")
    c.text((tips[0][0] - 0.45, tips[0][1] + 0.12), "thermal energy", pos="left")
