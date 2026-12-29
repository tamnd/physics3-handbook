"""Q2, Chapter 10, fig:idp-opening. The first ionization energies of the first 54 elements, from data/Q1/nist-ionization.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_10 import ions, near  # noqa: E402

DATA = ions(54)
E = {s: e for _, s, e in DATA}
assert len(DATA) == 54 and near(E["Ne"], 21.565, 1e-3) and near(E["Na"], 5.139, 1e-3) and near(E["He"], 24.587, 1e-3)
ALT = ("Dots joined by a thin line show the ionization energy against the atomic number from 1 to 54. It starts at 13.6 "
       "electronvolts and has sharp peaks at helium with 24.6, neon with 21.6, argon with 15.8, krypton with 14.0 and xenon "
       "with 12.1. After each peak it falls at once to about 5 and climbs again. Neon and sodium are red.")


@figure("q2-10-opening", size=(FULL, 2.6), alt=ALT)
def opening(c):
    g = ph.Frame(c, (0, 55), (0, 25), box=(0, 0, 8.6, 3.4))
    g.axes("Z", "E", "", "eV", xticks=range(0, 51, 10), yticks=range(0, 26, 5), over=(0.15, 0.45))
    c.path([g(z, e) for z, _, e in DATA], color="muted", width=style.AXIS)
    for z, s, e in DATA:
        red = s in ("Ne", "Na")
        g.point(z, e, color="accent" if red else "ink", r=2.6 if red else 1.7)
        if s in ("He", "Ne", "Ar", "Kr", "Xe"):
            c.text(g(z, e), s, pos="above", size="footnotesize", gap=3.5, color="accent" if red else "ink")
    c.text(g(11, E["Na"]), "Na", pos="below", size="footnotesize", gap=3.5, color="accent")
