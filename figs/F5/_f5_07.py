"""F5, Chapter 7: shared numbers of the figures, from the code of examples/F5/verlet.

euler, symplectic_euler, leapfrog, oscillator, pendulum, kepler, energy and axis repeat Euler, SymplecticEuler,
Leapfrog, Oscillator, Pendulum, Kepler, Energy and Axis of verlet.go, and rk4 repeats Step of examples/F5/rk4 for a
state (q, p). earth runs the planet of ExampleRun_earth, and patch carries the disk of the pendulum of Section 7.1.
Each loop adds in the order of the Go code, so the numbers agree with the Go output to the digits it prints.
"""

import math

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
