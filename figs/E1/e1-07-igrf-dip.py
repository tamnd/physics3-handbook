"""E1, Chapter 7, fig:mag-igrf-dip. The dip angle of IGRF-14 at 14 cities against the magnetic latitude, and the dip
of the field of a dipole at the centre of the Earth.

The data are data/E1/igrf-site/extract/sites.csv: the dip angle delta of the model field IGRF-14 at the ground on
1 January 2026, and the magnetic latitude lat_m of each city, its latitude measured from the equator of the dipole
part of the same model (the dipole axis meets the north half of the Earth at 80.83 N, 72.6 W). A dipole at the centre
gives Z = 2 B0 sin(lat_m) and H = B0 cos(lat_m), so tan I = 2 tan(lat_m): the curve. The cities lie near it, but up to
14 degrees away, because the field of the Earth is not a pure dipole.
"""

import csv
import math
import os

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "E1", "igrf-site", "extract", "sites.csv")
with open(DATA, newline="", encoding="utf-8") as fh:
    ROWS = list(csv.DictReader(fh))
NAME = [r["city"] for r in ROWS]
LAT = np.array([float(r["lat_m_deg"]) for r in ROWS])
DIP = np.array([float(r["I_deg"]) for r in ROWS])


def dipole_dip(lat):
    return np.degrees(np.arctan(2 * np.tan(np.radians(lat))))


DIFF = DIP - dipole_dip(LAT)
assert len(ROWS) == 14
assert round(float(np.abs(DIFF).max()), 1) == 13.9 and NAME[int(np.argmax(np.abs(DIFF)))] == "Nairobi"
assert abs(DIP[NAME.index("Hanoi")] - 31.86) < 1e-9

SHOW = {"Hanoi": "left", "Ho Chi Minh City": "left", "Reykjavik": "below right", "Nairobi": "right",
        "Sao Paulo": "below right", "Hobart": "right"}

ALT = ("A graph of the dip angle, from minus 90 to plus 90 degrees, against the magnetic latitude, from minus 60 to "
       "plus 75 degrees. A smooth S-shaped curve, the dip of a dipole field, rises steeply through zero at the "
       "magnetic equator and flattens toward 90 degrees at high latitudes. Fourteen dots, the model field at 14 "
       "cities, lie near the curve but up to about 14 degrees from it. Hanoi is at 12 degrees of magnetic latitude "
       "with a dip of 32 degrees, above the curve; Nairobi is below the curve.")


@figure("e1-07-igrf-dip", size=(WIDE * 0.75, 2.8), alt=ALT)
def igrf_dip(c):
    f = ph.Frame(c, (-60, 75), (-90, 90), box=(0, 0, 4.4, 2.6))
    f.axes(r"\lambda_\mathrm{m}\;(^\circ)", r"\delta\;(^\circ)", xticks=[-60, -30, 0, 30, 60],
           yticks=[-90, -45, 0, 45, 90], grid=True, xat=-90)
    f.curve(lambda x: float(dipole_dip(x)), color="muted", dash="dashed")
    c.text(f(40, 50), "dipole", pos="below right", size="footnotesize", color="muted")
    for name, x, y in zip(NAME, LAT, DIP, strict=True):
        c.point(f(x, y), r=2.0, color="accent")
        if name in SHOW:
            c.text(f(x, y), "HCMC" if name == "Ho Chi Minh City" else name, pos=SHOW[name], size="footnotesize")
