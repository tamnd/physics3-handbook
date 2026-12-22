"""F1, Chapter 2, fig:oom-ladder-time. The ladder of times on a log axis from 10^-25 s to 10^18 s: the life of the top
quark [@navas2024], light crossing an atom, a period of green light, a heartbeat, a day, a year, a human life and the
age of the universe [@planck2020].
"""

import math

from phb.figlib import FULL, figure

from _f1_02 import TIMES, ladder

LO, HI, DEC = -25, 18, 0.11
ROW = {"top quark": 0, "light across an atom": 1, "green light": 0, "heartbeat": 0, "day": 0, "year": 1,
       "human life": 2, "age of the universe": 0}
assert [round(math.log10(v)) for _, v in TIMES] == [-24, -18, -15, 0, 5, 7, 9, 18]

ALT = ("A horizontal log axis of times in seconds, with a tick at each power of ten and numbers every fifth power from "
       "10 to the minus 25 to 10 to the 15. Eight dots on the axis carry stems of three heights with names: top quark "
       "near 10 to the minus 24, light across an atom near 10 to the minus 18, green light near 10 to the minus 15, "
       "heartbeat near 1, day near 10 to the 5, year near 10 to the 7.5, human life near 10 to the 9.4, and age of "
       "the universe near 10 to the 17.6.")


@figure("f1-02-ladder-time", size=(FULL, 1.35), alt=ALT)
def ladder_time(c):
    # centred, these names would meet the label or the stem to their left
    side = {"light across an atom": "above right", "green light": "above right"}
    ladder(c, LO, HI, DEC, 5, [(v, n, ROW[n], None, side.get(n, "above")) for n, v in TIMES], unit="s",
           rows=(0.22, 0.45, 0.68))
