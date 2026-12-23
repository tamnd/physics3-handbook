"""A1, Chapter 8: the shared code of the figures of the Gaia lab (sec:hrd-gaia-lab) and of the moving figure
hrd-gaia-cut.

The stars are the extract data/A1/gaia-dr3-100pc/extract/sample-100pc.csv (the sources with parallax > 10 mas and
random_index < 40 000 000, 2.21 percent of the stars within 100 pc). The rules are those of the simulation
sims/A1/hrdiagram: M_G = G + 5 log10(parallax / mas) - 10, its error (5 / ln 10) sigma_parallax / parallax, a star kept
by the cut r when it has G, BP-RP and a positive parallax and parallax_error < r parallax, and the groups of
figs/A1/a1-08-opening.py. The program checks its counts against the output of the simulation.
"""

import csv
import math
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
SAMPLE = os.path.join(ROOT, "data", "A1", "gaia-dr3-100pc", "extract", "sample-100pc.csv")
HYADES = os.path.join(ROOT, "data", "A1", "gaia-dr3-hyades", "extract", "hyades.csv")
OUT = os.path.join(ROOT, "sims", "A1", "hrdiagram", "out")
K = 5 / math.log(10)                          # the error of M_G is K times the relative error of the parallax
SUN = (0.823, 4.635)                          # BP-RP and M_G of a G2 V star (Pecaut and Mamajek 2013)
STEP = 6                                      # the figures draw one star in STEP


def _csv(path: str) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(line for line in fh if not line.startswith("#")))


def group(bprp: float, mg: float) -> str:
    """WD, G or MS, by the borders of a1-08-opening.py."""
    if mg > 10 + 2.5 * bprp:
        return "WD"
    if mg < 2.5 and bprp > 0.8:
        return "G"
    return "MS"


def _stars(path: str, g: str, plx: str, err: str) -> list[dict]:
    out = []
    for r in _csv(path):
        if r[g] == "" or r["bp_rp"] == "" or r[plx] == "" or r[err] == "" or not float(r[plx]) > 0:
            continue
        p, s = float(r[plx]), float(r[err])
        mg = float(r[g]) + 5 * math.log10(p) - 10
        out.append({"id": int(r["source_id"]), "bprp": float(r["bp_rp"]), "mg": mg, "plx": p, "err": s,
                    "rel": s / p, "sig": K * s / p, "g": float(r[g]), "group": group(float(r["bp_rp"]), mg)})
    return out


def stars() -> list[dict]:
    """The stars of the sample with G, BP-RP and a positive parallax, in the order of source_id."""
    return _stars(SAMPLE, "phot_g_mean_mag", "parallax", "parallax_error")


def hyades() -> list[dict]:
    """The members of the Hyades with G, BP-RP and a positive parallax."""
    return _stars(HYADES, "phot_g_mean_mag", "parallax", "parallax_error")


def kept(st: list[dict], cut: float) -> list[dict]:
    return [s for s in st if s["err"] < cut * s["plx"]]


def summary(st: list[dict], cut: float) -> dict:
    k = kept(st, cut)
    return {"cut": cut, "n": len(k), "wd": sum(s["group"] == "WD" for s in k),
            "ms": sum(s["group"] == "MS" for s in k), "giants": sum(s["group"] == "G" for s in k),
            "median_sig": float(np.median([s["sig"] for s in k])), "max_sig": max(s["sig"] for s in k)}


def subset(st: list[dict]) -> list[dict]:
    """One star in STEP, in the order of source_id: the stars that the figures draw."""
    return st[::STEP]


def grid(st: list[dict]) -> list[dict]:
    """The summary of the cuts 0.5, 1, ..., 50 percent."""
    return [summary(st, c / 200) for c in range(1, 101)]


def sim_cuts() -> list[dict]:
    return [{k: float(v) for k, v in r.items()} for r in _csv(os.path.join(OUT, "cuts.csv"))]


def sim_points() -> list[dict]:
    return _csv(os.path.join(OUT, "points.csv"))


def sim_hyades() -> list[dict]:
    return _csv(os.path.join(OUT, "hyades.csv"))


def check(st: list[dict]) -> None:
    """The counts of the program agree with the output of the simulation."""
    assert len(st) == 11011
    for c in sim_cuts():
        s = summary(st, c["max_rel_err"])
        assert (s["n"], s["ms"], s["wd"], s["giants"]) == (c["n"], c["main_sequence"], c["white_dwarfs"],
                                                          c["giants"]), (s, c)
        assert abs(s["median_sig"] - c["median_sigma_mg"]) < 6e-5 and abs(s["max_sig"] - c["max_sigma_mg"]) < 6e-5
    assert len(sim_points()) == 7765 and len(sim_hyades()) == 510
