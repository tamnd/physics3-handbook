"""Q2, Chapter 12, fig:vwk-ex-ions. The error of the formula with one free charge for ions with two electrons.
"""

import os
import sys

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_12b import near  # noqa: E402

ER = 13.605693
# the two ionization energies in eV of the last two electrons, NIST Atomic Spectra Database (kramida2026)
MEAS = {2: 24.5874 + 54.4178, 3: 75.6401 + 122.4544, 4: 153.8962 + 217.7186, 5: 259.3715 + 340.2260, 6: 392.0905 + 489.9932,
        7: 552.0673 + 667.0461, 8: 739.3268 + 871.4098}
GAP = {z: e - 2 * (z - 5 / 16) ** 2 * ER for z, e in MEAS.items()}
assert near(MEAS[2], 79.0, 0.01) and near(MEAS[8], 1610.7, 0.05) and near(GAP[2], 1.52, 0.006) and near(GAP[8], 2.61, 0.01), GAP
NAMES = (r"\mathrm{He}", r"\mathrm{Li^+}", r"\mathrm{Be^{2+}}", r"\mathrm{B^{3+}}", r"\mathrm{C^{4+}}", r"\mathrm{N^{5+}}", r"\mathrm{O^{6+}}")
ALT = ("The error in electronvolts against the nuclear charge from 2 to 8. The dots are at 1.52 for helium, 1.56, 1.60, 1.69, 1.86, 2.15 and 2.61 "
       "for the ion of oxygen. They rise slowly at first and faster later.")


@figure("q2-12-ex-ions", size=(0.85 * FULL, 2.4), alt=ALT)
def ions(c):
    f = ph.Frame(c, (1.5, 8.5), (0, 3), box=(0, 0, 7.6, 3.6))
    f.axes("Z", "", r"\Delta E", "eV", xticks=range(2, 9), yticks=(0, 0.5, 1, 1.5, 2, 2.5, 3), over=(0.25, 0.2))
    for (z, g), name in zip(GAP.items(), NAMES, strict=True):
        c.point(f(z, g), color="accent")
        c.label(f(z, g), name, pos="above", gap=4)
