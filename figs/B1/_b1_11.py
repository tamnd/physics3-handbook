"""B1, Chapter 11: the data and the models that the figures of the chapter share.

The data: data/B1/hanoi-weather. REPORTS holds the METAR reports of 2024 of the airport of Noi Bai (Hanoi, 11.9 m),
every 30 min, with the time in UTC and in local time (UTC + 7 h), the temperature and the dew point in whole °C, the
pressure QNH in hPa, the wind, the gust and the lowest cloud. SOUNDINGS holds four soundings of the air over Hanoi
(IGRA 2): every level with p, the height, T and Td. IGRA gives the height of the standard levels only; the height of
the other levels is found by linear interpolation in ln p between the two nearest levels of known height, and the
ground is at 5 m, the height of the station. The standard atmosphere: data/F3/ussa1976, every kilometre.

The models:
- The Magnus formula with the coefficients of Alduchov and Eskridge (1996): e_s(t) = E0 exp(A t / (B + t)), t in °C,
  and its inverse, the dew point td = B g / (A - g) with g = ln(RH) + A t / (B + t) (eq:wth-magnus, eq:wth-dew-point).
- The saturation curve of water from data/B1/water-properties through _b1_07, as the reference for Magnus.
- The heat index of the US National Weather Service: the Rothfusz regression in °F with its two adjustments, and the
  simple formula below 80 °F, as the page of the Weather Prediction Center gives them (nws2022heatindex).
- The dry lapse rate g / c_p with c_p = 7 R / (2 M) for dry air (eq:wth-dry-lapse), the fall of the dew point of a
  rising parcel (eq:wth-dew-lapse) and the cloud base where the two lines cross (eq:wth-cloud-base).
"""

from __future__ import annotations

import csv
import datetime as dt
import math
import os

from _b1_07 import G, M_AIR, R, saturation

HERE = os.path.dirname(os.path.abspath(__file__))
WX_DIR = os.path.join(HERE, "..", "..", "data", "B1", "hanoi-weather", "extract")
ATMOS = os.path.join(HERE, "..", "..", "data", "F3", "ussa1976", "extract", "atmosphere.csv")
LOCAL = dt.timedelta(hours=7)


def _read(path: str) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(ln for ln in fh if not ln.startswith("#")))


def _num(s: str):
    return float(s) if s != "" else None


def _report(r: dict) -> dict:
    t = dt.datetime.fromisoformat(r["time_utc"])
    return {"utc": t, "local": t + LOCAL, "T": _num(r["T_C"]), "Td": _num(r["Td_C"]), "p": _num(r["qnh_hPa"]),
            "dir": _num(r["wind_dir_deg"]), "wind": _num(r["wind_m_s"]), "gust": _num(r["gust_m_s"]),
            "cover": r["cloud_cover"], "base": _num(r["cloud_base_m"]), "wx": r["weather"]}


REPORTS = [_report(r) for r in _read(os.path.join(WX_DIR, "noibai-2024.csv"))]
assert len(REPORTS) == 16669


def local_span(start: str, end: str) -> list[dict]:
    """The reports with a local time from start to end (ISO strings), both included."""
    a, b = dt.datetime.fromisoformat(start), dt.datetime.fromisoformat(end)
    return [r for r in REPORTS if a <= r["local"] <= b]


def hours(rows: list[dict], start: str) -> list[float]:
    """The local time of each report in hours after start."""
    a = dt.datetime.fromisoformat(start)
    return [(r["local"] - a).total_seconds() / 3600 for r in rows]


def _soundings() -> dict:
    out: dict = {}
    for r in _read(os.path.join(WX_DIR, "hanoi-soundings.csv")):
        z = 5.0 if r["level_type"] == "21" else _num(r["gph_m"])
        out.setdefault(r["time_utc"], []).append([float(r["p_hPa"]), z, float(r["T_C"]), _num(r["Td_C"])])
    for levels in out.values():
        known = [(math.log(p), z) for p, z, _, _ in levels if z is not None]
        for lev in levels:
            if lev[1] is None:
                x = math.log(lev[0])
                for (x0, z0), (x1, z1) in zip(known, known[1:]):
                    if x1 <= x <= x0:
                        lev[1] = z0 + (x - x0) / (x1 - x0) * (z1 - z0)
                        break
        assert all(lev[1] is not None for lev in levels)
    return out


