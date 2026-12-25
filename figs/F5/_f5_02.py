"""F5, Chapter 2, Numbers in a computer: the numbers of the chapter and the helpers of its figures.

The functions repeat the Go code of examples/F5/floats and examples/F5/sums step for step, in the same float64 and
float32 arithmetic, so that the figures draw what the programs compute. The asserts at the end check the values that
the text prints.
"""
import datetime
import decimal
import math
import struct
from fractions import Fraction

import numpy as np

EPS = 2.0 ** -52                     # the machine epsilon of float64
EPS32 = 2.0 ** -23                   # the machine epsilon of float32

# the inaccuracy of the Patriot clock, Appendix II of the GAO report: hours, seconds
GAO_HOURS = [0, 1, 8, 20, 48, 72, 100]
GAO_ERR = [0.0, 0.0034, 0.0275, 0.0687, 0.1648, 0.2472, 0.3433]
GAO_SHIFT = [0, 7, 55, 137, 330, 494, 687]   # m, the shift of the range gate in the same table


def parts(x):
    """The sign bit, the biased exponent and the fraction of a float64, as Parts in floats.go."""
    b = struct.unpack("<Q", struct.pack("<d", x))[0]
    return b >> 63, (b >> 52) & 0x7FF, b & ((1 << 52) - 1)


def spacing(x):
    """The gap from |x| to the next float64 above it, as Spacing in floats.go."""
    x = abs(x)
    return math.nextafter(x, math.inf) - x


def chopped_tenth(n):
    """1/10 chopped after n binary digits and the part dropped, as ChoppedTenth in floats.go."""
    p = 1 << n
    m, r = divmod(p, 10)
    return m / p, r / 10 / p


def drift(hours, n=23):
    """The error of the Patriot clock after the given hours, as Drift in floats.go."""
    return hours * 36000 * chopped_tenth(n)[1]


def wrap16(n):
    """The value of the count n held in an int16, which wraps."""
    return (n + 32768) % 65536 - 32768


def splitmix(seed, n):
    """The top 53 bits of the first n outputs of SplitMix64, as Next in sums.go, as int64 numbers m."""
    s = (np.uint64(seed) + np.arange(1, n + 1, dtype=np.uint64) * np.uint64(0x9E3779B97F4A7C15))
    z = s
    z = (z ^ (z >> np.uint64(30))) * np.uint64(0xBF58476D1CE4E5B9)
    z = (z ^ (z >> np.uint64(27))) * np.uint64(0x94D049BB133111EB)
    z = z ^ (z >> np.uint64(31))
    return (z >> np.uint64(11)).astype(np.int64)


def sum_runs(n, marks):
    """Add the first n numbers of the generator with the seed 1, as run in sums_test.go. Return, at each mark N,
    the errors of the plain and Kahan sums of the first N numbers against the exact sum, the random-walk estimate
    sqrt(Σ g²/12), the bound Σ g/2 over the partial sums after the first, and the exact sum."""
    with np.errstate(over="ignore"):
        m = splitmix(1, n)
    xs = m.astype(np.float64) / 2.0 ** 53
    hi, lo = m >> 26, m & ((1 << 26) - 1)
    chi, clo = np.cumsum(hi), np.cumsum(lo)
    out = []
    s = ks = kc = walk = bound = 0.0
    j = 0
    for i, x in enumerate(xs.tolist()):
        s += x
        y = x - kc
        t = ks + y
        kc = (t - ks) - y
        ks = t
        if i > 0:
            g = math.nextafter(s, math.inf) - s
            walk += g * g / 12
            bound += g / 2
        if i + 1 == marks[j]:
            exact = Fraction(int(chi[i]) * (1 << 26) + int(clo[i]), 1 << 53)
            out.append((marks[j], float(Fraction(s) - exact), float(Fraction(ks) - exact), math.sqrt(walk), bound,
                        float(exact)))
            j += 1
            if j == len(marks):
                break
    return out


def basel32(n, forward=True):
    """The sum of 1/k² for k = 1 to n in float32, forward or backward, as Basel32 in sums.go."""
    k = np.arange(1, n + 1, dtype=np.int64)
    t = np.float32(1) / (k * k).astype(np.float32)
    if not forward:
        t = t[::-1]
    return float(np.cumsum(t, dtype=np.float32)[-1])


