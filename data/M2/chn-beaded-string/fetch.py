"""Make the simulated readings of the beaded string lab of M2, Chapter 5 (lab:chn-beaded-string).

These are simulated readings, not a measurement. Nothing is fetched: the script computes the readings from the model
of Section 5.6 and writes them, so that the analysis of the section can be repeated and checked. A real run of the
lab should take their place (see the doubt issue named in README.md).

The model. A piece of round elastic cord has two marks a natural length l0 = 0.800 m apart and the band constant
k_b = 6.0 N/m between them, so a tension F stretches it to l = l0 + F/k_b. In the calibration the piece hangs from
the upper mark, and a bag of mass M hangs from the lower mark, so F = M g with g = 9.81 m/s^2, for M = 0.100,
0.200, 0.300 and 0.400 kg. In the lab the marks are clamped D = 1.200 m apart. Five beads, each two nuts and two
cable ties of together m = 0.0206 kg, sit on the cord a = D/6 = 0.200 m apart. Their weight bends the cord by the
angle mg/F at each bead, so the middle bead hangs s = 4.5 a mg/F below the line of the clamps, and the cord is
longer than D by dL = 8.75 a (mg/F)^2. The tension solves F = k_b (D + dL - l0); it is 2.470 N, against 2.4 N for
a straight cord. The chain has kappa = F/a, omega_0 = sqrt(kappa/m), and with fixed ends mode n has

    f_n = (omega_0/pi) sin(n pi/12),     the shape u_nj = sin(j n pi/6),  j = 1, ..., 5.

No input is rounded: F, s, kappa, omega_0 and f_n are computed in full precision from l0, k_b, D, m and g.

The errors. With Python's random.gauss and the seed 5, in this order: each length of the calibration gets an error
of 2 mm and is rounded to 1 mm; the five beads together are weighed to the nearest gram, 103 g, with no other
error; the sag s of the middle bead gets an error of 2 mm and is rounded to 1 mm; for each mode n = 1 to 5, the
time of 10 swings gets an error of 0.006 s (about one frame at 240 frames per second at each end) and is rounded
to 0.001 s, and then the five displacements of the beads, in the frame of the largest swing, with the largest set
to 8 mm, each get an error of 0.7 mm and are rounded to 0.1 mm.

Run: python fetch.py  (standard library only). It writes extract/calibration.csv, extract/sag.csv,
extract/modes.csv, extract/shapes.csv and SHA256SUMS. calibration.csv has the columns M_kg (the mass of the bag)
and l_m (the length between the marks). sag.csv has the column s_m (the sag of the middle bead). modes.csv has the
columns n (the mode) and t10_s (the time of 10 swings). shapes.csv has the columns n and y1_mm to y5_mm (the
displacements of beads 1 to 5). The total mass of the beads, 103 g, and the distance D, 1.200 m, are in README.md.
"""
import hashlib
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")

G = 9.81          # m/s^2
L0 = 0.800        # m, natural length between the marks
KB = 6.0          # N/m, band constant of the marked piece
D = 1.200         # m, between the clamps
M_BEAD = 0.0206   # kg, two nuts and two cable ties
N = 5
LOADS = (0.100, 0.200, 0.300, 0.400)   # kg


def model():
    """The tension F (N), the sag s (m), omega_0 (rad/s) and the five frequencies f_n (Hz) of the model."""
    a = D / (N + 1)
    f_t = KB * (D - L0)
    for _ in range(100):
        f_t = KB * (D + 8.75 * a * (M_BEAD * G / f_t) ** 2 - L0)
    w0 = math.sqrt(f_t / a / M_BEAD)
    sag = 4.5 * a * M_BEAD * G / f_t
    return f_t, sag, w0, [w0 / math.pi * math.sin(n * math.pi / (2 * (N + 1))) for n in range(1, N + 1)]


def main():
    random.seed(5)
    os.makedirs(OUT, exist_ok=True)
    cal = [f"{m:.3f},{round(L0 + m * G / KB + random.gauss(0, 0.002), 3):.3f}" for m in LOADS]
    _, sag, _, freqs = model()
    sag_row = [f"{round(sag + random.gauss(0, 0.002), 3):.3f}"]
    modes, shapes = [], []
    for n, f in enumerate(freqs, start=1):
        modes.append(f"{n},{round(10 / f + random.gauss(0, 0.006), 3):.3f}")
        u = [math.sin(j * n * math.pi / (N + 1)) for j in range(1, N + 1)]
        big = max(abs(x) for x in u)
        ys = [round(8 * x / big + random.gauss(0, 0.7), 1) for x in u]
        shapes.append(f"{n}," + ",".join(f"{y:.1f}" for y in ys))
    paths = []
    for name, head, rows in (("calibration.csv", "M_kg,l_m", cal), ("sag.csv", "s_m", sag_row),
                             ("modes.csv", "n,t10_s", modes),
                             ("shapes.csv", "n,y1_mm,y2_mm,y3_mm,y4_mm,y5_mm", shapes)):
        path = os.path.join(OUT, name)
        with open(path, "w", newline="\n") as fh:
            fh.write(head + "\n" + "\n".join(rows) + "\n")
        paths.append(path)
    with open(os.path.join(HERE, "SHA256SUMS"), "w", newline="\n") as fh:
        for p in paths:
            fh.write(f"{hashlib.sha256(open(p, 'rb').read()).hexdigest()}  extract/{os.path.basename(p)}\n")


if __name__ == "__main__":
    main()
