"""F1, Chapter 2, fig:oom-ladder-energy. The ladder of energies on a log axis from 10^-19 J to 10^44 J: a photon of
green light, a food calorie, the food of a day, the Trinity test [@selby2021], the Sun in one second
[@williams2024sun] and a supernova.
"""

import math

from phb.figlib import FULL, figure

from _f1_02 import ENERGIES, ladder

LO, HI, DEC = -20, 45, 0.072
ROW = {"photon of green light": 0, "food calorie": 0, "food of a day": 1, "Trinity": 0, "Sun in one second": 0,
       "supernova": 1}
assert [round(math.log10(v)) for _, v in ENERGIES] == [-18, 4, 7, 14, 27, 44]

ALT = ("A horizontal log axis of energies in joules, with a tick at each power of ten and numbers every tenth power "
       "from 10 to the minus 20 to 10 to the 40. Six dots on the axis carry stems with names: photon of green light "
       "near 10 to the minus 18.4, food calorie near 10 to the 3.6, food of a day at 10 to the 7, Trinity near 10 to "
       "the 14, Sun in one second near 10 to the 26.6 and supernova at 10 to the 44.")


@figure("f1-02-ladder-energy", size=(FULL, 1.25), alt=ALT)
def ladder_energy(c):
    side = {"food calorie": "above left"}     # centred, these words would meet the stem of the food of a day
    ladder(c, LO, HI, DEC, 10, [(v, n, ROW[n], None, side.get(n, "above")) for n, v in ENERGIES], unit="J",
           rows=(0.22, 0.45))
