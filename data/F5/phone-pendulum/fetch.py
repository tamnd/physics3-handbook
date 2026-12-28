"""Make the simulated gyroscope readings of the large-swing pendulum lab of F5, Chapter 7 (lab:ham-large-swing).

These are simulated readings, not a measurement. Nothing is fetched: the script computes the swing of a pendulum
from a model and adds the errors of a phone gyroscope, so that the analysis of the lab can be repeated and checked.
A run with a real phone should take their place (README.md says how to record one).

The model. A phone hangs on two light strings in a V, its centre L = 0.75 m below the line of the two hooks, and
swings in the plane at right angles to that line (the strings stay taut for swings up to 90 degrees).
The angle obeys theta'' = -(g/L) sin(theta) - gamma theta', with g = 9.81 m/s^2 and a linear damping gamma = 0.004
1/s from the air. The phone is held at theta = pi/2 (the strings horizontal) until t = 1 s and is then let go.
The swing is computed with classical RK4 and the step 1e-4 s, far finer than the readings.

The errors. The gyroscope reads the rate theta' 100 times a second for 61 s (6100 readings, the first at t = 0).
Each reading gets a constant bias of 0.003 rad/s and a random error of standard deviation 0.010 rad/s, from
Python's random.gauss with the seed 7. Each reading is rounded to 0.0001 rad/s.

Run: python fetch.py  (standard library only). It writes extract/gyro.csv and SHA256SUMS. gyro.csv has the columns
t_s (the time in s) and w_rad_s (the reading of the rate in rad/s).
"""
import hashlib
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")

G, LEN, GAMMA = 9.81, 0.75, 0.004          # m/s^2, m, 1/s
T_GO, RATE, T_END = 1.0, 100, 61.0         # s, readings per s, s
BIAS, NOISE, SEED = 0.003, 0.010, 7        # rad/s, rad/s
H = 1e-4                                   # s, the step of RK4


def deriv(th, w):
    """The rates of the angle and of the angular speed."""
    return w, -(G / LEN) * math.sin(th) - GAMMA * w


def swing():
    """The true rate theta' at each reading time, by RK4 from the release at T_GO."""
    sub = round(1.0 / (RATE * H))          # steps of RK4 between readings
    n = round(T_END * RATE)
    out = []
    th, w = math.pi / 2, 0.0
    for i in range(n):
        t = i / RATE
        out.append(w if t >= T_GO else 0.0)
        if t + 1e-12 < T_GO:
            continue
        for _ in range(sub):
            k1 = deriv(th, w)
            k2 = deriv(th + H / 2 * k1[0], w + H / 2 * k1[1])
            k3 = deriv(th + H / 2 * k2[0], w + H / 2 * k2[1])
            k4 = deriv(th + H * k3[0], w + H * k3[1])
            th += H / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
            w += H / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
    return out


def main():
    rng = random.Random(SEED)
    os.makedirs(OUT, exist_ok=True)
    true = swing()
    read = [w + BIAS + rng.gauss(0.0, NOISE) for w in true]
    rows = [f"{i / RATE:.2f},{round(r, 4) + 0.0:.4f}" for i, r in enumerate(read)]   # + 0.0 turns -0.0 into 0.0
    path = os.path.join(OUT, "gyro.csv")
    with open(path, "w", newline="\n") as f:
        f.write("t_s,w_rad_s\n" + "\n".join(rows) + "\n")
    with open(os.path.join(HERE, "SHA256SUMS"), "w", newline="\n") as f:
        f.write(f"{hashlib.sha256(open(path, 'rb').read()).hexdigest()}  extract/gyro.csv\n")


if __name__ == "__main__":
    main()