def basel_exact(n):
    """The sum of 1/k² for k = 1 to n, to about 1e-16."""
    return math.fsum(1 / (k * k) for k in range(1, n + 1))


def harmonic32_stall(kmax=3_000_000):
    """The first k at which adding 1/k in float32 no longer changes the forward sum of 1/j, and that sum."""
    t = np.float32(1) / np.arange(1, kmax + 1, dtype=np.float32)
    s = np.cumsum(t, dtype=np.float32)
    k = int(np.argmax(s[1:] == s[:-1])) + 2
    return k, float(s[k - 2])


def toy_sums(xs, prec=4):
    """The plain and the Kahan sums of xs in decimal arithmetic with prec significant digits."""
    ctx = decimal.Context(prec=prec, rounding=decimal.ROUND_HALF_EVEN)
    s = ks = c = decimal.Decimal(0)
    for x in xs:
        s = ctx.add(s, x)
        y = ctx.subtract(x, c)
        t = ctx.add(ks, y)
        c = ctx.subtract(ctx.subtract(t, ks), y)
        ks = t
    return s, ks


MARKS = [c * 10 ** e for e in range(1, 7) for c in (1, 2, 5)][:-2]   # 10 to 10^6
RUNS = sum_runs(10 ** 6, MARKS)
BASEL_N = [c * 10 ** e for e in range(1, 7) for c in (1, 2, 5)][:-2]
BASEL_F = [basel32(n, True) for n in BASEL_N]
BASEL_B = [basel32(n, False) for n in BASEL_N]
BASEL_X = [basel_exact(n) for n in BASEL_N]

# 0.1 + 0.2: the floats, their exact sum and the rounding of fl(a + b) = (a + b)(1 + δ)
A01, B02 = Fraction(0.1), Fraction(0.2)
SUM_EXACT = A01 + B02
DELTA = (Fraction(0.1 + 0.2) - SUM_EXACT) / SUM_EXACT

TEN = 0.0
for _ in range(10):
    TEN += 0.1

assert parts(0.1) == (0, 1019, 0x999999999999A)
assert f"{float((Fraction(0.1) - Fraction(1, 10)) / Fraction(1, 10)) / EPS:.3f}" == "0.250"
assert Fraction(0.1 + 0.2) - SUM_EXACT == Fraction(spacing(0.3)) / 2
assert f"{float(DELTA):.3e}" == "9.252e-17" and f"{float(DELTA) / EPS:.3f}" == "0.417"
assert TEN == 1 - 2.0 ** -53
assert [f"{drift(h):.4f}" for h in GAO_HOURS] == [f"{e:.4f}" for e in GAO_ERR]
assert f"{BASEL_F[BASEL_N.index(10000)] - BASEL_X[BASEL_N.index(10000)]:.4e}" == "-1.0875e-04"
assert f"{basel32(4096) - basel_exact(4096):.2e}" == "3.54e-05"
assert f"{BASEL_B[-1] - BASEL_X[-1]:.2e}" == "-8.15e-08"
assert f"{RUNS[-1][4] / abs(RUNS[-1][1]):.3g}" == "1.65e+03"   # about 1650 times

# the checks and the exercises
assert all(abs(r[2]) < spacing(r[5]) / 2 for r in RUNS)   # Kahan: below half a gap of the sum
assert f"{RUNS[-1][4] / RUNS[-1][3]:.0f}" == "1519"
assert [parts(x) for x in (1.0, -0.75, 1e8, -2.5, 1000.0)] == [
    (0, 1023, 0), (1, 1022, 0x8000000000000), (0, 1049, 0x7D78400000000), (1, 1024, 0x4000000000000),
    (0, 1032, 0xF400000000000)]
