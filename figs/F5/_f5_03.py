"""F5, Chapter 3, Roots and minima: the numbers of the chapter and the helpers of its figures.

The functions repeat the Go code of examples/F5/roots step for step, in the same float64 arithmetic, so that the
figures draw what the programs compute. The asserts at the end check the values that the text prints.
"""
import math

# the orbit of 2P/Encke, as kepler.go
ENCKE_E = 0.8470857651429065          # the eccentricity
ENCKE_A = 2.218211618280462           # the semi-major axis, au
ENCKE_P = 1206.709940576615           # the period, days
ENCKE_TP = 2460240.06755187962        # the Julian date of perihelion

# 1 January of 2025, 2026 and 2027 at 0 h, as Julian dates
DATES = [(2025, 2460676.5), (2026, 2461041.5), (2027, 2461406.5)]


def mean_anomaly(jd):
    """The mean anomaly in radians at the Julian date jd, as MeanAnomaly in kepler.go."""
    return 2 * math.pi * (jd - ENCKE_TP) / ENCKE_P


def reduce(m):
    """m taken into [-pi, pi], as in kepler2027 of the tests."""
    return m - 2 * math.pi * round(m / (2 * math.pi))


def kepler(m, e):
    """The eccentric anomaly and the number of Newton steps, as Kepler in kepler.go."""
    m = reduce(m)
    x = m + e * math.sin(m) if e < 0.8 else math.copysign(math.pi, m)
    for n in range(1, 51):
        dx = (x - e * math.sin(x) - m) / (1 - e * math.cos(x))
        x -= dx
        if abs(dx) <= 1e-14:
            return x, n
    return x, 50


def position(big_e, a=ENCKE_A, e=ENCKE_E):
    """The distance (au) and the true anomaly (radians), as Position in kepler.go."""
    r = a * (1 - e * math.cos(big_e))
    nu = 2 * math.atan2(math.sqrt(1 + e) * math.sin(big_e / 2), math.sqrt(1 - e) * math.cos(big_e / 2))
    return r, nu


M27 = reduce(mean_anomaly(DATES[2][1]))   # the mean anomaly of 1 January 2027 in [-pi, pi]


def f(x):
    """Kepler's equation for Encke on 1 January 2027 as a root, as kepler2027 of the tests."""
    return x - ENCKE_E * math.sin(x) - M27


def df(x):
    return 1 - ENCKE_E * math.cos(x)


def bisect_steps(fn, a, b, tol):
    """The brackets of Bisect: a list of (a, b, midpoint) for each halving, and the returned midpoint."""
    fa = fn(a)
    out = []
    while b - a > tol:
        m = a + (b - a) / 2
        if m <= a or m >= b:
            break
        fm = fn(m)
        out.append((a, b, m))
        if fm == 0:
            return out, m
        if (fm > 0) == (fa > 0):
            a, fa = m, fm
        else:
            b = m
    return out, a + (b - a) / 2


def newton_steps(fn, dfn, x, tol, max_steps):
    """The guesses of Newton after each step, starting with x itself."""
    xs = [x]
    for _ in range(max_steps):
        dx = fn(x) / dfn(x)
        x -= dx
        xs.append(x)
        if abs(dx) <= tol:
            break
    return xs


def secant_steps(fn, x0, x1, tol, max_steps):
    """The new points of Secant, x2, x3, ..."""
    f0, f1 = fn(x0), fn(x1)
    xs = []
    for _ in range(max_steps):
        if f1 == f0:
            break
        dx = f1 * (x1 - x0) / (f1 - f0)
        x0, f0 = x1, f1
        x1 -= dx
        f1 = fn(x1)
        xs.append(x1)
        if abs(dx) <= tol:
            break
    return xs


ROOT = newton_steps(f, df, -math.pi, 0.0, 60)[-1]   # the root of Kepler's equation for 1 January 2027, as in the tests
ULP = 2 * math.ulp(ROOT)   # the sin of Go and the sin of C may differ in the last bit, so the last digits may too

BIS, BIS_X = bisect_steps(f, -math.pi, 0.0, 1e-12)
NEWTON = newton_steps(f, df, -math.pi, 1e-12, 50)
SECANT = secant_steps(f, -math.pi, 0.0, 1e-12, 50)


def cubic(x):
    return x * x * x - 2 * x + 2


def dcubic(x):
    return 3 * x * x - 2


CUBIC_ROOT = newton_steps(cubic, dcubic, -2.0, 1e-15, 50)[-1]
FROM01 = newton_steps(cubic, dcubic, 0.1, 0.0, 10)
FROM2 = newton_steps(cubic, dcubic, -2.0, 0.0, 10)

assert f"{M27:.6f}" == "-0.209720" and f"{ROOT:.12f}" == "-0.841141184491"
assert len(BIS) == 42 and f"{abs(BIS_X - ROOT):.2e}" == "1.08e-13"
assert [f"{a:.4f}" for a, b, m in BIS[:4]] == ["-3.1416", "-1.5708", "-1.5708", "-1.1781"]
assert [f"{f(m):.4f}" for a, b, m in BIS[:2]] == ["-0.5140", "0.0233"]
assert len(NEWTON) == 8 and [f"{x:.3f}" for x in NEWTON[1:4]] == ["-1.554", "-1.050", "-0.868"]
assert f"{NEWTON[4] - ROOT:.3e}" == "-4.947e-04"
assert len(SECANT) == 10 and [f"{x - ROOT:.3f}" for x in SECANT[:3]] == ["0.631", "-0.477", "0.211"]
assert f"{SECANT[6] - ROOT:.2e}" == "3.97e-06" and abs(SECANT[-1] - ROOT) <= ULP
assert f"{CUBIC_ROOT:.6f}" == "-1.769292" and len(newton_steps(cubic, dcubic, -2.0, 1e-12, 50)) == 6
assert [(round(x, 9), n) for x, n in [kepler(mean_anomaly(d), ENCKE_E) for _, d in DATES]][2][1] == 8
assert [f"{math.degrees(kepler(mean_anomaly(d), ENCKE_E)[0]) % 360:.2f}" for _, d in DATES] == \
    ["152.56", "212.80", "311.81"]
assert [f"{position(kepler(mean_anomaly(d), ENCKE_E)[0])[0]:.4f}" for _, d in DATES] == \
    ["3.8859", "3.7976", "0.9656"]
