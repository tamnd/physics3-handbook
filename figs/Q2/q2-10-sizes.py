"""Q2, Chapter 10, fig:idp-sizes. The most frequent distance in the outermost level of the first 54 elements.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_10 import near  # noqa: E402
from _q2_10m import SIZES, atom, shells, top, wave  # noqa: E402

SIZE = [float(s.split(":")[0]) for s in SIZES]
NAME = {2: "He", 3: "Li", 10: "Ne", 11: "Na", 18: "Ar", 19: "K", 36: "Kr", 37: "Rb", 46: "Pd", 54: "Xe"}
FIELD, E = atom(3, shells()[3])
assert near(top(wave(0, E["2s"], FIELD)), SIZE[2], 0.01) and near(max(SIZE) / min(SIZE), 8, 0.1) and SIZES[45] == "1.07:4d"
ALT = ("The size in Bohr radii against the atomic number from 1 to 54. It is 1 for hydrogen and 0.55 for helium, jumps to 3.0 at "
       "lithium, falls to 0.7 at neon, jumps to 3.3 at sodium, falls to 1.3 at argon, jumps to 4.1 at potassium, falls "
       "to 1.5 at krypton, and jumps to 4.4 at rubidium. The alkali metals are red. Palladium drops to 1.1 out of the line.")


@figure("q2-10-sizes", size=(FULL, 2.6), alt=ALT)
def sizes(c):
    g = ph.Frame(c, (0, 55), (0, 5), box=(0, 0, 8.6, 3.4))
    g.axes("Z", "r/a_0", "", "", xticks=range(0, 51, 10), yticks=range(6), over=(0.15, 0.35))
    c.path([g(z, s) for z, s in enumerate(SIZE, 1)], color="muted", width=style.AXIS)
    for z, s in enumerate(SIZE, 1):
        red = NAME.get(z) in ("Li", "Na", "K", "Rb")
        g.point(z, s, color="accent" if red else "ink", r=2.6 if red else 1.7)
        if z in NAME:
            c.text(g(z, s), NAME[z], pos="above" if red else "below", color="accent" if red else "ink", gap=4)