assert spacing(1000.0) == 2.0 ** -43 and f"{spacing(1000.0):.4e}" == "1.1369e-13" and f"{EPS * 1000:.3e}" == "2.220e-13"
T3 = 1 / 3
assert parts(T3) == (0, 1021, 0x5555555555555) and Fraction(T3) == Fraction(1, 3) * (1 - Fraction(1, 2 ** 54))
assert 3 * T3 == 1.0 and Fraction(3) * Fraction(T3) == 1 - Fraction(1, 2 ** 54)
assert f"{float(Fraction(T3) - Fraction(1, 3)):.3e}" == "-1.850e-17"
assert Fraction(0.625) == Fraction(5, 8) and Fraction(0.7) != Fraction(7, 10)
assert [spacing(v) for v in (6.371e6, 1.496e11, 4.355e17)] == [2.0 ** -30, 2.0 ** -15, 64.0]
assert [float(np.spacing(np.float32(v))) for v in (6.371e6, 1.496e11, 4.355e17)] == [0.5, 16384.0, 2.0 ** 35]
assert f"{2 ** 32 / 1000 / 86400:.2f}" == "49.71" and f"{(2 ** 31 - 1) / 1000 / 86400:.2f}" == "24.86"
assert f"{2 ** 31 / (365.2425 * 86400):.2f}" == "68.05" and f"{2 ** 63 / 1e9 / (365.2425 * 86400):.0f}" == "292"
EPOCH = datetime.datetime(1970, 1, 1)
assert (EPOCH + datetime.timedelta(seconds=2 ** 31)).date() == datetime.date(2038, 1, 19)
assert (EPOCH + datetime.timedelta(seconds=2 ** 32)).date() == datetime.date(2106, 2, 7)
assert 200 == 0b11001000 and 200 - 256 == -56 and 32767 / 100 == 327.67
assert harmonic32_stall() == (2 ** 21, 15.403682708740234)
assert f"{math.log(2 ** 21) + 0.5772156649:.3f}" == "15.133"
assert f"{math.log(2 ** 48) + 0.5772156649:.2f}" == "33.85" and f"{2 ** 48 / 1e9 / 86400:.1f}" == "3.3"
N4 = 10 ** 4
assert f"{EPS / 2 * sum(range(2, N4 + 1)):.2e}" == "5.55e-09"
assert f"{EPS * math.sqrt(sum(k * k for k in range(2, N4 + 1)) / 12):.2e}" == "3.70e-11"
assert f"{21 * EPS / 2:.3e}" == "2.331e-15" and f"{0.01 / math.sqrt(12):.5f}" == "0.00289"
D = decimal.Decimal
assert toy_sums([D(1000), D("0.4"), D("0.4"), D("0.4")]) == (D(1000), D(1001))

# Part 2: cancellation (section 4), reduced units (section 5) and the clocks of the lab (section 6)


def one_minus_cos_exact(x):
    """1 - cos x for the float x, to about 35 digits, by its series in decimal arithmetic."""
    with decimal.localcontext() as ctx:
        ctx.prec = 45
        x2 = decimal.Decimal(x) ** 2
        t = s = x2 / 2
        k = 1
        while abs(t) > s * decimal.Decimal(10) ** -40:
            t = -t * x2 / ((2 * k + 1) * (2 * k + 2))
            s += t
            k += 1
        return s


def rel_err(got, exact):
    """The relative error of the float got against the decimal exact."""
    return float((decimal.Decimal(got) - exact) / exact)


def one_minus_cos_half(x):
    """1 - cos x as 2 sin²(x/2), as OneMinusCosHalf in cancel.go."""
    s = math.sin(x / 2)
    return 2 * s * s


def small_root_exact(b):
    """The small root of x² - b x + 1, 2/(b + sqrt(b² - 4)), to about 40 digits."""
    with decimal.localcontext() as ctx:
        ctx.prec = 50
        d = decimal.Decimal(b)
        return 2 / (d + (d * d - 4).sqrt())


def roots_school(a, b, c):
    """The roots by the formula of school, as RootsSchool in cancel.go."""
    d = math.sqrt(b * b - 4 * a * c)
    return (-b + d) / (2 * a), (-b - d) / (2 * a)


def roots(a, b, c):
    """The large and the small root, as Roots in cancel.go."""
    q = -(b + math.copysign(math.sqrt(b * b - 4 * a * c), b)) / 2
    return q / a, c / q


GM_EARTH, R_EARTH = 3.986004418e14, 6.371e6   # m³/s² and m


