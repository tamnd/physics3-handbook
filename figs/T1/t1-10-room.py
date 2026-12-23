"""T1, Chapter 10, fig:fre-room. Who pays for the work, in a room at a fixed temperature.

(a) One mole of an ideal gas from 10 bar to 1 bar at 298.15 K: its energy is fixed, the room gives 5.71 kJ of heat and
5.71 kJ come out as work. (b) A kilogram of water from 80 °C to 20 °C in a room at 20 °C: it gives up 251.2 kJ, its
entropy falls by 779 J/K, so 228.5 kJ go to the room and 22.7 kJ are work. The widths of the bands of a panel are to
one scale. Asserted: these numbers.
"""

import math

from _t1_10 import C_WATER, GREY, PALE, SOFT, T_ROOM, W_GAS, ZERO, available, band, rect

from phb.figlib import FULL, figure, style

GIVEN = C_WATER * 60 / 1000
FALL = C_WATER * math.log((80 + ZERO) / T_ROOM) / 1000
ROOM = T_ROOM * FALL
assert round(W_GAS, 2) == 5.71 and round(GIVEN, 1) == 251.2 and round(1000 * FALL) == 779
assert round(ROOM, 1) == 228.5 and round(GIVEN - ROOM, 1) == 22.7 == round(available(80), 1)

ALT = ("Two drawings, each with a body above and the room below. (a) One mole of gas, whose energy stays the same. A "
       "band of 5.71 kilojoules of heat rises from the room into the gas, and a band of the same width, 5.71 "
       "kilojoules of work, leaves it to the right. (b) One kilogram of water that gives up 251.2 kilojoules. A wide "
       "band of 228.5 kilojoules of heat goes down into the room, and a thin one of 22.7 kilojoules of work leaves to "
       "the right.")


def frame(c, name, note):
    rect(c, 0, 1.15, 1.3, 1.75, PALE, width=style.VECTOR)
    c.text((0.65, 1.56), name, pos="center")
    c.text((0.65, 1.32), note, pos="center", size="footnotesize")
    rect(c, 0, 0, 1.3, 0.4, GREY, width=style.VECTOR)
    c.text((0.65, 0.2), "room", pos="center")


@figure("t1-10-room", size=(FULL, 2.35), panels=2, share=True, alt=ALT)
def room(a, b):
    frame(a, "gas", "energy fixed")
    band(a, (0.45, 0.4), (0.45, 1.13), 0.3, SOFT)
    band(a, (1.3, 1.45), (1.95, 1.45), 0.3, SOFT)
    a.label((0.66, 0.76), r"5.71\,\mathrm{kJ}", pos="right", gap=2, size="small")
    a.label((1.5, 1.2), r"5.71\,\mathrm{kJ}", pos="right", gap=0, size="small")
    a.text((1.5, 1.7), "work", pos="right", gap=0, size="small")
    a.caption = "gas that expands"
    k = 0.4 / GIVEN
    frame(b, "water", "gives up 251.2 kJ")
    band(b, (0.45, 1.15), (0.45, 0.42), k * ROOM, SOFT)
    band(b, (1.3, 1.45), (1.95, 1.45), k * (GIVEN - ROOM), SOFT)
    b.label((0.71, 0.76), r"228.5\,\mathrm{kJ}", pos="right", gap=2, size="small")
    b.label((1.5, 1.2), r"22.7\,\mathrm{kJ}", pos="right", gap=0, size="small")
    b.text((1.5, 1.7), "work", pos="right", gap=0, size="small")
    b.caption = "water that cools"
