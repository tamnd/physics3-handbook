"""A1, Chapter 9, fig:die-binding. The binding energy per nucleon B/A against the mass number A, for the most tightly
bound nucleus of each A, from the Atomic Mass Evaluation 2020 (wang2021, huang2021) in data/A1/binding-energy; the
values that AME2020 marks as estimated are left out. Points mark helium 4, carbon 12, oxygen 16, iron 56 and
uranium 238. The program checks the numbers of the text: B/A is 7.07 MeV for helium 4 and 8.79 MeV for iron 56, the
largest B/A is at A = 56 to 62, and helium 4, carbon 12 and oxygen 16 stand above both of their neighbours.
"""

import os

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _a1_09 import DATA, rows

D = [r for r in rows(os.path.join(DATA, "binding-energy", "extract", "binding-energy-per-A.csv"))
     if not r["estimated"]]
A = np.array([r["A"] for r in D], dtype=float)
BA = np.array([r["binding_energy_per_nucleon_keV"] for r in D]) / 1e3
BY = {int(a): b for a, b in zip(A, BA, strict=True)}
assert round(BY[4], 2) == 7.07 and round(BY[56], 2) == 8.79
assert 56 <= A[np.argmax(BA)] <= 62
for a in (4, 12, 16):
    assert BY[a] > BY[a - 1] and BY[a] > BY[a + 1]
MARK = [(4, r"{}^{4}\mathrm{He}", "above", 5, 3), (12, r"{}^{12}\mathrm{C}", "below right", 12, 3),
        (16, r"{}^{16}\mathrm{O}", "above", 17, 6), (56, r"{}^{56}\mathrm{Fe}", "above", 56, 3),
        (238, r"{}^{238}\mathrm{U}", "above", 238, 3)]

ALT = ("A plot of the binding energy per nucleon, from 0 to 9 MeV, against the mass number from 0 to 250. The curve "
       "starts at zero for hydrogen 1, climbs steeply with sharp spikes at helium 4 (7.07 MeV), carbon 12 and oxygen "
       "16, and reaches a broad peak of 8.79 MeV at iron 56. Past the peak it falls slowly to 7.57 MeV at uranium "
       "238.")


@figure("a1-09-binding", size=(FULL, 2.6), aspect="auto", alt=ALT)
def binding(c):
    f = ph.Frame(c, (0, 250), (0, 9), box=(0, 0, 8.6, 3.6))
    f.axes("A", "B/A", "", r"\mathrm{MeV}", xticks=[0, 50, 100, 150, 200, 250], yticks=[0, 3, 6, 9], grid=False)
    f.curve((A, BA), color="accent", width=style.CURVE)
    for a, name, pos, at, gap in MARK:
        f.point(a, BY[a], color="ink")
        c.label(f(at, BY[a]), name, pos=pos, gap=gap)
