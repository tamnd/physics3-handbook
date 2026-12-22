"""F3, Chapter 7: the shared fields, paths and tools of the figures of Line and surface integrals.

- the hill of the opening and of ex:lsi-walker, h = H0 cos^2(pi r / (2 R)) for r < R and 0 outside, with H0 = 120 m
  and R = 800 m: the steepest slope is H0 pi / (2 R) = 0.236, an angle of 13.3 degrees (asserted);
- the two routes from the foot S = (0, -800 m) to the top: the straight one north (0.80 km on the map) and a spiral of
  1.25 turns with r falling linearly with the angle (asserted: 3.31 km on the map and along the ground; the steep route is 0.811 km along the ground);
- the work of gravity on a walker of 70 kg on each route, -m g (h(B) - h(A)) = -82.4 kJ with g = 9.81 m/s^2;
- the fields of the examples: F = (2xy, x^2) with the potential phi = x^2 y, the swirl (-y, x) and the field of a
  wire (-y, x)/(x^2 + y^2);
- the simulated GPS and barometer track up Nui Ba Den (sec:lsi-paths-data) on the SRTM grid of data/F3/elevation-hill.

The tools: line integrals by Gauss-Legendre quadrature on each piece of a path, a running integral along a polyline,
and the track simulation with a fixed seed.
"""

from __future__ import annotations

import math

import numpy as np
from _f3_05 import DX, DY, srtm

G = 9.81                                    # m/s^2, \const{g} of the book
MASS = 70.0                                 # kg, the walker
H0, RH = 120.0, 800.0                       # m, the hill of the opening
START = np.array([0.0, -RH])                # the foot of both routes
TURNS = 1.25                                # the turns of the spiral route
XG, WG = np.polynomial.legendre.leggauss(12)


# ------------------------------------------------------------------------------------------ the hill and its routes
def hill(x, y):
    r = math.hypot(x, y)
    return H0 * math.cos(math.pi * r / (2 * RH)) ** 2 if r < RH else 0.0


def straight(t):
    """The steep route, t from 0 to 1: north from the foot to the top."""
    return START * (1 - t)


def spiral(t):
    """The easy route, t from 0 to 1: 1.25 turns, anticlockwise, with r falling linearly from R to 0."""
    r = RH * (1 - t)
    a = -math.pi / 2 + 2 * math.pi * TURNS * t
    return np.array([r * math.cos(a), r * math.sin(a)])


def polyline(route, n: int = 2000) -> np.ndarray:
    """The route as n + 1 points (x, y, h) in metres."""
    ts = np.linspace(0, 1, n + 1)
    return np.array([[*route(t), hill(*route(t))] for t in ts])


def lengths(pts) -> tuple[np.ndarray, np.ndarray]:
    """The running length on the map and along the ground of a polyline of points (x, y, h)."""
    d = np.diff(pts, axis=0)
    return (np.r_[0, np.cumsum(np.hypot(d[:, 0], d[:, 1]))],
            np.r_[0, np.cumsum(np.sqrt(np.sum(d * d, axis=1)))])


ROUTES = {"steep": polyline(straight), "easy": polyline(spiral)}
W_GRAVITY = -MASS * G * (hill(0, 0) - hill(*START))
assert hill(*START) == 0.0 and hill(0, 0) == H0 and round(W_GRAVITY / 1000, 1) == -82.4
assert round(math.degrees(math.atan(H0 * math.pi / (2 * RH))), 1) == 13.3
_ls, _lg = lengths(ROUTES["easy"])
assert round(_ls[-1] / 1000, 2) == 3.31 and round(_lg[-1] / 1000, 2) == 3.31
assert round(lengths(ROUTES["steep"])[1][-1] / 1000, 3) == 0.811


def running_gravity_work(pts) -> np.ndarray:
    """The running work of gravity, sum of F . dl = -m g dh over the pieces, in joules."""
    return np.r_[0, np.cumsum(-MASS * G * np.diff(pts[:, 2]))]


for _p in ROUTES.values():
    assert abs(running_gravity_work(_p)[-1] - W_GRAVITY) < 1e-6


# ------------------------------------------------------------------------------------------ fields of the plane
def f_grad(x, y):
    """F = (2xy, x^2), the gradient of phi = x^2 y."""
    return np.array([2 * x * y, x * x])


def phi(x, y):
    return x * x * y


def swirl(x, y):
    return np.array([-y, x])


def wire(x, y):
    """The direction field of a wire along z through the origin, (-y, x)/(x^2 + y^2)."""
    s2 = x * x + y * y
    return np.array([-y, x]) / s2


def line_integral(field, path, dpath, t0: float = 0.0, t1: float = 1.0, pieces: int = 16) -> float:
    """The integral of field . dr along r = path(t), dr/dt = dpath(t), by Gauss-Legendre on `pieces` pieces."""
    total = 0.0
    edges = np.linspace(t0, t1, pieces + 1)
    for a, b in zip(edges[:-1], edges[1:]):
        for xg, wg in zip(XG, WG):
            t = (a + b) / 2 + (b - a) / 2 * xg
            total += (b - a) / 2 * wg * float(np.dot(field(*path(t)), dpath(t)))
    return total


