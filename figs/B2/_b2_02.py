"""B2, Chapter 2: the data and the models that the figures of the chapter share.

CERES EBAF Edition 4.2 (data/B2/ceres-ebaf/extract, NASA LaRC, CC BY 4.0): GLOBAL holds the means over the whole
Earth and over the 264 months from January 2001 to December 2022 of the eight fluxes, in W/m^2; YEARS the means of
rsdt, rsut and rlut over each year from 2001 to 2022; ZONAL the means of each band of 1 degree of latitude over the
same months; REGIONS the means over eleven boxes. The total solar irradiance comes from the community composite
(data/A1/tsi-composite/extract/tsi-monthly.csv), and the temperature of the equator of the Moon through its day from
Diviner (data/B2/diviner-equator/extract/equator-diurnal.csv).

insolation() is the daily insolation of the text (@eq:ebl-daily) with a simple model of the orbit: the declination
from a circular motion of the Sun along the ecliptic from the March equinox on day 80, and the distance 1 - e cos M
with e = 0.0167 and the perihelion on day 3. It gives the numbers of the worked example of Section 1.
"""

from __future__ import annotations

import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..", "data")
CERES = os.path.join(ROOT, "B2", "ceres-ebaf", "extract")
TSI = os.path.join(ROOT, "A1", "tsi-composite", "extract", "tsi-monthly.csv")
MOON = os.path.join(ROOT, "B2", "diviner-equator", "extract", "equator-diurnal.csv")

S0 = 1361.0                     # W/m^2, the total solar irradiance of the text
SIGMA = 5.670e-8                # W m^-2 K^-4
EPS = 23.44                     # degrees, the tilt of the axis
ECC = 0.0167
R_EARTH = 6.371e6               # m
FLUXES = ("rsdt", "rsut", "rsutcs", "rlut", "rsds", "rsus", "rlds", "rlus")


def rows(path: str) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(line for line in fh if not line.startswith("#")))


_MONTHS = [r for r in rows(os.path.join(CERES, "global-monthly.csv")) if 2001 <= int(r["year"]) <= 2022]
GLOBAL = {k: sum(float(r[k]) for r in _MONTHS) / len(_MONTHS) for k in FLUXES}
YEARS = {y: {k: sum(float(r[k]) for r in _MONTHS if int(r["year"]) == y) / 12 for k in ("rsdt", "rsut", "rlut")}
         for y in range(2001, 2023)}
ZONAL = [{k: float(v) for k, v in r.items()} for r in rows(os.path.join(CERES, "zonal-2001-2022.csv"))]
REGIONS = {r["region"]: {k: float(r[k]) for k in ("rsdt", "rsut", "rsds", "rsus")}
           for r in rows(os.path.join(CERES, "regions-2001-2022.csv"))}
ALBEDO = GLOBAL["rsut"] / GLOBAL["rsdt"]
ABSORBED = GLOBAL["rsdt"] - GLOBAL["rsut"]

assert len(_MONTHS) == 264 and len(ZONAL) == 180
assert [round(GLOBAL[k], 1) for k in ("rsdt", "rsut", "rlut")] == [340.5, 99.0, 240.5]
assert round(ALBEDO, 3) == 0.291 and round(ABSORBED, 1) == 241.5
assert round(GLOBAL["rsdt"] - GLOBAL["rsut"] - GLOBAL["rlut"], 1) == 1.1


def surface_albedo(name: str) -> float:
    r = REGIONS[name]
    return r["rsus"] / r["rsds"]


def top_albedo(name: str) -> float:
    r = REGIONS[name]
    return r["rsut"] / r["rsdt"]


def tsi_monthly() -> list[tuple[float, float]]:
    """(decimal year, TSI) of the community composite, each month that has data."""
    return [(float(r["decimal_year"]), float(r["tsi_ccc_W_m2"])) for r in rows(TSI) if r["tsi_ccc_W_m2"]]


def tsi_yearly() -> dict[int, float]:
    """The mean TSI of each whole year of the community composite (12 months with data)."""
    got: dict[int, list[float]] = {}
    for r in rows(TSI):
        if r["tsi_ccc_W_m2"]:
            got.setdefault(int(r["year"]), []).append(float(r["tsi_ccc_W_m2"]))
    return {y: sum(v) / 12 for y, v in got.items() if len(v) == 12}


def moon() -> list[tuple[float, float]]:
    """(local time in hours, bolometric temperature in K) at the equator of the Moon."""
    return [(float(r["local_time_h"]), float(r["tbol_K"])) for r in rows(MOON)]


def orbit(day: float) -> tuple[float, float]:
    """The declination of the Sun (degrees) and the distance of the Earth (au) on a day of the year."""
    lam = 2 * math.pi * (day - 80) / 365.25
    dec = math.degrees(math.asin(math.sin(math.radians(EPS)) * math.sin(lam)))
    return dec, 1 - ECC * math.cos(2 * math.pi * (day - 3) / 365.25)


def insolation(lat: float, dec: float, s: float = S0) -> float:
    """The daily insolation (W/m^2) at the latitude lat for the declination dec (degrees) and the flux s."""
    p, d = math.radians(lat), math.radians(dec)
    x = -math.tan(p) * math.tan(d) if abs(lat) < 90 else (-1.0 if lat * dec > 0 else 1.0)
    h0 = math.acos(max(-1.0, min(1.0, x)))
    return s / math.pi * (h0 * math.sin(p) * math.sin(d) + math.cos(p) * math.cos(d) * math.sin(h0))


def daily(lat: float, day: float) -> float:
    dec, r = orbit(day)
    return insolation(lat, dec, S0 / r ** 2)


def annual(lat: float) -> float:
    return sum(daily(lat, d) for d in [0.5 + 0.25 * i for i in range(1461)]) / 1461


def t_emission(s0: float, albedo: float) -> float:
    """The emission temperature (K) of a planet of albedo `albedo` under the flux s0 (W/m^2)."""
    return (s0 * (1 - albedo) / (4 * SIGMA)) ** 0.25


_J, _D = orbit(172), orbit(355)
assert round(_J[0], 2) == 23.44 and round(_J[1], 4) == 1.0162 and round(_D[1], 4) == 0.9837
assert round(daily(90, 172)) == 524 and round(daily(0, 172)) == 385 and round(daily(21.03, 172)) == 458
assert round(daily(21.03, 355)) == 288 and daily(90, 355) == 0 and round(S0 / math.pi) == 433
assert round(annual(0)) == 416 and round(annual(89.99) / annual(0), 2) == 0.40
