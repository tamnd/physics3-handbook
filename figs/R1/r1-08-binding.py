"""R1, Chapter 8, fig:emc-binding. The binding energy for each nucleon, B/A (eq:emc-binding), against the mass number
A, for the most tightly bound nuclide of each A among the measured masses of AME2020 [wang2021], from
data/Q1/ame2020/extract/ame2020.csv.

B = (Z m(1H) + N m_n - m) c^2 with m_u c^2 = 931.494 MeV. The marked nuclides: 2H 1.112, 3H 2.827, 4He 7.074,
56Fe 8.790, 62Ni 8.795 (the top), 92Kr 8.513, 141Ba 8.326 and 235U 7.591 MeV. The arrows show the fusion of 2H and
3H into 4He (Q = 17.589 MeV) and the fission of 235U into 141Ba and 92Kr (Q = 173.28 MeV), from eq:emc-q-binding.
"""

import csv
import os

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

MUC2 = 931.4941037                # MeV
_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.normpath(os.path.join(_HERE, "..", ".."))
DATA = os.path.join(_ROOT, "data/Q1/ame2020", "extract", "ame2020.csv")

with open(DATA, newline="", encoding="utf-8") as fh:
    ROWS = list(csv.DictReader(line for line in fh if not line.startswith("#")))
M_H = next(float(r["atomic_mass_micro_u"]) for r in ROWS if r["A"] == "1" and r["Z"] == "1") * 1e-6
M_N = next(float(r["atomic_mass_micro_u"]) for r in ROWS if r["A"] == "1" and r["Z"] == "0") * 1e-6

BA: dict = {}                     # (Z, A) -> B/A in MeV
for r in ROWS:
    z, n, a = int(r["Z"]), int(r["N"]), int(r["A"])
    if a >= 2:
        BA[(z, a)] = (z * M_H + n * M_N - float(r["atomic_mass_micro_u"]) * 1e-6) * MUC2 / a
BEST: dict = {}                   # A -> the largest B/A
for (z, a), v in BA.items():
    BEST[a] = max(v, BEST.get(a, 0.0))

MARK = {"2H": (1, 2), "3H": (1, 3), "4He": (2, 4), "56Fe": (26, 56), "62Ni": (28, 62), "92Kr": (36, 92),
        "141Ba": (56, 141), "235U": (92, 235)}
V = {k: BA[za] for k, za in MARK.items()}
assert round(V["4He"], 3) == 7.074 and round(V["62Ni"], 3) == 8.795 and round(V["235U"], 3) == 7.591
assert max(BEST.values()) == V["62Ni"]
Q_FUS = 4 * V["4He"] - 2 * V["2H"] - 3 * V["3H"]
Q_FIS = 141 * V["141Ba"] + 92 * V["92Kr"] - 235 * V["235U"]
assert round(Q_FUS, 3) == 17.589 and round(Q_FIS, 2) == 173.28

A_MAX = 250
ALT = ("A graph of the binding energy for each nucleon, in MeV from 0 to 9, against the mass number from 0 to 250. "
       "Small dots, one for each mass number, rise steeply from about 1 at hydrogen 2, through a high point at "
       "helium 4 near 7.1, to a broad top near 8.8 at iron 56 and nickel 62, and then fall slowly to 7.6 at "
       "uranium 235. Two arrows from hydrogen 2 and hydrogen 3 point up to helium 4 and are labelled fusion, 17.59 "
       "MeV. Two arrows from uranium 235 point up to barium 141 and krypton 92 and are labelled fission, 173.28 MeV.")

SYMBOL = {"2H": ("2", "H"), "3H": ("3", "H"), "4He": ("4", "He"), "56Fe": ("56", "Fe"), "62Ni": ("62", "Ni"),
          "92Kr": ("92", "Kr"), "141Ba": ("141", "Ba"), "235U": ("235", "U")}
NAMES = {k: "^{%s}\\mathrm{%s}" % SYMBOL[k] for k in MARK}
POS = {"2H": "right", "3H": "right", "4He": "above", "56Fe": "below", "62Ni": "above", "92Kr": "above",
       "141Ba": "above", "235U": "below"}


@figure("r1-08-binding", size=(FULL, 2.7), aspect="auto", alt=ALT)
def binding(c):
    f = ph.Frame(c, (0, A_MAX), (0, 9.5), box=(0.0, 0.0, 4.2, 2.1))
    f.axes(r"A", r"B/A", yunit="MeV", xticks=[0, 50, 100, 150, 200, 250], yticks=[0, 2, 4, 6, 8], grid=False)
    for a in sorted(BEST):
        if a <= A_MAX:
            f.point(a, BEST[a], color="ink", r=0.9)
    for k, (z, a) in MARK.items():
        f.point(a, V[k], color="accent", r=2.0)
        # the label of helium 4 sits a little to the right, clear of the y axis and of beryllium 8
        at = f(a + 2.0, V[k]) if k == "4He" else f(a, V[k])
        c.label(at, NAMES[k], pos=POS[k], gap=3, size="footnotesize")
    for k in ("2H", "3H"):
        c.arrow(f(MARK[k][1] + 3, V[k] + 0.3), f(4 + 0.8, V["4He"] - 0.35), color="accent", width=style.VECTOR)
    for k in ("141Ba", "92Kr"):
        c.arrow(f(235 - 4, V["235U"] + 0.08), f(MARK[k][1] + 4, V[k] - 0.12), color="accent", width=style.VECTOR)
    c.text(f(32, 4.0), "fusion, 17.59 MeV", pos="right", color="accent")
    c.text(f(170, 6.3), "fission, 173.28 MeV", pos="center", color="accent")
