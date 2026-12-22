"""F1, Chapter 2, fig:oom-ladder-mass. The ladder of masses on a log axis from 10^-31 kg to 10^43 kg: the electron, the
proton, a grain of sand, a person, the Earth, the Sun [@williams2026; @williams2024sun] and the Milky Way with its dark
matter [@blandhawthorn2016], with a brace over the factor of about 10^20 from the proton to the grain of sand.
"""

import math

from phb.figlib import FULL, figure

from _f1_02 import MASSES, ladder

LO, HI, DEC = -31, 43, 0.063
ROW = {"electron": 1, "proton": 0, "grain of sand": 0, "person": 1, "Earth": 0, "Sun": 1, "Milky Way": 0}
RATIO = MASSES[2][1] / MASSES[1][1]
assert [round(math.log10(v)) for _, v in MASSES] == [-30, -27, -7, 2, 25, 30, 42] and round(math.log10(RATIO)) == 20

ALT = ("A horizontal log axis of masses in kilograms, with a tick at each power of ten and numbers every tenth power "
       "from 10 to the minus 30 to 10 to the 40. Seven dots on the axis carry stems with names: electron near 10 to "
       "the minus 30, proton near 10 to the minus 27, grain of sand near 10 to the minus 7, person near 10 to the 2, "
       "Earth near 10 to the 25, Sun near 10 to the 30 and Milky Way near 10 to the 42. Below the axis, a brace from "
       "the proton to the grain of sand is marked 10 to the 20.")


@figure("f1-02-ladder-mass", size=(FULL, 1.55), alt=ALT)
def ladder_mass(c):
    x = ladder(c, LO, HI, DEC, 10, [(v, n, ROW[n], None) for n, v in MASSES], unit="kg", rows=(0.22, 0.45),
               numbers=range(-30, 41, 10))
    c.brace((x(MASSES[2][1]), -0.32), (x(MASSES[1][1]), -0.32), label="10^{20}")
