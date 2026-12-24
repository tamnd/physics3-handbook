"""F1, Chapter 11, fig:phe-ladder. The energy for each kilogram of nine stores of energy (_f1_11.LADDER), one row
each, on one log axis from 1e2 to 1e17 J/kg. The dashed lines are 1 eV for each 10 u (eq:phe-chem-rule,
_f1_11.E_EV_10U) and 1 MeV for each 1 u. The moving figure phe-energy-ladder is built on this figure.
"""

import math

from phb.figlib import FULL, figure, style

from _f1_01 import pow10
from _f1_11 import E_EV_10U, LADDER

X0, X1, LO, HI = 1.75, 5.0, 2, 17                  # the axis in inches and in powers of ten
XN = 1.62                                          # the right end of the names
Y_AXIS, Y0, DY = 0.3, 0.55, 0.27                   # the axis and the rows
NAME = {"car": "a car at 100 km/h", "lift": "lifted by 1 km", "cell": "an AA cell", "tnt": "TNT", "butter": "butter",
        "petrol": "petrol", "fission": "fission of uranium 235", "fusion": "hydrogen to helium",
        "mc2": "all of the mass, $mc^{2}$"}

ALT = ("Nine rows, one for each store of energy, with its name at the left and a dot on a log axis of the energy for each kilogram, from 10 "
       "to the 2 to 10 to the 17 joules per kilogram. From the bottom row up: a car at 100 km/h, near 400; lifted by "
       "1 km, near 10 000; an AA cell, near 500 000; TNT, near 4 million; butter, 30 million; petrol, 43 million; "
       "fission of uranium 235, near 10 to the 14; hydrogen to helium, 6 times 10 to the 14; and all of the mass, m c "
       "squared, 9 times 10 to the 16. A dashed upright line near 10 to the 7, marked 1 eV per 10 u, runs past the "
       "chemical rows. A second dashed line near 10 to the 14, marked 1 MeV per 1 u, runs past the nuclear rows.")


def x_of(e: float) -> float:
    return X0 + (math.log10(e) - LO) * (X1 - X0) / (HI - LO)


@figure("f1-11-ladder", size=(FULL, 3.15), alt=ALT)
def ladder(c):
    top = Y0 + DY * (len(LADDER) - 1) + 0.2
    c.path([(X0, Y_AXIS), (X1 + 0.15, Y_AXIS)], color="ink", width=style.AXIS, arrow="->", layer=0)
    for k in range(LO, HI + 1):
        c.tick((x_of(10.0**k), Y_AXIS), (0, 1))
        if (k - LO) % 3 == 0:
            c.label((x_of(10.0**k), Y_AXIS), pow10(k), pos="below", gap=2.6)
            c.path([(x_of(10.0**k), Y_AXIS), (x_of(10.0**k), top)], color="light", width=style.GRID, layer=0)
    c.text((X1 + 0.15, Y_AXIS - 0.25), "J/kg", pos="left")
    for e, words in ((E_EV_10U, "1 eV per 10 u"), (1e7 * E_EV_10U, "1 MeV per 1 u")):
        c.path([(x_of(e), Y_AXIS), (x_of(e), top)], color="muted", width=0.8, dash="dashed", layer=0)
        c.text((x_of(e), top), words, pos="above", gap=3)
    for i, (key, _, e) in enumerate(LADDER):
        y = Y0 + DY * i
        c.path([(X0, y), (X1, y)], color="light", width=style.GRID, layer=0)
        c.point((x_of(e), y), color="accent" if key == "mc2" else "ink", r=2.2)
        c.text((XN, y), NAME[key], pos="left", gap=0)