def climb_diff(h):
    """The gain of potential energy per kilogram for a lift by h, as ClimbDiff in cancel.go."""
    return GM_EARTH / R_EARTH - GM_EARTH / (R_EARTH + h)


def climb(h):
    """The same gain as GM h / (R (R + h)), as Climb in cancel.go."""
    return GM_EARTH * h / (R_EARTH * (R_EARTH + h))


def period(theta0):
    """The period of a pendulum in units of sqrt(L/g), 2π/M(1, cos(θ0/2)), as Period in units.go."""
    a, b = 1.0, math.cos(theta0 / 2)
    while abs(a - b) > 1e-15 * a:
        a, b = (a + b) / 2, math.sqrt(a * b)
    return 2 * math.pi / a


def lj(r):
    """The Lennard-Jones potential 4(r⁻¹² - r⁻⁶) in units of ε, with r in units of σ, as LJ in units.go."""
    s6 = 1 / (r * r * r * r * r * r)
    return 4 * (s6 * s6 - s6)


def clocks(hours):
    """The errors in seconds of the four clocks of Clock in clock.go after each of the given hours: the count times
    1/10 chopped after 23 binary digits, the count times the float32 nearest 1/10, and the sums of 1/10 in float32 and
    float64, one addition a tick."""
    n = int(round(max(hours) * 36000))
    s32 = np.cumsum(np.full(n, 0.1, dtype=np.float32), dtype=np.float32)
    s64 = np.cumsum(np.full(n, 0.1, dtype=np.float64))
    v = chopped_tenth(23)[0]
    t32 = float(np.float32(0.1))
    out = []
    for h in hours:
        i = int(round(h * 36000))
        t = i / 10
        out.append((h, i * v - t, i * t32 - t, float(s32[i - 1]) - t, float(s64[i - 1]) - t))
    return out


def sum32_crossings(ks, hours=100):
    """The hours of true time at which the float32 sum of 1/10, one addition a tick, first reaches 2^k s, for each
    k in ks, and the step it adds a tick just above each 2^k."""
    s32 = np.cumsum(np.full(int(hours * 36000), 0.1, dtype=np.float32), dtype=np.float32)
    out = []
    for k in ks:
        p = np.float32(2.0 ** k)
        i = int(np.searchsorted(s32, p))
        out.append(((i + 1) / 36000, float((p + np.float32(0.1)) - p)))
    return out


COS_X = [10.0 ** (k / 10) for k in range(-90, 1)]
COS_EXACT = [one_minus_cos_exact(x) for x in COS_X]
COS_NAIVE = [rel_err(1 - math.cos(x), e) for x, e in zip(COS_X, COS_EXACT)]
COS_HALF = [rel_err(one_minus_cos_half(x), e) for x, e in zip(COS_X, COS_EXACT)]
QUAD_B = [10.0 ** (k / 10) for k in range(10, 101)]
QUAD_EXACT = [small_root_exact(b) for b in QUAD_B]
QUAD_SCHOOL = [rel_err(roots_school(1, -b, 1)[1], e) for b, e in zip(QUAD_B, QUAD_EXACT)]
QUAD_STABLE = [rel_err(roots(1, -b, 1)[1], e) for b, e in zip(QUAD_B, QUAD_EXACT)]
CLOCK_H = [k / 4 for k in range(1, 401)]
CLOCKS = clocks(CLOCK_H)
CROSS = sum32_crossings([15, 16, 17, 18])

U_KG, KB = 1.66053906660e-27, 1.380649e-23
AR_M, AR_EPS, AR_SIGMA = 39.948 * U_KG, 120 * KB, 0.34e-9   # argon [@rahman1964]
AR_TAU = AR_SIGMA * math.sqrt(AR_M / AR_EPS)

# the outputs of the Go examples of cancel_test.go, units_test.go and clock_test.go
assert [f"{1 - math.cos(x):.10e}" for x in (1e-5, 1e-7, 1e-8)] == ["5.0000004137e-11", "4.9960036108e-15",
                                                                     "0.0000000000e+00"]
