"""F5, Chapter 7: shared numbers of the figures, from the code of examples/F5/verlet.

euler, symplectic_euler, leapfrog, oscillator, pendulum, kepler, energy and axis repeat Euler, SymplecticEuler,
Leapfrog, Oscillator, Pendulum, Kepler, Energy and Axis of verlet.go, and rk4 repeats Step of examples/F5/rk4 for a
state (q, p). earth runs the planet of ExampleRun_earth, and patch carries the disk of the pendulum of Section 7.1.
perihelion, start, turns and adapt repeat Perihelion of verlet.go and start, turn and adapt of orbits_test.go.
read_gyro, swing and leapfrog_period repeat readGyro, Example_swing and LeapfrogPeriod of swing_test.go, on the
simulated readings of data/F5/phone-pendulum. Each loop adds in the order of the Go code, so the numbers agree with
the Go output to the digits it prints.
"""

import csv
import math
import pathlib

GM = 4 * math.pi * math.pi


def oscillator(q, a):
    for i in range(len(q)):
        a[i] = -q[i]


def pendulum(q, a):
    a[0] = -math.sin(q[0])


def kepler(q, a):
    r2 = q[0] * q[0] + q[1] * q[1]
    s = -GM / (r2 * math.sqrt(r2))
    a[0], a[1] = s * q[0], s * q[1]


def euler(acc, q, p, h):
    a = [0.0] * len(q)
    acc(q, a)
    for i in range(len(q)):
        q[i] += h * p[i]
        p[i] += h * a[i]


def symplectic_euler(acc, q, p, h):
    a = [0.0] * len(q)
    acc(q, a)
    for i in range(len(p)):
        p[i] += h * a[i]
    for i in range(len(q)):
        q[i] += h * p[i]


def leapfrog(acc, q, p, h):
    a = [0.0] * len(q)
    acc(q, a)
    for i in range(len(p)):
        p[i] += h / 2 * a[i]
    for i in range(len(q)):
        q[i] += h * p[i]
    acc(q, a)
    for i in range(len(p)):
        p[i] += h / 2 * a[i]


def rk4(acc, q, p, h):
    """One step of RK4 for q' = p, p' = a(q), in place."""
    n = len(q)
    a = [0.0] * n
    acc(q, a)
    k1q, k1p = list(p), list(a)
    q2 = [q[i] + h / 2 * k1q[i] for i in range(n)]
    k2q = [p[i] + h / 2 * k1p[i] for i in range(n)]
    acc(q2, a)
    k2p = list(a)
    q3 = [q[i] + h / 2 * k2q[i] for i in range(n)]
    k3q = [p[i] + h / 2 * k2p[i] for i in range(n)]
    acc(q3, a)
    k3p = list(a)
    q4 = [q[i] + h * k3q[i] for i in range(n)]
    k4q = [p[i] + h * k3p[i] for i in range(n)]
    acc(q4, a)
    k4p = list(a)
    for i in range(n):
        q[i] = q[i] + h * (k1q[i] + 2 * k2q[i] + 2 * k3q[i] + k4q[i]) / 6
        p[i] = p[i] + h * (k1p[i] + 2 * k2p[i] + 2 * k3p[i] + k4p[i]) / 6


def energy(q, p):
    return (p[0] * p[0] + p[1] * p[1]) / 2 - GM / math.hypot(q[0], q[1])


def axis(e):
    return -GM / (2 * e)


def earth(method, years, steps=32, ecc=0.0167):
    """The Earth from perihelion with steps a year: for each year, the semi-major axis at its end and the largest
    size of E/E0 - 1 in it. The run stops after the first year in which the energy is no longer negative."""
    r = 1 - ecc
    q, p = [r, 0.0], [0.0, math.sqrt(GM * (1 + ecc) / r)]
    e0 = energy(q, p)
    h = 1 / steps
    out = []
    for _ in range(years):
        worst = 0.0
        for _ in range(steps):
            method(kepler, q, p, h)
            e = energy(q, p)
            worst = max(worst, abs(e / e0 - 1))
        out.append((axis(e) if e < 0 else math.inf, worst))
        if e >= 0:
            break
    return out


def area(pts):
    """The area inside a closed polygon, by the shoelace formula."""
    s = 0.0
    for i in range(len(pts)):
        x1, y1 = pts[i - 1]
        x2, y2 = pts[i]
        s += x1 * y2 - x2 * y1
    return s / 2


def disk(c=(1.2, 0.0), r=0.35, n=720):
    return [(c[0] + r * math.cos(2 * math.pi * k / n), c[1] + r * math.sin(2 * math.pi * k / n)) for k in range(n)]


