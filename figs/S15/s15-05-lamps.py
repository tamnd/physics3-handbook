"""S15, Chapter 5, fig:pwr-lamps (sec:pwr-efficiency). The Sankey diagrams of two lamps, for each 100 J of
electrical energy, drawn to scale with sankey_chain of _s15_05b.py, 0.007 units for each joule. (a) A filament lamp:
8 J of light and 92 J of thermal energy (urone2022 gives 5 W of light from 60 W, 8.3 %; doe2007 gives 8 %). (b) An
LED lamp: 20 J of light and 80 J of thermal energy, the middle of the range 15 % to 25 % of doe2007.
"""

from _s15_05b import FIL_DRAW, LED_ETA, sankey_chain

from phb.figlib import figure

S = 0.007
assert FIL_DRAW == 8 and round(100 * LED_ETA) == 20

ALT = ("Two Sankey diagrams drawn as broad bands. (a) Filament lamp: a grey band 100 J wide enters from the left, "
       "marked electrical energy. A thin band of light, 8 J, runs straight on to an arrow head on the right, and a "
       "broad band of thermal energy, 92 J, bends down to an arrow head at the bottom. (b) LED lamp: the same band "
       "of 100 J splits into a band of light of 20 J, straight on, and a band of thermal energy of 80 J, bent "
       "down.")


def lamp(c, light):
    w = S * 100
    tip, (tth,) = sankey_chain(c, (0.0, 0.0), 100, [(0.55, 100 - light, "light", "Eth")], S, 1.15, 0.55, "elec")
    c.text((0.0, w + 0.08), "electrical energy", pos="above right")
    c.label((-0.08, w / 2), r"100\,\mathrm{J}", pos="left")
    c.text((tip[0] + 0.06, tip[1] + 0.1), "light", pos="right")
    c.label((tip[0] + 0.06, tip[1] - 0.1), rf"{light:.0f}\,\mathrm{{J}}", pos="right")
    c.text((tth[0] + 0.42, tth[1] + 0.2), "thermal energy", pos="right")
    c.label((tth[0] + 0.42, tth[1] + 0.0), rf"{100 - light:.0f}\,\mathrm{{J}}", pos="right")


@figure("s15-05-lamps", size=(5.0, 1.8), panels=2, ratios=(1, 1), alt=ALT)
def lamps_fig(a, b):
    a.caption = "filament lamp"
    lamp(a, FIL_DRAW)
    b.caption = "LED lamp"
    lamp(b, 100 * LED_ETA)
