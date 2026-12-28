"""B2, Chapter 1: the data that the figures of the chapter share, read from data/B2/owid-energy/extract.

per-person.csv holds 21 places from 1965 to 2025 by physical energy content, the count of the catalog of Our World
in Data; countries.csv every country with an ISO code in 2024 and 2025; substitution-2024.csv the same 21 places in
2024 by the last substitution count of Our World in Data. Energy is in TWh, energy per person in kWh, and a year of 2025
has 8760 hours, so a power per person in watts is the kWh per person times 1000/8760.

The balance of Viet Nam in 2023 comes from data/B2/vietnam-balance/extract/balance-2023.csv (UNSD, physical energy
content, TJ). FLOW holds the bands of the Sankey diagram of Section 4 in TWh (1 TWh = 3600 TJ), and COLOR the colour
of each carrier for the whole volume: coal, oil, gas, biomass and electricity, with grey for rejected energy.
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


BAL_DATA = os.path.join(HERE, "..", "..", "data", "B2", "vietnam-balance", "extract")
with open(os.path.join(BAL_DATA, "balance-2023.csv"), newline="", encoding="utf-8") as _fh:
    BAL = {r["flow"]: r for r in csv.DictReader(line for line in _fh if not line.startswith("#"))}
TJ = 3600.0                           # TJ in one TWh
POP_2023 = num(row("Vietnam", 2023)["population"])
COLOR = {"coal": "series5", "oil": "series2", "gas": "series1", "biomass": "series3", "electricity": "series4"}


def bal(flow: str, *cols: str) -> float:
    """The sum of the columns of one flow of the balance of 2023, in TWh; a blank counts as 0."""
    return sum(float(BAL[flow][c] or 0) for c in cols) / TJ


FUELS = {"coal": ("coal", "coal_products"), "oil": ("crude_oil", "oil_products"), "gas": ("gas",),
         "biomass": ("biofuels_waste",)}
SECTORS = {"industry": ("Manufacturing, const., mining",), "transport": ("Transport",), "households": ("Households",),
           "other": ("Agriculture, forestry, fishing", "Commerce, public services", "Other consumers")}
FLOW = {
    "supply": {k: bal("Total energy supply", *v) for k, v in FUELS.items()},
    "hws": bal("Primary production", "electricity"),
    "imports": bal("Imports", "electricity") + bal("Exports", "electricity"),
    "plants_in": {k: -bal("Electricity plants", *v) for k, v in FUELS.items()},
    "plants_out": bal("Electricity plants", "electricity"),
    "own_loss": -bal("Energy industries own use", "electricity") - bal("Losses", "electricity"),
    "elec_final": bal("Final energy consumption", "electricity"),
    "sector_elec": {k: sum(bal(f, "electricity") for f in v) for k, v in SECTORS.items()},
    "sector_all": {k: sum(bal(f, "total") for f in v) for k, v in SECTORS.items()},
    "non_energy": bal("Non-energy use", "total"),
    "tes": bal("Total energy supply", "total"),
}
FLOW["plants_fuel"] = sum(FLOW["plants_in"].values())
FLOW["direct"] = {k: FLOW["supply"][k] - FLOW["plants_in"][k] for k in FUELS}
FLOW["sector_fuel"] = {k: FLOW["sector_all"][k] - FLOW["sector_elec"][k] for k in SECTORS}
FLOW["final_fuel"] = sum(FLOW["sector_fuel"].values()) + FLOW["non_energy"]
FLOW["plants_rej"] = FLOW["plants_fuel"] - FLOW["plants_out"]
FLOW["rejected"] = FLOW["tes"] - FLOW["final_fuel"] - FLOW["elec_final"]      # supply minus final consumption
FLOW["other_conv"] = FLOW["rejected"] - FLOW["plants_rej"] - FLOW["own_loss"]   # a net, with the heat of 11 TJ

assert round(FLOW["tes"], 1) == 1219.3 and round(FLOW["plants_fuel"], 1) == 471.2
assert round(FLOW["plants_out"], 1) == 154.6 and round(FLOW["plants_rej"], 1) == 316.6
assert round(FLOW["elec_final"], 1) == 252.0 and round(FLOW["own_loss"], 1) == 25.6
assert round(FLOW["final_fuel"], 1) == 605.6 and round(FLOW["other_conv"], 1) == 19.5
assert round(FLOW["rejected"], 1) == 361.7 and abs(POP_2023 - 100352189) < 1