def swing_rk4(q, p, h):
    """rk4 on the pendulum, for one state of numbers, with the same sums."""
    k1q, k1p = p, -math.sin(q)
    k2q, k2p = p + h / 2 * k1p, -math.sin(q + h / 2 * k1q)
    k3q, k3p = p + h / 2 * k2p, -math.sin(q + h / 2 * k2q)
    k4q, k4p = p + h * k3p, -math.sin(q + h * k3q)
    return q + h * (k1q + 2 * k2q + 2 * k3q + k4q) / 6, p + h * (k1p + 2 * k2p + 2 * k3p + k4p) / 6


def swing_euler(q, p, h):
    return q + h * p, p + h * -math.sin(q)


def swing_leapfrog(q, p, h):
    p += h / 2 * -math.sin(q)
    q += h * p
    return q, p + h / 2 * -math.sin(q)


def patch(step, h, times, pts=None):
    """Carries the points pts (default the disk) on the pendulum by step, one of the swing functions, with the step
    h. Gives back the points at each time in times, whole numbers in increasing order."""
    pts = disk() if pts is None else list(pts)
    per = int(round(1 / h))
    out, t = {}, 0
    for end in times:
        while t < end:
            for _ in range(per):
                pts = [step(q, p, h) for q, p in pts]
            t += 1
        out[end] = pts
    return out


def perihelion(q, p):
    """The angle of the Laplace-Runge-Lenz vector, the direction of the perihelion."""
    ell = q[0] * p[1] - q[1] * p[0]
    r = math.hypot(q[0], q[1])
    return math.atan2(-p[0] * ell - GM * q[1] / r, p[1] * ell - GM * q[0] / r)


def start(e):
    """The state at perihelion of an orbit with a = 1 au and the eccentricity e."""
    r = 1 - e
    return [r, 0.0], [0.0, math.sqrt(GM * (1 + e) / r)]


def turns(e, n, orbits):
    """The leapfrog with n steps an orbit: the states after each orbit, and the unwrapped angle of the perihelion
    at the start and after each orbit."""
    q, p = start(e)
    h = 1.0 / n
    last = perihelion(q, p)
    angles, states = [last], [(list(q), list(p))]
    for _ in range(orbits):
        for _ in range(n):
            leapfrog(kepler, q, p, h)
        w = perihelion(q, p)
        d = w - last
        d -= 2 * math.pi * round(d / (2 * math.pi))
        angles.append(angles[-1] + d)
        states.append((list(q), list(p)))
        last = w
    return states, angles


def adapt(e, eta, t):
    """The leapfrog with the step eta r^(3/2) from r at the start of each step, until the time t: the end state and
    the number of steps."""
    q, p = start(e)
    k, s = 0, 0.0
    while s < t:
        h = eta * math.hypot(q[0], q[1]) ** 1.5
        leapfrog(kepler, q, p, h)
        s += h
        k += 1
    return q, p, k


def read_gyro():
    """The columns t_s and w_rad_s of the simulated gyroscope record of data/F5/phone-pendulum."""
    root = pathlib.Path(__file__).resolve().parents[2]
    t, w = [], []
    with open(root / "data/F5/phone-pendulum/extract/gyro.csv", newline="") as fh:
        for row in csv.DictReader(fh):
            t.append(float(row["t_s"]))
            w.append(float(row["w_rad_s"]))
    return t, w


def leapfrog_period(a, h):
    """The period of the pendulum released at rest from the angle a, in units of 1/omega0, as LeapfrogPeriod."""
    q, p = [a], [0.0]
    t = 0.0
    while True:
        q0 = q[0]
        leapfrog(pendulum, q, p, h)
        if q[0] <= 0:
            return 4 * (t + h * q0 / (q0 - q[0]))
        t += h


def swing():
    """The analysis of Example_swing: the times, the rates less the bias, the bias, the noise, the turning points,
    and for each period its amplitude in radians and its measured length in s."""
    t, w = read_gyro()
    quiet = [x for s, x in zip(t, w) if s < 0.95]
    bias = sum(quiet) / len(quiet)
    noise = math.sqrt(sum(x * x for x in quiet) / len(quiet) - bias * bias)
    w = [x - bias for x in w]
    tps, area = [], []
    acc = 0.0
    for i in range(1, len(t)):
        if t[i] < 1.05:
            continue
        dt = t[i] - t[i - 1]
        if w[i - 1] != 0 and (w[i - 1] > 0) != (w[i] > 0):
            s = t[i - 1] + dt * w[i - 1] / (w[i - 1] - w[i])
            acc += w[i - 1] * (s - t[i - 1]) / 2
            if tps:
                area.append(acc)
            tps.append(s)
            acc = w[i] * (t[i] - s) / 2
            continue
        acc += (w[i - 1] + w[i]) / 2 * dt
    periods = [((abs(area[k]) + abs(area[k + 1])) / 4, tps[k + 2] - tps[k]) for k in range(0, len(tps) - 2, 2)]
    return t, w, bias, noise, tps, periods
