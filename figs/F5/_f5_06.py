"""F5, Chapter 6: shared numbers of the figures, from the code of examples/F5/rk4.

euler, midpoint, step, fixed, double, Solver and implicit repeat Euler, Midpoint, Step, Fixed, Double, Solver and
Implicit of rk4.go, and L_BI and L_PO are the decay rates of ExampleEuler_stiff and ExampleImplicit.
pendulum, kepler and encke repeat Pendulum, Kepler and Encke of systems.go. GM, gm_au, gravity, jets, relativity,
model_func, read_vectors and run repeat GM, gmAU, Gravity, Jets, Relativity, Model.Func, ReadVectors and Run of
encke.go, and read the positions of data/F5/horizons-encke. Each loop adds in the order of the Go code, so the
numbers agree with the Go output to the digits it prints, which the asserts below check.
"""

import csv
import math
import pathlib


def slope(f, t, y):
    dy = [0.0] * len(y)
    f(t, y, dy)
    return dy


def along(y, a, k):
    return [y[i] + a * k[i] for i in range(len(y))]


def euler(f, t, y, h):
    return along(y, h, slope(f, t, y))


def midpoint(f, t, y, h):
    k1 = slope(f, t, y)
    k2 = slope(f, t + h / 2, along(y, h / 2, k1))
    return along(y, h, k2)


def step(f, t, y, h):
    k1 = slope(f, t, y)
    k2 = slope(f, t + h / 2, along(y, h / 2, k1))
    k3 = slope(f, t + h / 2, along(y, h / 2, k2))
    k4 = slope(f, t + h, along(y, h, k3))
    return [y[i] + h * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]) / 6 for i in range(len(y))]


def fixed(m, f, t0, y0, h, n, path=None):
    y = y0
    for i in range(n):
        y = m(f, t0 + i * h, y, h)
        if path is not None:
            path.append(y)
    return y


def double(f, t, y, h):
    one = step(f, t, y, h)
    two = step(f, t + h / 2, step(f, t, y, h / 2), h / 2)
    out = [0.0] * len(y)
    e2 = y2 = 0.0
    for i in range(len(y)):
        d = (two[i] - one[i]) / 15
        out[i] = two[i] + d
        e2 += d * d
        y2 += two[i] * two[i]
    return out, math.sqrt(e2 / y2)


class Solver:
    def __init__(self, f, t, y, h, tol):
        self.f, self.t, self.y, self.h, self.tol = f, t, y, h, tol
        self.steps = self.lost = 0

    def advance(self, t1):
        while True:
            h, last = self.h, False
            if self.t + h >= t1:
                h, last = t1 - self.t, True
            y, err = double(self.f, self.t, self.y, h)
            grow = 4.0
            if err > 0:
                grow = min(4.0, max(0.25, 0.9 * math.pow(self.tol / err, 0.2)))
            if err > self.tol:
                self.lost += 1
                self.h = h * grow
                continue
            self.steps += 1
            self.y = y
            self.t = t1 if last else self.t + h
            if not last or grow < 1:
                self.h = h * grow
            return h

    def to(self, t1, path=None):
        while self.t < t1:
            self.advance(t1)
            if path is not None:
                path.append(self.y)
        return self.y


def implicit(a, y, h):
    m00, m01 = 1 - h * a[0][0], -h * a[0][1]
    m10, m11 = -h * a[1][0], 1 - h * a[1][1]
    det = m00 * m11 - m01 * m10
    return [(m11 * y[0] - m01 * y[1]) / det, (m00 * y[1] - m10 * y[0]) / det]


L_BI, L_PO = math.log(2) / (19.9 * 60), math.log(2) / 163.47e-6


def pendulum(w2):
    def f(t, y, dy):
        dy[0] = y[1]
        dy[1] = -w2 * math.sin(y[0])
    return f


def kepler(mu):
    def f(t, y, dy):
        r2 = y[0] * y[0] + y[1] * y[1]
        s = -mu / (r2 * math.sqrt(r2))
        dy[0], dy[1] = y[2], y[3]
        dy[2], dy[3] = s * y[0], s * y[1]
    return f


GM = {"sun": 132712440041.279419, "mercury": 22031.868551, "venus": 324858.592, "earth": 403503.235625,
      "mars": 42828.375816, "jupiter": 126712764.1, "saturn": 37940584.8418, "uranus": 5794556.4,
      "neptune": 6836527.10058}
AU = 149597870.7
C = 299792.458 * 86400 / AU
PLANETS = ["mercury", "venus", "earth", "mars", "jupiter", "saturn", "uranus", "neptune"]


def gm_au(gm):
    return gm * 86400 * 86400 / (AU * AU * AU)


def encke():
    mu = gm_au(GM["sun"])
    a, e = 2.2182116, 0.8470858
    q = a * (1 - e)
    return mu, [q, 0.0, 0.0, math.sqrt(mu * (1 + e) / q)], 2 * math.pi * math.sqrt(a * a * a / mu)


def read_vectors():
    root = pathlib.Path(__file__).resolve().parents[2]
    out = {}
    with open(root / "data/F5/horizons-encke/extract/vectors.csv", newline="") as fh:
        rows = list(csv.reader(fh))
    for r in rows[1:]:
        v = [float(s) for s in [r[0]] + r[3:9]]
        out.setdefault(r[2], []).append((v[0], v[1:4], v[4:7]))
    return out


