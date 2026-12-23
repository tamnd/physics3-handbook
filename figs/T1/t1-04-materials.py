"""T1, Chapter 4, fig:cal-materials. The specific heat capacity of twelve common materials near room temperature.

The metals are C_p at 298.15 K from the JANAF tables (data/Q1/janaf-heat-capacities, Chase 1998) divided by the
molar mass: copper 24.442/63.546, aluminium 24.209/26.982, iron 25.094/55.845 and lead 26.836/207.2 kg/kmol. Water
is c_p at 298.16 K and 1 atm from the NIST WebBook (data/T1/nist-webbook-fluids, IAPWS-95). The rest are the typical
values at about 300 K of the tables of Bergman et al. (2011): oak 2385, engine oil 1909, air at a fixed pressure
1007, concrete 880, granite 775, plate glass 750 and mercury 139 J/(kg K). Asserted: Cu 385, Al 897, Fe 449,
Pb 129.5 (drawn with one decimal, since it rounds
to 130) and water 4181.3 J/(kg K), and water at 75.3 J/(mol K), about 9 R.
"""

import csv
import os

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

HERE = os.path.dirname(os.path.abspath(__file__))


def rows(*path):
    with open(os.path.join(HERE, "..", "..", "data", *path), newline="") as fh:
        return list(csv.DictReader(line for line in fh if not line.startswith("#")))


MOLAR = {"Cu": 63.546, "Al": 26.982, "Fe": 55.845, "Pb": 207.2}
JANAF = {r["formula"]: float(r["Cp_J_molK"]) for r in rows("Q1", "janaf-heat-capacities", "extract", "298K.csv")
         if r["phase"] == "solid"}
METAL = {s: JANAF[s] / m * 1000 for s, m in MOLAR.items()}
WATER = {round(float(r["T_K"]), 2): float(r["cp_J_kgK"]) for r in rows("T1", "nist-webbook-fluids", "extract",
                                                                       "water.csv")}[298.16]
assert {s: round(v, 1) for s, v in METAL.items()} == {"Cu": 384.6, "Al": 897.2, "Fe": 449.4, "Pb": 129.5}
assert WATER == 4181.3 and round(WATER * 0.018015, 1) == 75.3 and round(WATER * 0.018015 / 8.314) == 9

TABLE = [("water", WATER), ("oak wood", 2385), ("engine oil", 1909), ("air", 1007), ("aluminium", METAL["Al"]),
         ("concrete", 880), ("granite", 775), ("glass", 750), ("iron", METAL["Fe"]), ("copper", METAL["Cu"]),
         ("mercury", 139), ("lead", METAL["Pb"])]
assert [v for _, v in TABLE] == sorted((v for _, v in TABLE), reverse=True)

ALT = ("A bar chart of the specific heat capacity of twelve materials near room temperature, in joules per kilogram "
       "per kelvin, from high to low: water 4181, oak wood 2385, engine oil 1909, air 1007, aluminium 897, concrete "
       "880, granite 775, glass 750, iron 449, copper 385, mercury 139 and lead 129.5. The bar of water stands out in "
       "colour and is nearly twice the next.")


@figure("t1-04-materials", size=(FULL, 2.9), alt=ALT)
def materials(c):
    n = len(TABLE)
    f = ph.Frame(c, (0, 4600), (0.4, n + 0.6), box=(0, 0, 3.6, 2.5))
    f.axes("c", "", "J/(kg\\,K)", "", xticks=[0, 1000, 2000, 3000, 4000], yticks=[], grid=False, over=0.15)
    for k, (name, v) in enumerate(TABLE):
        y = n - k
        hue = "accent" if name == "water" else "muted"
        c.region([f(0, y - 0.32), f(v, y - 0.32), f(v, y + 0.32), f(0, y + 0.32)], color=hue, k=0.55, edge=hue,
                 width=style.CTRL)
        c.label(f(v, y), f"{v:.1f}" if name == "lead" else f"{v:.0f}", pos="right", size="footnotesize", gap=3)
        c.text(f(0, y), name, pos="left", size="footnotesize", gap=4)
