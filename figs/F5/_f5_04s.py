"""F5, Chapter 4: the interpolation of the figures, from the code of examples/F5/spline.

lagrange, equal, chebyshev and natural repeat Lagrange, Equal, Chebyshev and Natural of spline.go. natural gives back
the value and the slope of the natural cubic spline, and slope_weights repeats SlopeWeights. runge is the function
1/(1 + 25x^2) of Runge, and worst is the largest error on 2001 equally spaced points of [-1, 1], as in spline_test.go.
spring repeats the simulated readings of examples/F5/diff/noisy_test.go: 0.1 sin(2 pi t) m every 0.01 s, with normal
noise of 1 mm from the generator SplitMix64 with the seed 2026 and the method of Box and Muller.
"""

import bisect
import math


def lagrange(xs, ys, x):
    s = 0.0
    for i, xi in enumerate(xs):
        w = 1.0
        for j, xj in enumerate(xs):
            if j != i:
                w *= (x - xj) / (xi - xj)
        s += ys[i] * w
    return s


def equal(a, b, n):
    return [a + (b - a) * k / (n - 1) for k in range(n)]


def chebyshev(a, b, n):
    return [(a + b) / 2 + (b - a) / 2 * math.cos(math.pi * (2 * (n - 1 - k) + 1) / (2 * n)) for k in range(n)]


def natural(x, y):
    n = len(x) - 1
    m, diag, rhs = [0.0] * (n + 1), [0.0] * (n + 1), [0.0] * (n + 1)
    for i in range(1, n):
        hl, hr = x[i] - x[i - 1], x[i + 1] - x[i]
        diag[i] = 2 * (hl + hr)
        rhs[i] = 6 * ((y[i + 1] - y[i]) / hr - (y[i] - y[i - 1]) / hl)
        if i > 1:
            w = hl / diag[i - 1]
            diag[i] -= w * hl
            rhs[i] -= w * rhs[i - 1]
    for i in range(n - 1, 0, -1):
        m[i] = (rhs[i] - (x[i + 1] - x[i]) * m[i + 1]) / diag[i]

    def piece(t):
        k = max(0, min(bisect.bisect_left(x, t) - 1, n - 1))
        h = x[k + 1] - x[k]
        a = (x[k + 1] - t) / h
        return k, h, a, 1 - a

    def at(t):
        k, h, a, b = piece(t)
        return a * y[k] + b * y[k + 1] + ((a ** 3 - a) * m[k] + (b ** 3 - b) * m[k + 1]) * h * h / 6

    def slope(t):
        k, h, a, b = piece(t)
        return (y[k + 1] - y[k]) / h - (3 * a * a - 1) * h * m[k] / 6 + (3 * b * b - 1) * h * m[k + 1] / 6

    return at, slope


def slope_weights(x, t):
    w = []
    for i in range(len(x)):
        e = [0.0] * len(x)
        e[i] = 1.0
        w.append(natural(x, e)[1](t))
    return w


def runge(x):
    return 1 / (1 + 25 * x * x)


def worst(f, g):
    return max(abs(f(-1 + i / 1000) - g(-1 + i / 1000)) for i in range(2001))


MASK = (1 << 64) - 1


def spring():
    state, y = 2026, []

    def uniform():
        nonlocal state
        state = (state + 0x9E3779B97F4A7C15) & MASK
        z = state
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK
        z ^= z >> 31
        return ((z >> 11) + 0.5) / 2 ** 53

    for i in range(401):
        u, v = uniform(), uniform()
        noise = math.sqrt(-2 * math.log(u)) * math.cos(2 * math.pi * v)
        y.append(0.1 * math.sin(2 * math.pi * i / 100) + 0.001 * noise)
    return y


_X9 = equal(-1, 1, 9)
assert f"{worst(runge, lambda x: lagrange(_X9, [runge(v) for v in _X9], x)):.2e}" == "1.05e+00"
assert f"{worst(runge, natural(equal(-1, 1, 21), [runge(v) for v in equal(-1, 1, 21)])[0]):.2e}" == "3.18e-03"
