"""B1, Chapter 12, fig:saf-risk, Section 5 (speed and risk). The risk of death of a pedestrian hit by the front of a
car against the impact speed: the logistic fit of Richards (2010), eq:saf-risk, to 197 pedestrians of all ages in Great
Britain, 2000 to 2009, weighted to the national numbers, with its ranges of 95 percent confidence at 20 to 70 miles per
hour (Table A2.2). The weighted fits of Ashton and Mackay (all ages) and GIDAS (ages 15 and over) at 30 and 40 miles
per hour (Table 4.1) are drawn 2.5 km/h to each side of the speed, so that they do not cover the bars. The data are
data/B1/pedestrian-risk/extract."""

import csv
import math
import os

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "B1", "pedestrian-risk", "extract")


def table(name: str) -> list[dict]:
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(line for line in fh if not line.startswith("#")))


FIT = table("fit.csv")[0]
B0, B1 = float(FIT["b0"]), float(FIT["b1_per_kmh"])
RISK = [(float(r["v_kmh"]), float(r["logistic"]), float(r["lower95"]), float(r["upper95"]))
        for r in table("risk.csv")]
STUDY = {(r["study"], r["ages"]): (float(r["risk_30mph_pct"]), float(r["risk_40mph_pct"]))
         for r in table("studies.csv")}
MPH = (48.28, 64.37)
DODGE = 2.5


def risk(v: float) -> float:
    return 1 / (1 + math.exp(-(B0 + B1 * v)))


assert abs(risk(30) - 0.0103) < 5e-4 and abs(risk(50) - 0.0851) < 5e-4 and abs(risk(80) - 0.713) < 5e-4
assert all(abs(risk(v) - p) < 0.0015 for v, p, _, _ in RISK)
AM = STUDY[("Ashton and Mackay", "all")]
GI = STUDY[("GIDAS (Rosen and Sander)", "15+")]
assert AM == (9, 50) and GI == (7, 25)

ALT = ("A graph of the risk of death in percent, 0 to 100, against the impact speed in kilometres per hour, 0 to 120. "
       "An S-shaped curve rises from near zero, passes 50 percent near 72 km/h and nears 100 percent at 120 km/h. "
       "Vertical bars with caps cross the curve at six speeds from 32 to 113 km/h; they are short at 32 km/h, long "
       "at 64 and 80 km/h, from about 8 to 70 and 16 to 97 percent. Near 48 and 64 km/h, open circles labelled Ashton "
       "and Mackay sit at 9 and 50 percent, and filled dots labelled GIDAS at 7 and 25 percent.")


@figure("b1-12-risk", size=(4.6, 2.5), aspect="auto", alt=ALT)
def risk_curve(c):
    ph.plot_frame(c, 0, 120, 0, 100, x="v", y="P", xunit="km/h", yunit=r"\%", xticks=[0, 20, 40, 60, 80, 100, 120],
                  yticks=[0, 25, 50, 75, 100], grid=False)
    vs = np.linspace(0, 120, 241)
    c.curve(np.stack([vs, [100 * risk(v) for v in vs]], axis=1), color="accent")
    for v, _, lo, hi in RISK:
        c.segment((v, 100 * lo), (v, 100 * hi), color="accent", width=0.7)
        for y in (lo, hi):
            c.tick((v, 100 * y), (1, 0), length=3.0, color="accent", width=0.7)
    for v, am, gi in zip(MPH, AM, GI, strict=True):
        c.point((v - DODGE, am), r=2.2, hollow=True)
        c.point((v + DODGE, gi), r=1.8)
    c.text((MPH[1] - DODGE - 2, AM[1]), "Ashton and Mackay", pos="left", halo=True)
    c.text((MPH[1] + DODGE + 0.5, GI[1]), "GIDAS", pos="right", halo=True)
