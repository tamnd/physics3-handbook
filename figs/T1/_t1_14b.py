"""T1, Chapter 14: the beads of lab:stt-beads and the points of Miller and Kusch.

kusch(run) reads the points (v/v_m, intensity) of one run from data/T1/miller-kusch-1955. beam(y, n) is
eq:stt-beam with its peak at 20, for n = 4, and the same law with another power n of the speed. beads() gives the 240
simulated speeds of the lab in cm/s: the two components of a velocity are normal, with the root-mean-square speed 12
cm/s, and each gets an error from two positions read to 0.05 cm, 1/15 s apart. The generator is that of _t1_14 with the
seed 1955. Asserted: the numbers that the text prints.
"""

import csv
import math
from pathlib import Path

from _t1_14 import lot

DATA = Path(__file__).resolve().parents[2] / "data/T1/miller-kusch-1955/extract/points.csv"


def kusch(run):
    with open(DATA) as f:
        return [(float(r["v_over_vm"]), float(r["intensity"])) for r in csv.DictReader(f) if r["run"] == str(run)]


def beam(y, n=4):
    return 20 * y ** n * math.exp(n / 2 * (1 - y * y))


def beads(n=240, vrms=12.0, err=0.05 * math.sqrt(2) * 15):
    rnd = lot(1955)

    def normal():
        return math.sqrt(-2 * math.log(rnd())) * math.cos(2 * math.pi * rnd())

    out = []
    for _ in range(n):
        x = vrms / math.sqrt(2) * normal() + err * normal()
        y = vrms / math.sqrt(2) * normal() + err * normal()
        out.append(round(math.hypot(x, y), 1))
    return out


BEADS = beads()
MEAN = sum(BEADS) / len(BEADS)
RMS = math.sqrt(sum(v * v for v in BEADS) / len(BEADS))
COUNT = [sum(4 * k <= v < 4 * k + 4 for v in BEADS) for k in range(9)]
assert (round(MEAN, 1), round(RMS, 1), round(RMS / MEAN, 2)) == (10.4, 11.7, 1.13)
assert COUNT == [21, 71, 63, 45, 30, 6, 3, 1, 0]
assert max(abs(i - beam(y)) for y, i in kusch(57)) < 0.2
