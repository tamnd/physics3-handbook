"""E1, Chapter 5, fig:cap-kappa-liquids. The dielectric constant at 25 °C of the eleven pure liquids of
data/E1/maryott1951/extract/kappa.csv (NBS Circular 514, Maryott and Smith 1951), as horizontal bars on a log scale
from 1 to 100, from the smallest to the largest. Grey bars: non-polar molecules (polar = no); accent bars: polar
molecules. Each bar carries its value as printed in the tables."""

import csv
import math
import os

from phb.figlib import FULL, figure, tint
from phb.figlib import physics as ph

ALT = ("A bar chart of the dielectric constant of eleven liquids at 25 degrees Celsius, on a log scale from 1 to "
       "100. Three grey bars, for the non-polar liquids cyclohexane, carbon tetrachloride and benzene, end near 2. "
       "Coloured bars for the polar liquids: chlorobenzene 5.6, 1,2-dichloroethane 10.4, acetone 20.7, ethanol "
       "24.3, methanol 32.6, nitrobenzene 34.8, glycerol 42.5 and water 78.5.")

_HERE = os.path.dirname(os.path.abspath(__file__))
KAPPA_FILE = os.path.join(_HERE, "..", "..", "data", "E1", "maryott1951", "extract", "kappa.csv")


def _rows():
    with open(KAPPA_FILE, newline="", encoding="utf-8") as fh:
        rows = [(r["liquid"], r["kappa_25C"], r["polar"] == "yes") for r in csv.DictReader(fh)]
    return sorted(rows, key=lambda r: float(r[1]))


@figure("e1-05-kappa-liquids", size=(FULL, 2.9), alt=ALT)
def kappa_liquids(c):
    rows = _rows()
    n = len(rows)
    f = ph.Frame(c, (0, 2), (-0.6, n - 0.4), box=(3.2, 0, 9.6, 4.4))
    f.axes(r"\kappa", "", xticks=[0, 1, 2], xticklabels=["1", "10", "100"], yticks=[], grid=True)
    for k in (2, 3, 4, 5, 6, 7, 8, 9, 20, 30, 40, 50, 60, 70, 80, 90):
        c.tick(f(math.log10(k), -0.6), (0, 1), length=1.8)
    h = 0.32
    for i, (name, val, polar) in enumerate(rows):
        x = math.log10(float(val))
        col = "accent" if polar else "muted"
        c.polygon([f(0, i - h), f(x, i - h), f(x, i + h), f(0, i + h)], fill=tint(col, 0.55 if polar else 0.6),
                  color=col, width=0.5)
        c.text(f(0, i), name, pos="left", size="footnotesize")
        c.label(f(x, i), val, pos="right", size="footnotesize", gap=2.0)
