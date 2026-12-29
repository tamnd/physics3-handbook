"""B2, Chapter 4: the hours of the lab of Section 6 (lab:pwp-plants-hourly), from data/B2/campd-arizona/extract
(refs/epa2026campd, refs/iem2026asos). For each unit: the load P in MW, the heat of the fuel H in GJ, the efficiency
3.6 P/H of each hour, and the straight line H = H0 + b P fitted by least squares (tbl:pwp-lab-fits): through all the hours of the
coal unit, and through the hours of the combined cycle at 150 MW or more, which leaves out one start and four sudden
drops of the load (KEEP). For West Phoenix CC5B also the air temperature at Phoenix airport, the month of each hour, and
the lines of P and of the efficiency against the air for the hours at 250 MW or more."""

import csv
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
EXTRACT = os.path.join(HERE, "..", "..", "data", "B2", "campd-arizona", "extract")
FULL = {"coal": 397.0, "cc": 259.0}


def _read(name):
    with open(os.path.join(EXTRACT, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _unit(rows, cut=0.0):
    P = np.array([float(r["gross_load_MW"]) for r in rows])
    H = np.array([float(r["heat_input_GJ"]) for r in rows])
    keep = P >= cut
    b, h0 = np.polyfit(P[keep], H[keep], 1)
    return {"P": P, "H": H, "eta": 3.6 * P / H, "H0": h0, "b": b, "keep": keep}


COAL = _unit(_read("springerville-1-2025.csv"))
_cc = _read("west-phoenix-cc5b-2025.csv")
CC = _unit(_cc, cut=150.0)
CC["T"] = np.array([float(r["air_temp_C"]) if r["air_temp_C"] else np.nan for r in _cc])
CC["june"] = np.array([r["time"][5:7] == "06" for r in _cc])
TOP = (CC["P"] >= 250) & ~np.isnan(CC["T"])
P_T = np.polyfit(CC["T"][TOP], CC["P"][TOP], 1)        # slope, intercept
ETA_T = np.polyfit(CC["T"][TOP], CC["eta"][TOP], 1)


def line_eta(u, P):
    return 3.6 * P / (u["H0"] + u["b"] * P)


assert len(COAL["P"]) == 336 and len(CC["P"]) == 329 and CC["keep"].sum() == 324 and TOP.sum() == 131
assert (round(COAL["H0"]), round(COAL["b"], 2)) == (212, 8.90) and (round(CC["H0"]), round(CC["b"], 2)) == (165, 7.10)
assert [round(line_eta(COAL, p), 3) for p in (198.5, 397)] == [0.361, 0.382]
assert [round(line_eta(CC, p), 3) for p in (129.5, 259)] == [0.430, 0.465]
assert (round(P_T[1], 1), round(-P_T[0], 3), round(ETA_T[1], 4)) == (259.2, 0.200, 0.4672)