def running_integral(field, pts) -> np.ndarray:
    """The running sum of field(midpoint) . (r_{i+1} - r_i) along a polyline in the plane."""
    pts = np.asarray(pts, float)
    mid = (pts[1:] + pts[:-1]) / 2
    d = np.diff(pts, axis=0)
    return np.r_[0, np.cumsum([float(np.dot(field(*m), v)) for m, v in zip(mid, d)])]


# the three paths from O = (0, 0) to P = (1, 2): the straight line, the parabola y = 2 x^2 and the two legs
PATHS = {
    "line": (lambda t: np.array([t, 2 * t]), lambda t: np.array([1.0, 2.0])),
    "parabola": (lambda t: np.array([t, 2 * t * t]), lambda t: np.array([1.0, 4 * t])),
}


def legs(field) -> float:
    """Along the x axis from (0, 0) to (1, 0), then up from (1, 0) to (1, 2)."""
    return (line_integral(field, lambda t: np.array([t, 0.0]), lambda t: np.array([1.0, 0.0]))
            + line_integral(field, lambda t: np.array([1.0, 2 * t]), lambda t: np.array([0.0, 2.0])))


for _f, _want in ((f_grad, {"line": 2.0, "parabola": 2.0}), (swirl, {"line": 0.0, "parabola": 2 / 3})):
    for _k, (_p, _dp) in PATHS.items():
        assert abs(line_integral(_f, _p, _dp) - _want[_k]) < 1e-12
assert abs(legs(f_grad) - 2.0) < 1e-12 and abs(legs(swirl) - 2.0) < 1e-12


def circle_path(c, r):
    return (lambda t: np.array([c[0] + r * math.cos(t), c[1] + r * math.sin(t)]),
            lambda t: np.array([-r * math.sin(t), r * math.cos(t)]))


assert abs(line_integral(wire, *circle_path((0, 0), 1.0), 0, 2 * math.pi) - 2 * math.pi) < 1e-12
assert abs(line_integral(wire, *circle_path((2.2, 0.5), 0.7), 0, 2 * math.pi)) < 1e-10


# ------------------------------------------------------------------------------------------ the track up Nui Ba Den
XS, YS, HGRID = srtm()
WAYPOINTS = np.array([(1900, -2000), (1300, -1550), (900, -1250), (650, -800), (350, -560), (430, -280),
                      (160, -150), (0, 0)], float)
FIX = 10.0                                   # s between two fixes
SPEED = 0.5                                  # m/s along the map, the simulated walk
SIGMA_GPS, TAU_GPS = 3.0, 60.0               # m, s: the simulated GPS error and the time over which it changes
SIGMA_BARO = 0.3                             # m, the simulated noise of the barometer heights
SEED = 7


def height(x, y) -> float:
    """The SRTM height at (x, y) in metres from the top, bilinear between the grid points."""
    u = np.clip((x - XS[0]) / DX, 0, len(XS) - 1.000001)
    w = np.clip((y - YS[0]) / DY, 0, len(YS) - 1.000001)
    i, j = int(u), int(w)
    a, b = u - i, w - j
    H = HGRID
    return float((1 - a) * (1 - b) * H[j, i] + a * (1 - b) * H[j, i + 1] + (1 - a) * b * H[j + 1, i]
                 + a * b * H[j + 1, i + 1])


def _smooth_route(n: int = 4000, fix: float = FIX) -> np.ndarray:
    """The route through the waypoints, as a Catmull-Rom curve, then cut into pieces of equal length."""
    P = np.vstack([WAYPOINTS[0], WAYPOINTS, WAYPOINTS[-1]])
    pts = []
    for k in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[k - 1], P[k], P[k + 1], P[k + 2]
        for t in np.linspace(0, 1, n // len(WAYPOINTS), endpoint=False):
            pts.append(0.5 * (2 * p1 + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t
                              + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    pts.append(P[-2])
    pts = np.array(pts)
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(pts, axis=0).T))]
    n_fix = int(s[-1] / (SPEED * fix))
    si = np.linspace(0, s[-1], n_fix + 1)
    return np.stack([np.interp(si, s, pts[:, 0]), np.interp(si, s, pts[:, 1])], axis=1)


TRUE_XY = _smooth_route()
TRUE_H = np.array([height(*p) for p in TRUE_XY])
_rng = np.random.default_rng(SEED)
_rho = math.exp(-FIX / TAU_GPS)
_err = np.zeros_like(TRUE_XY)
_err[0] = _rng.normal(0, SIGMA_GPS, 2)
for _k in range(1, len(_err)):
    _err[_k] = _rho * _err[_k - 1] + math.sqrt(1 - _rho**2) * _rng.normal(0, SIGMA_GPS, 2)
GPS_XY = TRUE_XY + _err
BARO_H = TRUE_H + _rng.normal(0, SIGMA_BARO, len(TRUE_H))
BARO_H = BARO_H - BARO_H[0] + TRUE_H[0]      # the barometer is set to the map height at the start
