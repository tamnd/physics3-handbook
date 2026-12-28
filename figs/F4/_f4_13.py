"""Shared numbers of F4, Chapter 13: the calculus of variations.

The race (opening, sections 1 to 3): a track from the start (0, 0) to the end X = 2.0 m along and H = 1.0 m down,
with the depth y measured downward and g = 9.81 m/s^2. A bead that slides from rest has v = sqrt(2 g y); a solid
marble that rolls has v = sqrt(2 g y/K), K = 7/5, so all its times are sqrt(K) = 1.18 times longer.
The straight ramp: 2.236 m, 1.0096 s sliding and 1.1946 s rolling.
The cycloid through the end: phi = 3.50837 rad (201.0 degrees), R = 0.51720 m, the time phi sqrt(R/g) = 0.80556 s
(rolling 0.95316 s), the lowest point 2R = 1.0344 m deep at x = pi R = 1.6248 m, 3.44 cm below the end, the length
2.446 m. The bead is at the bottom after pi sqrt(R/g) = 0.72135 s.
The circle of fig:var-predict: centre (1.25, 0), radius 1.25 m, 0.83031 s. The drop with a level run: 0.90305 s.
The parabolas y = x/2 + a x (2 - x): 1.0096, 0.8625, 0.8302 and 0.8808 s for a = 0, 0.25, 0.5 and 1.0; the least
time 0.8301 s at a = 0.52.

cycloid_through(X, H)  phi and R of the cycloid from the start through the end (X, H).
cycloid(phi, R)        the points x = R (phi - sin phi), y = R (1 - cos phi) = 2 R sin^2(phi/2).
circle(th)             the points of the circle track for the angle th turned from the start, x = r (1 - cos th),
                       y = r sin th (the forms with sin^2 keep the first steps of a dense track apart).
walk(x, y, k)          the times at the points of a track given by dense arrays x, y from the start, for a bead
                       (k = 1) or a rolling marble (k = 7/5): the sum of ds/v with v at the middle of each step.
at_time(t, ts, x, y)   the point of the track reached at the time t.
family_time(a, N)      the sliding time on the parabola y = x/2 + a x (2 - x), with x = u^2 and the midpoint rule.
length(x, y)           the length of a track given by dense arrays.

The chain (section 4): 2.0 m between nails 1.5 m apart, a = 0.55504 m from sinh u = 4u/3, the sag 0.58867 m and
61.0 degrees at the nails; a parabola of the same length, z = k x^2 with k = 1.06595 per metre, sags 0.59960 m.
catenary_a(L, s)       a of the catenary of length L between nails at the same height s apart.
parabola_k(L, s)       k of the parabola k x^2 of the same length.
"""

import math

import numpy as np

G, X, H, K_ROLL = 9.81, 2.0, 1.0, 7 / 5


def bisect(f, a, b, n=200):
    fa = f(a)
    for _ in range(n):
        m = 0.5 * (a + b)
        fm = f(m)
        if fa * fm <= 0:
            b = m
        else:
            a, fa = m, fm
    return 0.5 * (a + b)


def cycloid_through(x, h):
    phi = bisect(lambda p: (p - math.sin(p)) / (1 - math.cos(p)) - x / h, 1e-6, 2 * math.pi - 1e-6)
    return phi, h / (1 - math.cos(phi))


def cycloid(phi, r):
    phi = np.asarray(phi, float)
    return r * (phi - np.sin(phi)), 2 * r * np.sin(phi / 2) ** 2


PHI, R = cycloid_through(X, H)
T_CYC = PHI * math.sqrt(R / G)
T_BOTTOM = math.pi * math.sqrt(R / G)
assert round(PHI, 5) == 3.50837 and round(R, 5) == 0.51720 and round(T_CYC, 5) == 0.80556

R_CIRC = 1.25
TH_END = math.pi - math.acos(0.6)


def circle(th):
    th = np.asarray(th, float)
    return 2 * R_CIRC * np.sin(th / 2) ** 2, R_CIRC * np.sin(th)


def walk(x, y, k=1.0):
    x, y = np.asarray(x, float), np.asarray(y, float)
    ds = np.hypot(np.diff(x), np.diff(y))
    ym = 0.5 * (y[1:] + y[:-1])
    return np.concatenate([[0.0], np.cumsum(ds / np.sqrt(2 * G * ym / k))])


def at_time(t, ts, x, y):
    return np.array([np.interp(t, ts, x), np.interp(t, ts, y)])


def length(x, y):
    return float(np.sum(np.hypot(np.diff(x), np.diff(y))))


def family_time(a, n=600):
    u = (np.arange(n) + 0.5) * math.sqrt(X) / n
    x = u * u
    y = x / 2 + a * x * (X - x)
    yp = 0.5 + a * (X - 2 * x)
    return float(np.sum(2 * u * np.sqrt((1 + yp * yp) / (2 * G * y))) * math.sqrt(X) / n)


def dense_cycloid(n=40000):
    """The cycloid from the start to the end, dense near the start, where it runs straight down."""
    return cycloid(PHI * np.linspace(0, 1, n + 1) ** 2, R)


def dense_circle(n=40000):
    return circle(TH_END * np.linspace(0, 1, n + 1) ** 2)


def dense_ramp(n=4000):
    s = np.linspace(0, 1, n + 1) ** 2
    return X * s, H * s


def dense_drop(n=4000):
    """The drop of H straight down and the level run of X; the corner is taken as sharp, with no loss of speed."""
    s = np.linspace(0, 1, n + 1) ** 2
    x = np.concatenate([np.zeros(n + 1), X * np.linspace(0, 1, n + 1)[1:]])
    y = np.concatenate([H * s, np.full(n, H)])
    return x, y


T_RAMP = math.sqrt(2 * (X * X + H * H) / (G * H))
T_DROP = 2 * math.sqrt(2 * H / G)
assert round(T_RAMP, 4) == 1.0096 and round(T_DROP, 4) == 0.9030
assert abs(walk(*dense_cycloid())[-1] - T_CYC) < 2e-4
assert round(walk(*dense_circle())[-1], 3) == 0.830
assert round(family_time(0.5), 4) == 0.8302


def catenary_a(ell, s):
    u = bisect(lambda u: math.sinh(u) - ell / s * u, 1e-3, 20)
    return s / 2 / u


def parabola_k(ell, s, n=4000):
    def plen(k):
        x = (np.arange(n) + 0.5) * (s / 2) / n
        return 2 * float(np.sum(np.sqrt(1 + 4 * k * k * x * x))) * (s / 2) / n
    return bisect(lambda k: plen(k) - ell, 1e-6, 50)


A_CHAIN = catenary_a(2.0, 1.5)
K_CHAIN = parabola_k(2.0, 1.5)
assert round(A_CHAIN, 5) == 0.55504 and round(K_CHAIN * 0.75 ** 2, 4) == 0.5996
