"""F5, Chapter 9: shared numbers of the figures, from the code of examples/F5/eigen.

shoot, secant, levels, tridiag, fin, count, eigenvalue, vector and hamiltonian repeat Shoot, Secant, Levels, Tridiag,
Fin, Count, Eigenvalue, Vector and Hamiltonian of eigen.go, operation for operation, so the numbers agree with the
Go output to the digits it prints. shoot_path is shoot that also keeps x, y after every step, for drawing. well_c
is the constant c = hbar^2/(2 m) of Example_tiltedWell in eV nm^2, and well_v its potential energy. beam_end repeats
BeamEnd of beam.go, and square_levels and ruler_fit the helpers squareLevels of wells_test.go and rulerFit of
lab_test.go.
"""

import math

HBAR = 1.054571817e-34
ELECTRON_V = 1.602176634e-19
ELECTRON_M = 9.1093837139e-31


def shoot_path(f, a, b, ya, s, n):
    """RK4 for y'' = f(x, y, y') from x = a with y = ya and y' = s to b in n steps, as Shoot; all the points."""
    h = (b - a) / n
    x, y, p = a, ya, s
    xs, ys, ps = [x], [y], [p]
    for i in range(n):
        k1y, k1p = p, f(x, y, p)
        k2y, k2p = p + h / 2 * k1p, f(x + h / 2, y + h / 2 * k1y, p + h / 2 * k1p)
        k3y, k3p = p + h / 2 * k2p, f(x + h / 2, y + h / 2 * k2y, p + h / 2 * k2p)
        k4y, k4p = p + h * k3p, f(x + h, y + h * k3y, p + h * k3p)
        y += h / 6 * (k1y + 2 * k2y + 2 * k3y + k4y)
        p += h / 6 * (k1p + 2 * k2p + 2 * k3p + k4p)
        x = a + (i + 1) * h
        xs.append(x)
        ys.append(y)
        ps.append(p)
    return xs, ys, ps


def shoot(f, a, b, ya, s, n):
    """y and y' at b, as Shoot."""
    _, ys, ps = shoot_path(f, a, b, ya, s, n)
    return ys[-1], ps[-1]


def secant(g, s0, s1, tol, maxit):
    """The zero of g from s0 and s1, the number of steps, and every iterate, as Secant."""
    g0, g1 = g(s0), g(s1)
    seen = []
    for k in range(1, maxit + 1):
        if g1 == g0:
            raise ZeroDivisionError("the secant is flat")
        s0, s1, g0 = s1, s1 - g1 * (s1 - s0) / (g1 - g0), g1
        g1 = g(s1)
        seen.append(s1)
        if abs(s1 - s0) < tol:
            return s1, k, seen
    raise RuntimeError("no convergence")


def levels(g, lo, hi, de, tol):
    """The zeros of g found by a scan in steps of de and bisection, as Levels."""
    out = []
    e0, g0 = lo, g(lo)
    while e0 < hi:
        e1 = min(e0 + de, hi)
        g1 = g(e1)
        if g0 * g1 < 0:
            a, b, ga = e0, e1, g0
            while b - a > tol:
                m = a + (b - a) / 2
                gm = g(m)
                if ga * gm <= 0:
                    b = m
                else:
                    a, ga = m, gm
            out.append(a + (b - a) / 2)
        e0, g0 = e1, g1
    return out


def tridiag(a, b, c, d):
    """Elimination without row exchanges for a[i] x[i-1] + b[i] x[i] + c[i] x[i+1] = d[i], as Tridiag."""
    n = len(b)
    cp, x = [0.0] * n, [0.0] * n
    piv = b[0]
    for i in range(n):
        if i > 0:
            piv = b[i] - a[i] * cp[i - 1]
        if piv == 0:
            raise ZeroDivisionError("zero pivot")
        if i < n - 1:
            cp[i] = c[i] / piv
        x[i] = d[i]
        if i > 0:
            x[i] -= a[i] * x[i - 1]
        x[i] /= piv
    for i in range(n - 2, -1, -1):
        x[i] -= cp[i] * x[i + 1]
    return x


def fin(mu, l, thb, n, ghost=True):
    """theta at the n + 1 points of the fin, as Fin; with ghost=False the tip row of Example_finOneSided."""
    h = l / n
    q = -(2 + mu * mu * h * h)
    a, b, c, d = [1.0] * n, [q] * n, [1.0] * n, [0.0] * n
    d[0] = -thb
    if ghost:
        a[n - 1] = 2.0
    else:
        a[n - 1], b[n - 1] = 1.0, -1.0
        return tridiag(a, b, c, d)
    return [thb] + tridiag(a, b, c, d)


def count(d, e, x):
    """The number of eigenvalues below x of the symmetric tridiagonal matrix (d, e), as Count."""
    n, q = 0, 1.0
    for i in range(len(d)):
        if i == 0:
            q = d[0] - x
        else:
            q = d[i] - x - e[i - 1] * e[i - 1] / q
        if q == 0:
            q = 1e-300
        if q < 0:
            n += 1
    return n


