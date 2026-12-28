"""Make the simulated readings of the phone push lab of F5, Chapter 4 (lab:drv-phone-push).

These are simulated readings, not a measurement. Nothing is fetched: the script computes the readings from a model
and writes them, so that the analysis of the lab can be repeated and checked. A real run of the lab should take their
place.

The model. A phone lies flat on a table, and a finger pushes it along its long axis. The push gives the acceleration
P sin^2(pi (t - t0)/tau) for t0 < t < t0 + tau, with P = 20 m/s^2, t0 = 1.003 s and tau = 0.15 s. While the phone
moves, kinetic friction gives the deceleration mu g with mu = 0.25 and g = 9.81 m/s^2. The phone starts to move when
the push exceeds mu g, and it stays at rest once its speed reaches 0. The motion is integrated in steps of 10 us.
The accelerometer reads the acceleration along the axis every 0.01 s from t = 0, for 4 s, with an offset of
0.018 m/s^2 and a random error with a standard deviation of 0.030 m/s^2 (Python's random.gauss with the seed 2026).
Each reading is rounded to 0.001 m/s^2. The ruler reading is the distance from the start to the end of the slide,
rounded to 1 mm, with a standard uncertainty of 2 mm for the two marks.

Run: python fetch.py  (standard library only). It writes extract/push.csv with the columns t_s (the time in s) and
a_mps2 (the acceleration along the long axis in m/s^2), extract/ruler.csv with the slide distance, and SHA256SUMS.
"""
import hashlib
import math
import os
import random

G, MU = 9.81, 0.25
P, T0, TAU = 20.0, 1.003, 0.15
DT, N = 0.01, 400
OFFSET, SIGMA = 0.018, 0.030
STEP = 1e-5
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")


def push(t):
    return P * math.sin(math.pi * (t - T0) / TAU) ** 2 if T0 < t < T0 + TAU else 0.0


def accel(t, v):
    """The acceleration of the phone at the time t and the speed v."""
    if v > 0:
        return push(t) - MU * G
    return max(0.0, push(t) - MU * G)


def motion():
    """The true acceleration at each sample time, and the distance of the slide."""
    out, t, v, x, j = [], 0.0, 0.0, 0.0, 0
    while j < N:
        if t >= j * DT - STEP / 2:
            out.append(accel(j * DT, v))
            j += 1
        a = accel(t, v)
        v2 = max(0.0, v + a * STEP)
        x += (v + v2) / 2 * STEP
        v, t = v2, t + STEP
    return out, x


def main():
    random.seed(2026)
    os.makedirs(OUT, exist_ok=True)
    acc, dist = motion()
    p1 = os.path.join(OUT, "push.csv")
    with open(p1, "w", newline="\n") as f:
        f.write("t_s,a_mps2\n")
        for j, a in enumerate(acc):
            f.write(f"{j * DT:.2f},{a + OFFSET + random.gauss(0, SIGMA):.3f}\n")
    p2 = os.path.join(OUT, "ruler.csv")
    with open(p2, "w", newline="\n") as f:
        f.write("quantity,value_m,u_m\n")
        f.write(f"slide distance,{dist:.3f},0.002\n")
    with open(os.path.join(HERE, "SHA256SUMS"), "w", newline="\n") as f:
        for p in (p1, p2):
            f.write(f"{hashlib.sha256(open(p, 'rb').read()).hexdigest()}  extract/{os.path.basename(p)}\n")


if __name__ == "__main__":
    main()
