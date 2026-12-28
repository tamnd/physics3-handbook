"""B2, Chapter 1: the data that the figures of the chapter share, read from data/B2/owid-energy/extract.

per-person.csv holds 21 places from 1965 to 2025 by the method of the Statistical Review of 2026 (physical energy
content); countries.csv every country with an ISO code in 2024 and 2025; substitution-2024.csv the same 21 places in
2024 by the substitution method of the Review of 2025. Energy is in TWh, energy per person in kWh, and a year of 2025
has 8760 hours, so a power per person in watts is the kWh per person times 1000/8760.
"""

from __future__ import annotations

import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "B2", "owid-energy", "extract")
HOURS = 8760
FOOD_W = 2000 * 4184 / 86400          # 2000 kcal a day as a power, 96.9 W


def table(name: str) -> list[dict]:
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(line for line in fh if not line.startswith("#")))


def num(v: str) -> float | None:
    return float(v) if v not in ("", None) else None


PER = table("per-person.csv")
COUNTRIES = table("countries.csv")
SUB = {r["country"]: r for r in table("substitution-2024.csv")}


def row(country: str, year: int) -> dict:
    hit = [r for r in PER if r["country"] == country and int(r["year"]) == year]
    assert len(hit) == 1, (country, year)
    return hit[0]


def watts(country: str, year: int, key: str = "energy_per_person_kwh") -> float | None:
    v = num(row(country, year)[key])
    return None if v is None else v * 1000 / HOURS


def series(country: str, key: str = "energy_per_person_kwh") -> list[tuple[int, float]]:
    return [(int(r["year"]), float(r[key]) * 1000 / HOURS) for r in PER if r["country"] == country and r[key]]


assert abs(FOOD_W - 96.9) < 0.05
assert abs(watts("World", 2025) - 2312.5) < 0.5 and abs(watts("Vietnam", 2025) - 1466.6) < 0.5
assert abs(watts("Vietnam", 2025, "elec_per_person_kwh") - 348.3) < 0.1