assert [f"{one_minus_cos_half(x):.10e}" for x in (1e-5, 1e-7, 1e-8)] == ["5.0000000000e-11", "5.0000000000e-15",
                                                                          "5.0000000000e-17"]
assert roots_school(1, -1e8, 1) == (1e8, 7.450580596923828e-09) and roots(1, -1e8, 1) == (1e8, 1e-08)
assert math.sqrt(1e16 - 4) == 1e8 - 2.0 ** -26
assert [f"{climb_diff(h):.10g} {climb(h):.10g}" for h in (1, 1e-3, 1e-6)] == [
    "9.820248947 9.820248946", "0.009820252657 0.009820250486", "9.819865227e-06 9.820250487e-06"]
assert [f"{period(math.radians(d)):.4f}" for d in (10, 90, 170)] == ["6.2952", "7.4163", "15.3270"]
assert f"{AR_TAU:.4g}" == "2.151e-12" and lj(0.38 / 0.34) == -0.9993172807181516
assert float(np.float32(0.38e-9)) ** 6 < float(np.finfo(np.float32).smallest_subnormal)
GAO_ROWS = [r for r in CLOCKS if r[0] in (1, 8, 20, 48, 72, 100)]
assert [f"{h:3.0f} {p:8.4f} {c:8.5f} {s:9.2f} {d:10.2e}" for h, p, c, s, d in GAO_ROWS] == [
    "  1  -0.0034  0.00005      1.16  -2.18e-09", "  8  -0.0275  0.00043    -74.88  -1.39e-07",
    " 20  -0.0687  0.00107    520.84  -2.97e-07", " 48  -0.1648  0.00257  -1275.22   5.57e-06",
    " 72  -0.2472  0.00386  -6675.22   1.06e-05", "100  -0.3433  0.00536 -12975.22  -1.20e-05"]


if __name__ == "__main__":
    print("parts 0.1", parts(0.1), hex(parts(0.1)[2]))
    print("err 0.1", float(Fraction(0.1) - Fraction(1, 10)), float((Fraction(0.1) - Fraction(1, 10)) / Fraction(1, 10)))
    print("sum exact", float(SUM_EXACT), "%.30f" % float(SUM_EXACT), "delta", float(DELTA), float(DELTA) / EPS)
    print("0.3 float err", float(Fraction(0.3) - Fraction(3, 10)), float(Fraction(0.1 + 0.2) - Fraction(3, 10)))
    for r in RUNS:
        print("run", r)
    for n, f, b, x in zip(BASEL_N, BASEL_F, BASEL_B, BASEL_X):
        print("basel", n, "%.9f %.9f %.12f %.4g %.4g" % (f, b, x, f - x, b - x))
    print("drift", [round(drift(h), 6) for h in GAO_HOURS])
    print("chop", chopped_tenth(23), chopped_tenth(24))
    print("ratio shift/err", [s / e for s, e in zip(GAO_SHIFT[1:], GAO_ERR[1:])])
    print("int64 ns years", (2 ** 63 - 1) / 1e9 / (365.25 * 86400), "int32 s years", 2 ** 31 / (365.25 * 86400))
    print("spacings", spacing(1), spacing(1e8), spacing(1e16), spacing(0.1), spacing(9.80665), spacing(6.371e6))
    print("max", 2.0 ** 1023 * (2 - EPS), "minnorm", 2.0 ** -1022, "eps32", EPS32, 2 ** 24)
    print("cos naive", [(x, f"{e:.3g}") for x, e in zip(COS_X, COS_NAIVE)][::10])
    print("cos half max", max(abs(e) for e in COS_HALF) / EPS, "zeros", sum(e == 0 for e in COS_HALF))
    print("quad school", [(f"{b:.3g}", f"{e:.3g}") for b, e in zip(QUAD_B, QUAD_SCHOOL)][::10])
    print("quad stable max", max(abs(e) for e in QUAD_STABLE) / EPS)
    print("s32 max", max(CLOCKS, key=lambda r: r[3]), "s64 max", max(abs(r[4]) for r in CLOCKS))
    print("cross", CROSS)
    print("tau", AR_TAU, "climb rel", [(climb_diff(h) - climb(h)) / climb(h) for h in (1, 1e-3, 1e-6)])
