"""Make the simulated readings of the magnet and pipe lab of E1, Chapter 10 (lab:far-magnet-pipe).

These are simulated readings, not a measurement. Nothing is fetched: the script computes the times of the fall from
the model of the eddy-current drag in Section 10.5 and adds random errors, so that the analysis of the lab can be
repeated and checked. A real run of the lab should take their place (see the doubt issue #485, named in README.md).

The model (ex:far-pipe-speed). A small magnet of mass M = 5.9 g and moment mu = 0.80 A m^2 falls along the axis of a
pipe of length L = 1.00 m, mean radius a = 8.0 mm and wall w = 1.0 mm, of conductivity sigma. The drag per unit
speed is k = 45 mu0^2 mu^2 sigma w / (1024 a^4) [levin2006], so the terminal speed is v_t = M g/k. From rest, the
speed approaches v_t with the time constant v_t/g, so the time of the fall through the pipe is L/v_t + v_t/g.
The pipes are copper, sigma = 4.9e7 S/m, and aluminium 6063, sigma = 3.2e7 S/m; g = 9.81 m/s^2 and
mu0 = 1.25663706127e-6 N/A^2. The model times are 9.19 s and 6.01 s.

The errors. Ten runs for each pipe. Each time gets a random error of 0.10 s, the error of the start with the tap of a
pen, from numpy's default_rng with the seed 2: first the ten copper runs, then the ten aluminium runs. Each time is
rounded to 0.01 s, as a phone stopwatch shows it.

Run: python fetch.py  (needs numpy). It writes extract/times.csv and SHA256SUMS. times.csv has the columns pipe
(Cu or Al6063), run (1 to 10) and t_s (the time of the fall in s).
"""
import hashlib
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")

G = 9.81                                   # m/s^2
MU0 = 1.25663706127e-6                     # N/A^2
MASS, MU, A, W, LEN = 5.9e-3, 0.80, 8.0e-3, 1.0e-3, 1.00
PIPES = (("Cu", 4.9e7), ("Al6063", 3.2e7))
N, ERR, SEED = 10, 0.10, 2


def fall_time(sigma):
    """The time of the fall through the pipe from rest: L/v_t plus the delay v_t/g of the start."""
    k = 45.0 * MU0 * MU0 * MU * MU * sigma * W / (1024.0 * A**4)
    vt = MASS * G / k
    return LEN / vt + vt / G


def main():
    rng = np.random.default_rng(SEED)
    os.makedirs(OUT, exist_ok=True)
    rows = []
    for name, sigma in PIPES:
        ts = fall_time(sigma) + ERR * rng.standard_normal(N)
        rows += [f"{name},{i + 1},{t:.2f}" for i, t in enumerate(ts)]
    path = os.path.join(OUT, "times.csv")
    with open(path, "w", newline="\n") as f:
        f.write("pipe,run,t_s\n" + "\n".join(rows) + "\n")
    with open(os.path.join(HERE, "SHA256SUMS"), "w", newline="\n") as f:
        f.write(f"{hashlib.sha256(open(path, 'rb').read()).hexdigest()}  extract/times.csv\n")


if __name__ == "__main__":
    main()