def gravity(gm):
    nb = len(gm)

    def f(t, y, dy):
        for i in range(nb + 1):
            dy[6 * i:6 * i + 3] = y[6 * i + 3:6 * i + 6]
            ax = ay = az = 0.0
            for j in range(nb):
                if j == i:
                    continue
                dx = y[6 * j] - y[6 * i]
                dyy = y[6 * j + 1] - y[6 * i + 1]
                dz = y[6 * j + 2] - y[6 * i + 2]
                r2 = dx * dx + dyy * dyy + dz * dz
                s = gm[j] / (r2 * math.sqrt(r2))
                ax += s * dx
                ay += s * dyy
                az += s * dz
            dy[6 * i + 3], dy[6 * i + 4], dy[6 * i + 5] = ax, ay, az
    return f


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def jets(r, v):
    a1, a2 = 8.711928501725e-11, 3.211550356355e-12
    d = math.sqrt(r[0] * r[0] + r[1] * r[1] + r[2] * r[2])
    q = d / 2.808
    g = 0.1112620426 * math.pow(q, -2.15) * math.pow(1 + math.pow(q, 5.093), -4.6142)
    t = cross(cross(r, v), r)
    tn = math.sqrt(t[0] * t[0] + t[1] * t[1] + t[2] * t[2])
    return [g * (a1 * r[i] / d + a2 * t[i] / tn) for i in range(3)]


def relativity(mu, r, v):
    r2 = r[0] * r[0] + r[1] * r[1] + r[2] * r[2]
    d = math.sqrt(r2)
    v2 = v[0] * v[0] + v[1] * v[1] + v[2] * v[2]
    rv = r[0] * v[0] + r[1] * v[1] + r[2] * v[2]
    s = mu / (C * C * r2 * d)
    return [s * ((4 * mu / d - v2) * r[i] + 4 * rv * v[i]) for i in range(3)]


def model_func(bodies, use_jets=False, use_gr=False):
    gm = [gm_au(GM[b]) for b in bodies]
    pull, c = gravity(gm), 6 * len(gm)

    def f(t, y, dy):
        pull(t, y, dy)
        r = [y[c + i] - y[i] for i in range(3)]
        v = [y[c + 3 + i] - y[3 + i] for i in range(3)]
        a = jets(r, v) if use_jets else [0.0, 0.0, 0.0]
        b = relativity(gm[0], r, v) if use_gr else [0.0, 0.0, 0.0]
        for i in range(3):
            dy[c + 3 + i] += a[i] + b[i]
    return f


def run(data, bodies, use_jets=False, use_gr=False, tol=1e-12, path=None):
    """The comet with the bodies, from the first row of the data, with the adaptive step. Returns the days, the
    distances from the Sun (au) and the errors (km) at the rows, and the steps and lost steps. If path is a list,
    the heliocentric x and y of the comet after each step are appended to it."""
    y = []
    for b in bodies + ["encke"]:
        _, x, v = data[b][0]
        y += x + v
    c = 6 * len(bodies)
    s = Solver(model_func(bodies, use_jets, use_gr), data["encke"][0][0], y, 1.0, tol)
    jd, rr, err = [], [], []
    for k, (t, want, _) in enumerate(data["encke"]):
        if k > 0:
            while s.t < t:
                s.advance(t)
                if path is not None:
                    path.append((s.y[c] - s.y[0], s.y[c + 1] - s.y[1]))
        sun = data["sun"][k][1]
        e2 = r2 = 0.0
        for i in range(3):
            r = s.y[c + i] - s.y[i]
            d = r - (want[i] - sun[i])
            e2 += d * d
            r2 += r * r
        jd.append(t)
        rr.append(math.sqrt(r2))
        err.append(AU * math.sqrt(e2))
    return jd, rr, err, s.steps, s.lost


MU, Y0, PERIOD = encke()


def euler_orbit(n):
    """Euler's method round one period of Encke about the Sun by itself, with n steps, as in ExampleEuler_orbit."""
    path = [Y0]
    fixed(euler, kepler(MU), 0, Y0, PERIOD / n, n, path)
    return path


def adaptive_orbit(tol):
    """The adaptive step of RK4 round one period of Encke, as in ExampleSolver: the times and states after each step,
    the lengths of the steps, and the lost steps."""
    s = Solver(kepler(MU), 0.0, Y0, 1.0, tol)
    ts, ys, hs = [0.0], [Y0], []
    while s.t < PERIOD:
        hs.append(s.advance(PERIOD))
        ts.append(s.t)
        ys.append(s.y)
    return ts, ys, hs, s.lost


def oscillator_errors():
    """The errors of y(10) for y'' = -y from y = 1 at rest, for Euler, midpoint and RK4, as in ExampleStep."""
    def osc(t, y, dy):
        dy[0], dy[1] = y[1], -y[0]
    out = {}
    for name, m in (("euler", euler), ("midpoint", midpoint), ("rk4", step)):
        out[name] = [(h, fixed(m, osc, 0, [1.0, 0.0], h, round(10 / h))[0] - math.cos(10))
                     for h in (0.2, 0.1, 0.05, 0.025, 0.0125)]
    return out


_E = euler_orbit(4828)
assert f"{math.hypot(_E[-1][0], _E[-1][1]):.3f}" == "5.341"
_T, _Y, _H, _L = adaptive_orbit(1e-10)
assert len(_H) == 250 and _L == 2 and f"{min(_H[:-1]):.3f}" == "0.374" and f"{max(_H[:-1]):.2f}" == "28.41"
assert f"{math.hypot(_Y[-1][0] - Y0[0], _Y[-1][1] - Y0[1]):.2e}" == "1.71e-07"
_O = oscillator_errors()
assert f"{_O['rk4'][1][1]:.3e}" == "-3.935e-06" and f"{_O['euler'][4][1]:.3e}" == "-5.441e-02"
