"""F1, Chapter 12, fig:san-gimli. The fuel of the Air Canada Boeing 767 at Montreal on 23 July 1983 (lockwood1985,
pp. 41-42, through _f1_12): the minimum of the flight plan, 22 300 kg; the fuel on board as the crew computed it,
13 597 in the tanks and 8703 added, taken as kilograms but in pounds; and the same fuel in kilograms, 6180 and 3960,
10 140 kg in all. The lower part of each of the last two bars is the fuel in the tanks, the upper part the fuel added.
"""

from phb.figlib import WIDE, figure, style, tint

from _f1_01 import Frame, big
from _f1_12 import ADD_KG, ADD_LB, IN_KG, NEED, ON_BOARD_LB

ALT = ("Three vertical bars of fuel against an axis in thousands of kilograms from 0 to 25. The first bar, the "
       "minimum of the flight plan, reaches 22 300 kg. The second bar, the fuel on board as the crew computed it, "
       "also reaches 22 300; its lower part, 13 597, was in the tanks and its upper part, 8703, was added, and a note "
       "says these were pounds. The third bar, in the accent, is the same fuel in kilograms and reaches only 10 140 "
       "kg, with 6180 in the tanks and 3960 added. A dashed line at 22 300 runs across the graph.")

BW = 0.32


def bar(c, f, x, y0, y1, fill, color="ink", dash="solid"):
    a, b = f(x - BW, y0), f(x + BW, y1)
    c.path([a, (b[0], a[1]), b, (a[0], b[1])], color=color, width=style.VECTOR, closed=True, fill=fill, dash=dash)


@figure("f1-12-gimli", size=(WIDE, 2.8), alt=ALT)
def gimli(c):
    f = Frame(c, (0.4, 3.6), (0.0, 25.0), (0.5, 0.45, 3.45, 2.45))
    f.axes(ylabel="fuel (1000 kg)", xticks=[], yticks=[0, 5, 10, 15, 20, 25], grid=False)
    for y in (5, 10, 15, 20, 25):
        f.hline(y)
    need, tanks, add = NEED / 1e3, ON_BOARD_LB / 1e3, ADD_LB / 1e3
    kin, kadd = IN_KG / 1e3, ADD_KG / 1e3
    bar(c, f, 1, 0, need, tint("muted", 0.8))
    bar(c, f, 2, 0, tanks, tint("muted", 0.8), dash="dashed")
    bar(c, f, 2, tanks, tanks + add, tint("muted", 0.92), dash="dashed")
    bar(c, f, 3, 0, kin, tint("accent", 0.7), color="accent")
    bar(c, f, 3, kin, kin + kadd, tint("accent", 0.88), color="accent")
    f.hline(need, color="ink", width=style.CTRL, dash="dashed", x0=0.4, x1=3.6)
    c.text(f(1, need), big(round(NEED)), pos="above", gap=3)
    c.text(f(2, tanks / 2), big(round(ON_BOARD_LB)), pos="center")
    c.text(f(2, tanks + add / 2), big(round(ADD_LB)), pos="center")
    c.text(f(3, kin / 2), big(round(IN_KG, -1)), pos="center")
    c.text(f(3, kin + kadd / 2), big(round(ADD_KG, -1)), pos="center")
    c.text(f(3, kin + kadd), big(round(IN_KG + ADD_KG, -1)), pos="above", gap=3, color="accent")
    c.text(f(2, need), "pounds, not kg", pos="above", gap=3)
    for x, words in ((1, "needed"), (2, "as computed"), (3, "true, in kg")):
        c.text(f(x, 0), words, pos="below", gap=4)
    c.text(f(3.4, kin / 2), "in the tanks", pos="right", gap=0)
    c.text(f(3.4, kin + kadd / 2), "added", pos="right", gap=0)