def eigenvalue(d, e, k):
    """Eigenvalue k, counted from 0, by bisection on count between the Gershgorin bounds, as Eigenvalue."""
    lo, hi = math.inf, -math.inf
    for i in range(len(d)):
        r = 0.0
        if i > 0:
            r += abs(e[i - 1])
        if i < len(d) - 1:
            r += abs(e[i])
        lo, hi = min(lo, d[i] - r), max(hi, d[i] + r)
    while True:
        m = lo + (hi - lo) / 2
        if m <= lo or m >= hi:
            return m
        if count(d, e, m) > k:
            hi = m
        else:
            lo = m


def vector(d, e, lam):
    """The unit eigenvector for lam by three steps of inverse iteration, first part positive, as Vector."""
    n = len(d)
    s = lam + 1e-10 * max(1.0, abs(lam))
    a = [0.0] + list(e)
    c = list(e) + [0.0]
    b = [v - s for v in d]
    x = [1 + i / n for i in range(n)]
    for _ in range(3):
        y = tridiag(a, b, c, x)
        norm = math.sqrt(sum(v * v for v in y))
        x = [v / norm for v in y]
    for v in x:
        if v != 0:
            if v < 0:
                x = [-w for w in x]
            break
    return x


def hamiltonian(v, c, a, b, n):
    """The diagonal, the off-diagonal and the step of -c psi'' + V psi on n inner points, as Hamiltonian."""
    h = (b - a) / (n + 1)
    d = [2 * c / (h * h) + v(a + (i + 1) * h) for i in range(n)]
    e = [-c / (h * h)] * (n - 1)
    return d, e, h


def well_c():
    """hbar^2/(2 m*) in eV nm^2 for m* = 0.18 electron masses."""
    return HBAR * HBAR / (2 * 0.18 * ELECTRON_M) / ELECTRON_V * 1e18


def well_v(f, v0=0.5, w=3.0):
    """The potential energy in eV of the well of Example_tiltedWell in the field f in MV/cm, z in nm."""
    def v(z):
        if abs(z) < w / 2:
            return -v0 + 0.1 * f * z
        return 0.0
    return v


def beam_end(b, n):
    """The determinant of the two shots of a clamped beam over cosh b, as BeamEnd."""
    b4 = b * b * b * b

    def f(y):
        return [y[1], y[2], y[3], b4 * y[0]]

    def end(u2, u3):
        h = 1 / n
        y = [0.0, 0.0, u2, u3]
        for _ in range(n):
            k1 = f(y)
            k2 = f([y[j] + h / 2 * k1[j] for j in range(4)])
            k3 = f([y[j] + h / 2 * k2[j] for j in range(4)])
            k4 = f([y[j] + h * k3[j] for j in range(4)])
            y = [y[j] + h / 6 * (k1[j] + 2 * k2[j] + 2 * k3[j] + k4[j]) for j in range(4)]
        return y[2], y[3]

    p2, p3 = end(1, 0)
    q2, q3 = end(0, 1)
    return (p2 * q3 - p3 * q2) / math.cosh(b)


def square_levels(v0, w, c):
    """The two lowest levels of a square well from the matching conditions without poles, as squareLevels."""
    a = w / 2
    z0 = a * math.sqrt(v0 / c)

    def eta(x):
        return math.sqrt(z0 * z0 - x * x)

    even = levels(lambda x: x * math.sin(x) - eta(x) * math.cos(x), 1e-9, z0, 0.01, 1e-14)
    odd = levels(lambda x: x * math.cos(x) + eta(x) * math.sin(x), 1e-9, z0, 0.01, 1e-14)
    return -v0 + c * (even[0] / a) ** 2, -v0 + c * (odd[0] / a) ** 2


def ruler_fit(l, f):
    """K, delta and their standard errors from the line 1/sqrt(f) = (L + delta)/sqrt(K), as rulerFit."""
    n = float(len(l))
    sx = sy = sxx = sxy = 0.0
    for i in range(len(l)):
        y = 1 / math.sqrt(f[i])
        sx, sy, sxx, sxy = sx + l[i], sy + y, sxx + l[i] * l[i], sxy + l[i] * y
    dd = n * sxx - sx * sx
    s = (n * sxy - sx * sy) / dd
    c = (sy - s * sx) / n
    r2 = 0.0
    for i in range(len(l)):
        r = 1 / math.sqrt(f[i]) - s * l[i] - c
        r2 += r * r
    sig = math.sqrt(r2 / (n - 2))
    k, delta = 1 / (s * s), c / s
    sl = 0.0
    for i in range(len(l)):
        sl += (l[i] + delta) * (l[i] + delta)
    dk = 2 * k * sig * math.sqrt(n / dd) / s
    ddelta = sig / s * math.sqrt(sl / dd)
    return k, delta, dk, ddelta
