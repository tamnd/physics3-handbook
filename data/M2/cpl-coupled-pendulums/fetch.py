"""Make the simulated readings of the coupled pendulums lab of M2, Chapter 4 (lab:cpl-coupled-pendulums).

These are simulated readings, not a measurement. Nothing is fetched: the script computes the readings from the model
of the cord in Section 4.6 and writes them, so that the analysis of the section can be repeated and checked. A real
run of the lab should take their place (see the doubt issue named in README.md).

The model (eq:cpl-lab-modes). Two equal bottles hang on threads of length L = 0.50 m from knots on a cord. The cord
is tied at two points D = 1.20 m apart, it has the length S = 1.22 m between the ties, and it does not stretch. The
knots are d apart, at equal distances from the middle, so each knot hangs

    h = sqrt(((S - d)/2)^2 - ((D - d)/2)^2)

below the line between the ties. With g = 9.81 m/s^2 the two normal modes have

    omega1 = sqrt(g/(L + h)),   omega2 = sqrt(g/(L + h d/D)),

and the beats of a start with bottle 1 aside and bottle 2 at rest have the period T_b = 2 pi/(omega2 - omega1).
Bottle 1 is at rest at the times T_b/2 + n T_b. No input is rounded: h, omega1, omega2 and T_b are computed in full
precision from L, D, S, d and g.

The errors. For each run, in this order, with Python's random.gauss and the seed 4: the sag that you read gets an
error of 1.5 mm and is rounded to 1 mm; each time of 20 full swings of a pure mode gets an error of 0.03 s (one
frame at 30 frames per second) and is rounded to 0.01 s; each time of rest of bottle 1 gets an error of 0.5 s and
is rounded to 0.1 s. A run with T_b < 40 s has four times of rest, the others three.

Run: python fetch.py  (standard library only). It writes extract/runs.csv, extract/rest.csv and SHA256SUMS.
runs.csv has the columns d_m (the distance between the knots), h_cm (the sag that you read), t20_mode1_s and
t20_mode2_s (the times of 20 swings). rest.csv has the columns d_m, n (0, 1, 2, ...) and t_s (the time of rest).
"""
import hashlib
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")

G = 9.81          # m/s^2
L = 0.50          # m, from the knot to the middle of each bottle
D = 1.20          # m, between the ties
S = 1.22          # m, the cord between the ties
DS = (0.20, 0.35, 0.50, 0.65, 0.80)   # m, the distances between the knots


def model(d):
    """The sag h (m), omega1, omega2 (rad/s) and T_b (s) of eq:cpl-lab-modes for the distance d."""
    h = math.sqrt(((S - d) / 2) ** 2 - ((D - d) / 2) ** 2)
    w1 = math.sqrt(G / (L + h))
    w2 = math.sqrt(G / (L + h * d / D))
    return h, w1, w2, 2 * math.pi / (w2 - w1)


def main():
    random.seed(4)
    os.makedirs(OUT, exist_ok=True)
    runs, rest = [], []
    for d in DS:
        h, w1, w2, tb = model(d)
        h_read = round(h + random.gauss(0, 0.0015), 3)
        t1 = round(20 * 2 * math.pi / w1 + random.gauss(0, 0.03), 2)
        t2 = round(20 * 2 * math.pi / w2 + random.gauss(0, 0.03), 2)
        runs.append(f"{d:.2f},{100 * h_read:.1f},{t1:.2f},{t2:.2f}")
        for n in range(4 if tb < 40 else 3):
            rest.append(f"{d:.2f},{n},{round(tb / 2 + n * tb + random.gauss(0, 0.5), 1):.1f}")
    paths = []
    for name, head, rows in (("runs.csv", "d_m,h_cm,t20_mode1_s,t20_mode2_s", runs), ("rest.csv", "d_m,n,t_s", rest)):
        path = os.path.join(OUT, name)
        with open(path, "w", newline="\n") as f:
            f.write(head + "\n" + "\n".join(rows) + "\n")
        paths.append(path)
    with open(os.path.join(HERE, "SHA256SUMS"), "w", newline="\n") as f:
        for p in paths:
            f.write(f"{hashlib.sha256(open(p, 'rb').read()).hexdigest()}  extract/{os.path.basename(p)}\n")


if __name__ == "__main__":
    main()
