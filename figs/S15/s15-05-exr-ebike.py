"""S15, Chapter 5, fig:pwr-exr-ebike (exr:pwr-ebike). The Sankey diagram of an electric bike for each 1000 J from
the socket (EB_* of _s15_05c.py): the charger keeps 90 %, the battery gives back 95 % and the motor turns 80 % into
work at the wheel. Drawn to scale with sankey_chain of _s15_05b.py, 0.00055 units for each joule. The bands of waste
carry no numbers, since they are the answers of the problem; the names and the efficiencies of the steps stand above
the band.
"""

from _s15_05b import sankey_chain
from _s15_05c import EB, EB_LOSS, EB_USE

from phb.figlib import figure

S = 0.00055
XS = (0.75, 1.75, 2.75)        # where the charger, the battery and the motor split off their waste
assert EB == [0.90, 0.95, 0.80] and [round(x) for x in EB_LOSS] == [100, 45, 171] and round(EB_USE) == 684

ALT = ("A Sankey diagram drawn as broad bands. A grey band marked 1000 J from the socket enters from the left. "
       "Above the band stand the charger, 90 %, the battery, 95 %, and the motor, 80 %. At each of them an amber "
       "band bends down, marked thermal energy at the first one. The band of the battery is the thinnest and the "
       "band of the motor the widest. The rest runs on to an arrow head on the right, marked work at the wheel.")


@figure("s15-05-exr-ebike", size=(4.6, 1.9), alt=ALT)
def ebike(c):
    steps = [(XS[0], EB_LOSS[0], "elec", "Eth"), (XS[1], EB_LOSS[1], "elec", "Eth"),
             (XS[2], EB_LOSS[2], "W", "Eth")]
    tip, tips = sankey_chain(c, (0.0, 0.0), 1000, steps, S, 3.25, 0.7, "elec")
    w = S * 1000
    for x, words, eta in zip(XS, ("charger", "battery", "motor"), (r"90\,\%", r"95\,\%", r"80\,\%")):
        c.label((x, w + 0.06), eta, pos="above")
        c.text((x, w + 0.3), words, pos="above")
    c.text((-0.08, w / 2 + 0.1), "from the socket", pos="left")
    c.label((-0.08, w / 2 - 0.1), r"1000\,\mathrm{J}", pos="left")
    c.text((tip[0] + 0.08, tip[1] + 0.1), "work at", pos="right")
    c.text((tip[0] + 0.08, tip[1] - 0.1), "the wheel", pos="right")
    c.text((tips[0][0] - 0.4, tips[0][1] + 0.12), "thermal energy", pos="left")
