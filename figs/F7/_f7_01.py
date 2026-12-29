"""F7, Chapter 1: the data that the figures of the chapter share, read from data/F7/almagest-stars/extract.

almagest-stars.csv holds 21 bright stars of Ptolemy's catalogue (Peters and Knobel 1915, Catalogue I) beside their
true places at the epoch A.D. 137.5, from the Bright Star Catalogue and the precession of Capitaine and others (2003).
err_lon is Ptolemy's longitude minus the true longitude of the epoch, in degrees. LOW is the 15 stars within 15
degrees of the ecliptic that Section 3 uses; HIGH is the six others.
"""

from __future__ import annotations

import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "F7", "almagest-stars", "extract", "almagest-stars.csv")

with open(DATA, newline="", encoding="utf-8") as _fh:
    STARS = list(csv.DictReader(line for line in _fh if not line.startswith("#")))

LOW = ["Hamal", "Aldebaran", "Elnath", "Castor", "Pollux", "Regulus", "Denebola", "Spica", "Zubenelgenubi",
       "Zubeneschamali", "Acrab", "Antares", "Sadalsuud", "Deneb Algedi", "Sadalmelik"]
HIGH = ["Sirius", "Procyon", "Arcturus", "Vega", "Fomalhaut", "Deneb"]


def star(name: str) -> dict:
    hit = [r for r in STARS if r["name"] == name]
    assert len(hit) == 1, name
    return hit[0]


def err(name: str) -> float:
    return float(star(name)["err_lon"])


MEAN_ERR = sum(err(n) for n in LOW) / len(LOW)
SD_ERR = (sum((err(n) - MEAN_ERR) ** 2 for n in LOW) / (len(LOW) - 1)) ** 0.5
SE_ERR = SD_ERR / len(LOW) ** 0.5
PRED_A = -1.003   # the catalogue of Hipparchus (128 BCE) moved by 2 degrees 40 minutes, Section 3
SUN_ERR = 333.05 - 333.769   # Ptolemy's Sun minus the apparent Sun at 17.5 h, 23 February 139 (Meeus, ch. 25)
YEAR_ERR = -1.103   # Ptolemy's mean Sun minus the mean Sun of Meeus (ch. 25) at A.D. 137.5: the year of Hipparchus,
                    # 365 + 1/4 - 1/300 days, in Ptolemy's solar tables (data/F7/almagest-stars/fetch.py, Section 3)

assert len(STARS) == 21 and sorted(LOW + HIGH) == sorted(r["name"] for r in STARS)
assert all(abs(float(star(n)["lat_ptolemy"])) < 15 for n in LOW)
assert all(abs(float(star(n)["lat_ptolemy"])) > 15 for n in HIGH)
assert round(MEAN_ERR, 3) == -1.164 and round(SE_ERR, 3) == 0.044
assert round(SUN_ERR, 2) == -0.72 and round(YEAR_ERR, 2) == -1.10
