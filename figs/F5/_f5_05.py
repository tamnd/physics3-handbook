"""F5, Chapter 5: shared numbers of the figures, from the code of examples/F5/quad.

trapezoid, simpson, romberg, legendre, gauss_nodes, gauss and running repeat Trapezoid, Simpson, Romberg, Legendre,
GaussNodes, Gauss and Running of quad.go. SplitMix repeats the generator splitmix of quad_test.go, so that the
simulated hour of the figure f5-05-opening has the same noise as Example_drift. push reads the simulated record of
data/F5/phone-push (seed 2026), one acceleration every 0.01 s, and OFFSET is the mean of its quiet readings, before
0.95 s and from 1.70 s, as in Example_phonePush.
"""

import csv
import math
import pathlib

MASK = (1 << 64) - 1


def trapezoid(f, a, b, n):
    h = (b - a) / n
    s = (f(a) + f(b)) / 2
    for i in range(1, n):
        s += f(a + i * h)
    return h * s


def simpson(f, a, b, n):
    h = (b - a) / n
    s = f(a) + f(b)
    for i in range(1, n):
        s += (4 if i % 2 else 2) * f(a + i * h)
    return h * s / 3


def romberg(f, a, b, rows):
    h = b - a
    t = [[h * (f(a) + f(b)) / 2]]
    for i in range(1, rows):
        h /= 2
        s = 0.0
        for k in range(1, 2 ** i, 2):
            s += f(a + k * h)
        row = [t[i - 1][0] / 2 + h * s]
        for j in range(1, i + 1):
            row.append(row[j - 1] + (row[j - 1] - t[i - 1][j - 1]) / (4 ** j - 1))
        t.append(row)
    return t


def legendre(n, x):
    p0, p1 = 1.0, x
    if n == 0:
        return 1.0, 0.0
    for k in range(2, n + 1):
        p0, p1 = p1, ((2 * k - 1) * x * p1 - (k - 1) * p0) / k
    return p1, n * (x * p1 - p0) / (x * x - 1)


def gauss_nodes(n):
    xs, ws = [], []
    for k in range(n):
        r = math.cos(math.pi * (k + 0.75) / (n + 0.5))
        for _ in range(100):
            p, dp = legendre(n, r)
            step = p / dp
            r -= step
            if abs(step) < 1e-15:
                break
        dp = legendre(n, r)[1]
        xs.append(r)
        ws.append(2 / ((1 - r * r) * dp * dp))
    return xs, ws


def gauss(f, a, b, n):
    t, w = gauss_nodes(n)
    c, r = (a + b) / 2, (b - a) / 2
    s = 0.0
    for tk, wk in zip(t, w):
        s += wk * f(c + r * tk)
    return r * s


def running(y, dt):
    out = [0.0] * len(y)
    for i in range(1, len(y)):
        out[i] = out[i - 1] + dt * (y[i - 1] + y[i]) / 2
    return out


class SplitMix:
    def __init__(self, seed):
        self.s = seed

    def uniform(self):
        self.s = (self.s + 0x9E3779B97F4A7C15) & MASK
        z = self.s
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK
        z ^= z >> 31
        return ((z >> 11) + 0.5) / 2.0 ** 53

    def gauss(self):
        u, v = self.uniform(), self.uniform()
        return math.sqrt(-2 * math.log(u)) * math.cos(2 * math.pi * v)


def push():
    root = pathlib.Path(__file__).resolve().parents[2]
    with open(root / "data/F5/phone-push/extract/push.csv", newline="") as fh:
        return [float(r["a_mps2"]) for r in csv.DictReader(fh)]


RAW = push()
_REST = [v for i, v in enumerate(RAW) if i < 95 or i >= 170]
OFFSET = sum(_REST) / len(_REST)

assert f"{trapezoid(math.sin, 0, math.pi, 4) - 2:.3e}" == "-1.039e-01"
assert f"{simpson(math.sin, 0, math.pi, 4) - 2:.3e}" == "4.560e-03"
assert f"{gauss(math.sin, 0, math.pi, 4) - 2:.3e}" == "-1.577e-05"
assert f"{romberg(math.sin, 0, math.pi, 6)[5][5]:.10f}" == "2.0000000000"
assert f"{OFFSET:.5f}" == "0.01626" and len(RAW) == 400
