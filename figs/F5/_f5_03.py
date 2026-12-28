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


# ---------------------------------------------------------------------------------------------- minima, as minima.go
INV_PHI = 0.6180339887498949   # 1/phi, as invPhi in minima.go
R_MIN = 2 ** (1 / 6)            # the minimum of the Lennard-Jones potential, in units of sigma
R_INFL = (26 / 7) ** (1 / 6)    # its inflection, where V'' = 0


def lj(r):
    """The Lennard-Jones potential 4(r^-12 - r^-6) in units of its depth, as LJ in minima.go."""
    s = r ** -6
    return 4 * (s * s - s)


def lj1(r):
    """dV/dr, as LJ1."""
    return 24 * (r ** -7 - 2 * r ** -13)


def lj2(r):
    """d2V/dr2, as LJ2."""
    return 24 * (26 * r ** -14 - 7 * r ** -8)


def golden_steps(fn, a, b, tol):
    """The brackets of Golden: a list of (a, b, c, d) before each step and the last (a, b, c, d), and the midpoint
    of the bracket after each step."""
    c, d = b - INV_PHI * (b - a), a + INV_PHI * (b - a)
    fc, fd = fn(c), fn(d)
    out, mids = [], []
    n = 0
    while n < 200 and b - a > tol:
        out.append((a, b, c, d))
        if fc < fd:
            b, d, fd = d, c, fc
            c = b - INV_PHI * (b - a)
            fc = fn(c)
        else:
            a, c, fc = c, d, fd
            d = a + INV_PHI * (b - a)
            fd = fn(d)
        mids.append(a + (b - a) / 2)
        n += 1
    out.append((a, b, c, d))
    return out, mids


GOLD, GOLD_MIDS = golden_steps(lj, 1.0, 2.0, 1e-12)
LJ_NEWTON = newton_steps(lj1, lj2, 1.0, 0.0, 7)      # Newton on V' from r = 1: r0 and seven guesses
LJ_AWAY = newton_steps(lj1, lj2, 1.3, 0.0, 7)        # and from r = 1.3

# ---------------------------------------------------------------------------------------------- the finite well
HBAR = 6.62607015e-34 / (2 * math.pi)   # J s
ELECTRON_M = 9.1093837139e-31          # kg
ELECTRON_V = 1.602176634e-19           # J
WELL_A = 0.5e-9                        # the half width of the well, m
WELL_V0 = 2.00                         # its depth, eV
Z0 = WELL_A * math.sqrt(2 * ELECTRON_M * WELL_V0 * ELECTRON_V) / HBAR


def bisect_root(fn, a, b, tol=1e-14):
    """A root of fn in [a, b] by bisection, for the figures; the programs use Safe."""
    fa = fn(a)
    while b - a > tol:
        m = a + (b - a) / 2
        fm = fn(m)
        if fm == 0:
            return m
        if (fm > 0) == (fa > 0):
            a, fa = m, fm
        else:
            b = m
    return a + (b - a) / 2


def well_levels(z0):
    """The roots xi of the matching conditions with the poles taken out, one in each quarter period, as WellLevels."""
    xs = []
    k = 0
    while k * math.pi / 2 < z0:
        def g(x, k=k):
            eta = math.sqrt(max(z0 * z0 - x * x, 0))
            return x * math.sin(x) - eta * math.cos(x) if k % 2 == 0 else x * math.cos(x) + eta * math.sin(x)
        xs.append(bisect_root(g, k * math.pi / 2, min((k + 1) * math.pi / 2, z0)))
        k += 1
    return xs


WELL_XI = well_levels(Z0)

# ---------------------------------------------------------------------------------------------- the hanging weight
LAB_M, LAB_L, LAB_D = 0.200, 0.500, 0.800             # kg, m, m, as labM, labL, labD in physics_test.go
LAB_MASSES = [0.050, 0.100, 0.150, 0.200, 0.250]      # kg
LAB_READINGS = [14.0, 29.5, 49.0, 63.0, 68.5]         # degrees, simulated by TestLabReadings with a fixed seed


def hang_angle(m, l, mm, d):
    """The angle from the vertical of the hanging weight, the root of the torque balance, as HangAngle."""
    def g(t):
        s = math.sqrt(d * d - 2 * d * l * math.sin(t) + l * l)
        return m * math.sin(t) * s - mm * d * math.cos(t)
    return bisect_root(g, 0.0, math.pi / 2, 1e-13)


LAB_THETA = [math.degrees(hang_angle(LAB_M, LAB_L, mm, LAB_D)) for mm in LAB_MASSES]

assert len(GOLD_MIDS) == 58 and abs(GOLD_MIDS[-1] - R_MIN) < 3e-9 and f"{GOLD_MIDS[19] - R_MIN:.2e}" == "-1.66e-05"
assert [f"{r:.6f}" for r in LJ_AWAY[1:4]] == ["1.771881", "2.040942", "2.339795"]
assert abs(LJ_NEWTON[-1] - R_MIN) < 1e-15 and f"{LJ_NEWTON[1] - R_MIN:.2e}" == "-6.98e-02"
assert f"{R_INFL:.6f}" == "1.244455" and f"{Z0:.6f}" == "3.622626"
assert [f"{x:.6f}" for x in WELL_XI] == ["1.225652", "2.412735", "3.450811"]
assert [f"{t:.4f}" for t in LAB_THETA] == ["13.4019", "29.6338", "47.6805", "61.6924", "69.4129"]
