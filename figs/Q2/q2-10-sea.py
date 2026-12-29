"""Q2, Chapter 10, fig:idp-sea. Electrons in a box of metal, and how their energies are shared.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_10 import near  # noqa: E402

HBAR, ME, EV, KB = 1.054572e-34, 9.109384e-31, 1.602177e-19, 1.380649e-23
NE = 8960 / 1.055e-25
TOP = HBAR ** 2 / (2 * ME) * (3 * math.pi ** 2 * NE) ** (2 / 3) / EV
assert near(NE / 1e28, 8.49, 0.005) and near(TOP, 7.0, 0.05) and near(TOP * EV / KB, 82000, 600)
KT = KB * 1300 / EV
ALT = ("Picture a: a box with steep walls. Closely spaced lines fill it from the bottom up to the energy E F, and a few pale lines lie "
       "above. Picture b: the number of states grows like the square root of the energy. The region below 7.0 electronvolts "
       "is shaded and ends in a steep edge. A dashed line for 1300 kelvin follows it and rounds the edge a little, within "
       "about half an electronvolt.")


@figure("q2-10-sea", size=(FULL, 2.3), panels=2, share=True, alt=ALT)
def sea(a, b):
    a.region([(0, 0), (3.2, 0), (3.2, 2.1), (0, 2.1)], color="accent")
    for k in range(1, 22):
        a.segment((0, 0.1 * k), (3.2, 0.1 * k), color="accent", width=style.GRID)
    for k in range(22, 29):
        a.segment((0, 0.1 * k), (3.2, 0.1 * k), color="light", width=style.GRID)
    a.path([(-0.5, 3.0), (0, 3.0), (0, 0), (3.2, 0), (3.2, 3.0), (3.7, 3.0)], color="ink", width=style.CURVE)
    a.label((3.2, 2.1), r"E_\mathrm{F}", pos="right", gap=5)
    g = ph.Frame(b, (0, 9), (0, 3.3), box=(0, 0, 4.4, 3.0))
    pts = [g(TOP * i / 100, math.sqrt(TOP * i / 100)) for i in range(101)]
    b.region([*pts, g(TOP, 0)], color="accent")
    g.axes("E", r"\text{electrons}", "eV", "", xticks=range(0, 9, 2), yticks=(), over=(0.12, 0.3), grid=False)
    b.path([*pts, g(TOP, 0)], color="accent", width=style.CURVE)
    b.path([g(9 * i / 300, math.sqrt(9 * i / 300) / (math.exp((9 * i / 300 - TOP) / KT) + 1)) for i in range(301)], color="ink",
           width=style.AXIS, dash="dashed")
    a.caption, b.caption = "a box of metal", "the shared energies"