SOUNDINGS = _soundings()
assert sorted(SOUNDINGS) == ["2024-01-23T00", "2024-07-05T00", "2024-07-05T12", "2024-07-15T00"]

STANDARD = [(float(r["z_km"]), round(float(r["T_K"]) - 273.15, 3)) for r in _read(ATMOS)]
assert STANDARD[0] == (0.0, 15.0) and STANDARD[12][1] == -56.5

# The Magnus formula of Alduchov and Eskridge (1996), t in °C, e in hPa.
E0, A_M, B_M = 6.1094, 17.625, 243.04


def magnus(t: float) -> float:
    """The saturation vapour pressure over water in hPa at t °C (Magnus)."""
    return E0 * math.exp(A_M * t / (B_M + t))


def dew_point(t: float, rh: float) -> float:
    """The dew point in °C of air at t °C with the relative humidity rh (a fraction), the inverse of Magnus."""
    g = math.log(rh) + A_M * t / (B_M + t)
    return B_M * g / (A_M - g)


def rel_humidity(t: float, td: float) -> float:
    """The relative humidity (a fraction) of air at t °C with the dew point td °C."""
    return magnus(td) / magnus(t)


def es_data(t: float) -> float:
    """The saturation vapour pressure in hPa at t °C from the IAPWS-95 table of water-properties."""
    return 10 * saturation(t)


def heat_index(t_c: float, rh_pct: float) -> float:
    """The heat index in °C of the US National Weather Service at t_c °C and rh_pct percent."""
    t, rh = t_c * 9 / 5 + 32, rh_pct
    hi = 0.5 * (t + 61.0 + (t - 68.0) * 1.2 + rh * 0.094)
    if (hi + t) / 2 >= 80:
        hi = (-42.379 + 2.04901523 * t + 10.14333127 * rh - 0.22475541 * t * rh - 0.00683783 * t * t
              - 0.05481717 * rh * rh + 0.00122874 * t * t * rh + 0.00085282 * t * rh * rh
              - 0.00000199 * t * t * rh * rh)
        if rh < 13 and 80 <= t <= 112:
            hi -= (13 - rh) / 4 * math.sqrt((17 - abs(t - 95.0)) / 17)
        elif rh > 85 and 80 <= t <= 87:
            hi += (rh - 85) / 10 * (87 - t) / 5
    return (hi - 32) * 5 / 9


# Rising air.
CP = 3.5 * R / M_AIR                  # J/(kg K), dry air as an ideal diatomic gas
GAMMA_D = G / CP * 1000               # K/km
assert round(CP) == 1005 and round(GAMMA_D, 2) == 9.76


def dew_lapse(td: float, t_layer: float = 27.0) -> float:
    """The fall of the dew point of a rising parcel in K/km, for the dew point td °C in a layer at t_layer °C."""
    return M_AIR * G / (R * (t_layer + 273.15)) * (B_M + td) ** 2 / (A_M * B_M) * 1000


BASE_PER_K = 125.0                    # m/K, the rule of eq:wth-cloud-base


def cloud_base(t: float, td: float) -> float:
    """The height of the cloud base in m from the temperature and the dew point at the ground (the rule)."""
    return BASE_PER_K * (t - td)


def tide(month: int) -> list[float]:
    """The daily tide of pressure in the month (1-12): the mean QNH of the reports of each local hour 0-23 minus
    the mean QNH of the month, in hPa."""
    rows = [r for r in REPORTS if r["local"].month == month and r["p"] is not None]
    mean = sum(r["p"] for r in rows) / len(rows)
    out = []
    for h in range(24):
        v = [r["p"] for r in rows if r["local"].hour == h]
        out.append(sum(v) / len(v) - mean)
    return out


def cloud_points() -> list[tuple[float, float]]:
    """(T - Td, base in m) of the reports of the early afternoon (06, 07 and 08 UTC, 13-15 h local) with a few or
    scattered clouds (FEW, SCT) and no rain, drizzle, shower or thunder: the clouds that rising air makes."""
    out = []
    for r in REPORTS:
        if (r["utc"].hour in (6, 7, 8) and r["cover"] in ("FEW", "SCT") and r["base"]
                and not any(k in r["wx"] for k in ("RA", "TS", "DZ", "SH"))
                and r["T"] is not None and r["Td"] is not None):
            out.append((r["T"] - r["Td"], r["base"]))
    return out
