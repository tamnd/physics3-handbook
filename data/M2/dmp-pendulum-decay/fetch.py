"""Make the simulated readings of the pendulum decay lab of M2, Chapter 2 (lab:dmp-pendulum-decay).

These are simulated readings, not a measurement. Nothing is fetched: the script computes the readings from a model
and writes them, so that the analysis of Section 2.6 can be repeated and checked. A real run of the lab should take
their place (see the doubt issue named in README.md).

The model. A bottle of 0.50 L, filled with sand and water to the mass m = 0.950 kg, 6.5 cm across and 20 cm tall,
hangs on a thread with its centre L = 1.000 m below the pivot. Its horizontal displacement x obeys

    M x'' = -K x - b x' - c x'|x'|

with, in air, M = m, K = m g / L, a linear loss b = 0.0019 kg/s at the pivot, and the quadratic drag
c = (1/2) C_D rho_air D h with C_D = 1.2 and rho_air = 1.2 kg/m^3. In water, the water that the bottle pushes along
adds the mass rho V to M, the buoyancy takes rho V g from the weight, so K = (m - rho V) g / L, b = 0.030 kg/s and
c = (1/2) C_D rho D h with rho = 1000 kg/m^3. The equation is integrated with RK4 in steps of 0.5 ms from rest at
the start amplitude. Each turning point is found by a parabola through the three samples around it. Tracker follows
a tape flag on the thread, l_f = 0.600 m below the pivot, so the flag moves by x l_f / L. Each flag reading gets a
random error with a standard deviation of 0.5 mm (Python's random.gauss with the seed 2026) and is rounded to
0.1 mm; each time is rounded to 0.01 s.

Run: python fetch.py  (standard library only). It writes extract/air.csv (each maximum on the side of the start, for
100 swings), extract/water.csv (each turning point on both sides, for 12 half swings) and SHA256SUMS. The columns are
n (the number of the swing in air, of the half swing in water), t_s (the time in s), flag_mm (the amplitude at the
flag in mm) and bob_mm (flag_mm times L / l_f, in mm, rounded to 0.1 mm).
"""
import hashlib
import math
import os
import random

G = 9.81
M_BOB, L, L_FLAG = 0.950, 1.000, 0.600
D, H, V = 0.065, 0.20, 0.50e-3
CD = 1.2
RHO_AIR, RHO_W = 1.2, 1000.0
SIGMA_MM = 0.5
DT = 5e-4
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")

AIR = dict(M=M_BOB, K=M_BOB * G / L, b=0.0019, c=0.5 * CD * RHO_AIR * D * H, x0=0.150, both=False, count=100)
WATER = dict(M=M_BOB + RHO_W * V, K=(M_BOB - RHO_W * V) * G / L, b=0.030, c=0.5 * CD * RHO_W * D * H, x0=0.080,
             both=True, count=12)


def turning_points(M, K, b, c, x0, both, count):
    """The times and the amplitudes |x| of the turning points: the maxima on the side of the start (both=False)
    or all of them (both=True), up to `count` after the start."""
    def acc(x, v):
        return (-K * x - b * v - c * v * abs(v)) / M

    out = [(0.0, x0)]
    t, x, v = 0.0, x0, 0.0
    prev = [(t, x, v)]
    while len(out) <= count:
        k1x, k1v = v, acc(x, v)
        k2x, k2v = v + DT * k1v / 2, acc(x + DT * k1x / 2, v + DT * k1v / 2)
        k3x, k3v = v + DT * k2v / 2, acc(x + DT * k2x / 2, v + DT * k2v / 2)
        k4x, k4v = v + DT * k3v, acc(x + DT * k3x, v + DT * k3v)
        x += DT * (k1x + 2 * k2x + 2 * k3x + k4x) / 6
        v += DT * (k1v + 2 * k2v + 2 * k3v + k4v) / 6
        t += DT
        prev = (prev + [(t, x, v)])[-3:]
        if len(prev) == 3 and prev[0][2] * prev[1][2] <= 0 and prev[1][2] != prev[0][2] and t > 2 * DT:
            (ta, xa, _), (tb, xb, _), (tc, xc, _) = prev
            den = xa - 2 * xb + xc
            d = (xa - xc) / (2 * den) if den else 0.0
            tt, xx = ta + (1 + d) * DT, xb - (xa - xc) * d / 4
            if both or xx > 0:
                out.append((tt, abs(xx)))
            prev = prev[-1:]
    return out


def write(name, rows):
    path = os.path.join(OUT, name)
    with open(path, "w", newline="\n") as f:
        f.write("n,t_s,flag_mm,bob_mm\n")
        for n, (t, a) in enumerate(rows):
            flag = round(1000 * a * L_FLAG / L + random.gauss(0, SIGMA_MM), 1)
            f.write(f"{n},{t:.2f},{flag:.1f},{flag * L / L_FLAG:.1f}\n")
    return path


def main():
    random.seed(2026)
    os.makedirs(OUT, exist_ok=True)
    paths = [write("air.csv", turning_points(**AIR)), write("water.csv", turning_points(**WATER))]
    with open(os.path.join(HERE, "SHA256SUMS"), "w", newline="\n") as f:
        for p in paths:
            f.write(f"{hashlib.sha256(open(p, 'rb').read()).hexdigest()}  extract/{os.path.basename(p)}\n")


if __name__ == "__main__":
    main()
