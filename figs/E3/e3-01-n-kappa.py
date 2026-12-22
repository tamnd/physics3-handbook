"""E3, Chapter 1, fig:lit-n-kappa. The refractive index against the square root of the static dielectric constant.

kappa at 25 °C from data/E1/maryott1951/extract/kappa.csv (NBS Circular 514, Maryott and Smith 1951); n_D (589 nm) at
20 °C from the CRC Handbook, 97th edition [haynes2016]. The line n = sqrt(kappa) is eq:lit-maxwell-index. The three
liquids with no dipole (polar = no, drawn in ink) lie within 0.04 of the line (asserted); the polar liquids (accent) lie
far to the right, water the farthest, at sqrt(78.5) = 8.86 against n = 1.333.
"""

import csv
import math
import os

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

_HERE = os.path.dirname(os.path.abspath(__file__))
KAPPA_FILE = os.path.join(_HERE, "..", "..", "data", "E1", "maryott1951", "extract", "kappa.csv")
N_D = {"cyclohexane": 1.4262, "carbon tetrachloride": 1.4601, "benzene": 1.5011, "chlorobenzene": 1.5241,
       "1,2-dichloroethane": 1.4448, "acetone": 1.3588, "ethanol": 1.3611, "methanol": 1.3288,
       "nitrobenzene": 1.5562, "glycerol": 1.4746, "water": 1.3330}
POS = {"chlorobenzene": "above", "1,2-dichloroethane": "below right", "acetone": "below",
       "ethanol": "above", "methanol": "right", "nitrobenzene": "below", "glycerol": "above", "water": "above"}


def rows():
    with open(KAPPA_FILE, newline="", encoding="utf-8") as fh:
        return [(r["liquid"], float(r["kappa_25C"]), r["polar"] == "yes") for r in csv.DictReader(fh)]


ROWS = rows()
assert sorted(r[0] for r in ROWS) == sorted(N_D)
assert all(abs(N_D[n] - math.sqrt(k)) < 0.04 for n, k, polar in ROWS if not polar)
assert round(math.sqrt(dict((n, k) for n, k, _ in ROWS)["water"]), 2) == 8.86

ALT = ("A graph of the refractive index of eleven liquids, from 1.30 to 1.60, against the square root of their "
       "dielectric constant, from 1 to 9.5. A steep line marks where the two are equal. Three liquids with no dipole, "
       "cyclohexane, carbon tetrachloride and benzene, lie on the line near 1.4 to 1.5. The polar liquids lie far to "
       "the right: chlorobenzene at 2.4, 1,2-dichloroethane at 3.2, acetone and ethanol near 4.7, methanol at 5.7, "
       "nitrobenzene at 5.9, glycerol at 6.5 and water at 8.9, all with indices between 1.33 and 1.56.")


@figure("e3-01-n-kappa", size=(FULL * 0.9, 2.5), alt=ALT)
def n_kappa(c):
    f = ph.Frame(c, (1.0, 9.5), (1.30, 1.60), box=(0.0, 0.0, 8.0, 3.8))
    f.axes(r"\sqrt{\kappa}", "n", "", "", xticks=[1, 3, 5, 7, 9], yticks=[1.3, 1.4, 1.5, 1.6])
    f.curve(([1.30, 1.60], [1.30, 1.60]), color="muted", width=style.CURVE)
    c.label(f(1.60, 1.60), r"n = \sqrt{\kappa}", pos="right", color="muted")
    for name, k, polar in ROWS:
        x, y = math.sqrt(k), N_D[name]
        f.point(x, y, None, color="accent" if polar else "ink")
        if polar:
            c.text(f(x, y), name, pos=POS[name], size="small")
    c.text(f(1.62, 1.46), "no dipole", pos="right", size="small")
