"""F5, Chapter 8: shared numbers of the figures, from the code of examples/F5/linsolve.

solve, factor, lu_solve, cond, hilbert, mat_vec, dc_matrix, dc_flow and ac_flow repeat Solve, Factor, (*LU).Solve,
Cond, Hilbert, MatVec, DCMatrix, DCFlow and ACFlow of linsolve.go, and read_grid and reduce repeat readGrid and
reduce of grid_test.go on the IEEE 14-bus case of data/F5/ieee14-grid. Each loop adds in the order of the Go code,
so the numbers agree with the Go output to the digits it prints. go_pow, read_firas, design, normal_equations and
qr_solve repeat math.Pow of Go, readFIRAS and design of lsq_test.go, and NormalEquations and QRSolve of lsqeig.go,
on the FIRAS spectrum of data/A1/cobe-firas. chain and power repeat chain of eigen_test.go and Power of
lsqeig.go, on the rows of a tridiagonal matrix. fill gives the pattern of the factors of a sparse
matrix, and min_degree the order of the greedy minimum degree rule, ties broken by the lower index.
"""

import cmath
import csv
import math
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]


def solve(a, b):
    """Gaussian elimination with partial pivoting, as Solve of linsolve.go."""
    n = len(b)
    m, x = [row[:] for row in a], list(b)
    for k in range(n):
        p = k
        for i in range(k + 1, n):
            if abs(m[i][k]) > abs(m[p][k]):
                p = i
        m[k], m[p] = m[p], m[k]
        x[k], x[p] = x[p], x[k]
        if m[k][k] == 0:
            raise ZeroDivisionError("zero pivot")
        for i in range(k + 1, n):
            l = m[i][k] / m[k][k]
            for j in range(k, n):
                m[i][j] -= l * m[k][j]
            x[i] -= l * x[k]
    for i in range(n - 1, -1, -1):
        s = x[i]
        for j in range(i + 1, n):
            s -= m[i][j] * x[j]
        x[i] = s / m[i][i]
    return x


def factor(a):
    """The factors of P A = L U in one matrix and the permutation, as Factor of linsolve.go."""
    n = len(a)
    m, perm = [row[:] for row in a], list(range(n))
    for k in range(n):
        p = k
        for i in range(k + 1, n):
            if abs(m[i][k]) > abs(m[p][k]):
                p = i
        m[k], m[p] = m[p], m[k]
        perm[k], perm[p] = perm[p], perm[k]
        if m[k][k] == 0:
            raise ZeroDivisionError("zero pivot")
        for i in range(k + 1, n):
            m[i][k] /= m[k][k]
            for j in range(k + 1, n):
                m[i][j] -= m[i][k] * m[k][j]
    return m, perm


def lu_solve(f, b):
    m, perm = f
    n = len(b)
    x = [0.0] * n
    for i in range(n):
        s = b[perm[i]]
        for j in range(i):
            s -= m[i][j] * x[j]
        x[i] = s
    for i in range(n - 1, -1, -1):
        s = x[i]
        for j in range(i + 1, n):
            s -= m[i][j] * x[j]
        x[i] = s / m[i][i]
    return x


def norm_inf(x):
    s = 0.0
    for v in x:
        s = max(s, abs(v))
    return s


def mat_norm_inf(a):
    s = 0.0
    for row in a:
        r = 0.0
        for v in row:
            r += abs(v)
        s = max(s, r)
    return s


def cond(a):
    """kappa in the infinity norm, with the inverse from the factors, as Cond of linsolve.go."""
    f = factor(a)
    n = len(a)
    inv = [[0.0] * n for _ in range(n)]
    for j in range(n):
        e = [0.0] * n
        e[j] = 1.0
        col = lu_solve(f, e)
        for i in range(n):
            inv[i][j] = col[i]
    return mat_norm_inf(a) * mat_norm_inf(inv)


def hilbert(n):
    return [[1 / float(i + j + 1) for j in range(n)] for i in range(n)]


def mat_vec(a, x):
    y = [0.0] * len(a)
    for i, row in enumerate(a):
        for j, v in enumerate(row):
            y[i] += v * x[j]
    return y


def read_table(name):
    with open(ROOT / "data/F5/ieee14-grid/extract" / name, newline="") as fh:
        rows = list(csv.reader(fh))
    return [[float(s) for s in r] for r in rows[1:]]


def read_grid():
    """The branches (from, to, r, x, b, tap), counted from 0, the net power p in per-unit, and the AC voltages."""
    bus, gen, brs = read_table("buses.csv"), read_table("gens.csv"), read_table("branches.csv")
    n = len(bus)
    p, vm, va = [0.0] * n, [0.0] * n, [0.0] * n
    for i, r in enumerate(bus):
        p[i] = -r[2] / 100
        vm[i], va[i] = r[6], r[7] * math.pi / 180
    for r in gen:
        p[int(r[0]) - 1] += r[1] / 100
    br = []
    for r in brs:
        tap = r[5] if r[5] != 0 else 1.0
        br.append((int(r[0]) - 1, int(r[1]) - 1, r[2], r[3], r[4], tap))
    return br, p, vm, va


def dc_matrix(n, br):
    b = [[0.0] * n for _ in range(n)]
    for f, t, _, x, _, tap in br:
        y = 1 / (x * tap)
        b[f][f] += y
        b[t][t] += y
        b[f][t] -= y
        b[t][f] -= y
    return b


def reduce(b):
    return [row[1:] for row in b[1:]]


def dc_flow(e, theta):
    f, t, _, x, _, tap = e
    return (theta[f] - theta[t]) / (x * tap)


def ac_flow(e, vm, va):
    f, t, r, x, bc, tap = e
    vf, vt = cmath.rect(vm[f], va[f]), cmath.rect(vm[t], va[t])
    y = 1 / complex(r, x)
    i = (y + complex(0, bc / 2)) / complex(tap * tap, 0) * vf - y / complex(tap, 0) * vt
    return (vf * i.conjugate()).real


def grid_flows():
    """The branches and their DC and AC flows in MW, as Example_grid."""
    br, p, vm, va = read_grid()
    theta = [0.0] + solve(reduce(dc_matrix(14, br)), p[1:])
    return br, [100 * dc_flow(e, theta) for e in br], [100 * ac_flow(e, vm, va) for e in br]


def pattern(br, n=14):
    """The nonzero pattern of the reduced matrix B (bus 1 fixed), rows and columns for buses 2 to n."""
    nz = [[i == j for j in range(n - 1)] for i in range(n - 1)]
    for f, t, *_ in br:
        if f > 0 and t > 0:
            nz[f - 1][t - 1] = nz[t - 1][f - 1] = True
    return nz


def fill(nz, order):
    """The pattern of L + U after symmetric reordering by order, without row exchanges (B needs none)."""
    n = len(nz)
    m = [[nz[order[i]][order[j]] for j in range(n)] for i in range(n)]
    for k in range(n):
        for i in range(k + 1, n):
            if m[i][k]:
                for j in range(k + 1, n):
                    if m[k][j]:
                        m[i][j] = True
    return m


def min_degree(nz):
    n = len(nz)
    g = {i: {j for j in range(n) if nz[i][j] and j != i} for i in range(n)}
    order = []
    while g:
        v = min(g, key=lambda x: (len(g[x]), x))
        nb = g.pop(v)
        for a in nb:
            g[a].discard(v)
        for a in nb:
            for b in nb:
                if a < b and b not in g[a]:
                    g[a].add(b)
                    g[b].add(a)
        order.append(v)
    return order


# One core of a virtual server with an AMD EPYC processor (server1, 4 cores, 512 KiB L2 cache a core, 8 MiB L3),
# 29 December 2026, Go 1.27: the best of five runs of TestTime of linsolve_test.go, in seconds.
TIMES = [(25, 8.513e-6), (50, 6.886e-5), (100, 4.849e-4), (200, 3.695e-3), (400, 3.742e-2), (800, 0.3157),
         (1600, 2.871), (3200, 24.25)]


def fit_loglog(pts):
    """The least squares line through (log10 N, log10 t): slope and intercept."""
    xs = [math.log10(n) for n, _ in pts]
    ys = [math.log10(t) for _, t in pts]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    s = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return s, my - s * mx


def go_pow(x, n):
    """x to the whole power n >= 0 as math.Pow of Go computes it, by squaring the mantissa from frexp, so that the
    design matrices agree with the Go ones to the last bit."""
    if n == 0:
        return 1.0
    if n == 1 or x == 0:
        return x if n == 1 else 0.0
    a1, ae = 1.0, 0
    x1, xe = math.frexp(x)
    i = n
    while i != 0:
        if i & 1:
            a1 *= x1
            ae += xe
        x1 *= x1
        xe <<= 1
        if x1 < 0.5:
            x1 += x1
            xe -= 1
        i >>= 1
    return math.ldexp(a1, ae)


def read_firas():
    """The wave numbers (per cm), intensities (MJy/sr) and uncertainties (MJy/sr) of the 43 FIRAS points, as readFIRAS
    of lsq_test.go."""
    path = ROOT / "data/A1/cobe-firas/extract/firas-monopole.csv"
    with open(path, newline="") as fh:
        rows = list(csv.reader(line for line in fh if not line.startswith("#")))
    nu = [float(r[0]) for r in rows[1:]]
    return nu, [float(r[1]) for r in rows[1:]], [float(r[3]) / 1000 for r in rows[1:]]


def design(x, y, sig, p):
    """The rows (x^0, ..., x^p)/sigma and the right side y/sigma, as design of lsq_test.go."""
    return [[go_pow(t, j) / s for j in range(p + 1)] for t, s in zip(x, sig)], [v / s for v, s in zip(y, sig)]


def normal_equations(a, y):
    """Solve A^T A c = A^T y, as NormalEquations of lsqeig.go."""
    n = len(a[0])
    g, h = [[0.0] * n for _ in range(n)], [0.0] * n
    for j in range(n):
        for k in range(n):
            for row in a:
                g[j][k] += row[j] * row[k]
        for row, v in zip(a, y):
            h[j] += row[j] * v
    return solve(g, h)


def qr_solve(a, y):
    """Least squares by Householder reflections, as QRSolve of lsqeig.go: returns c and the square R."""
    m, n = len(a), len(a[0])
    r, b = [row[:] for row in a], list(y)
    v = [0.0] * m
    for k in range(n):
        s = 0.0
        for i in range(k, m):
            s += r[i][k] * r[i][k]
        alpha = -math.copysign(math.sqrt(s), r[k][k])
        for i in range(k, m):
            v[i] = r[i][k]
        v[k] -= alpha
        vv = s - r[k][k] * r[k][k] + v[k] * v[k]
        cols = [[r[i][j] for i in range(m)] for j in range(k, n)] + [b]
        for col in cols:
            d = 0.0
            for i in range(k, m):
                d += v[i] * col[i]
            d *= 2 / vv
            for i in range(k, m):
                col[i] -= d * v[i]
        for j in range(k, n):
            for i in range(m):
                r[i][j] = cols[j - k][i]
    c = [0.0] * n
    for i in range(n - 1, -1, -1):
        s = b[i]
        for j in range(i + 1, n):
            s -= r[i][j] * c[j]
        c[i] = s / r[i][i]
    return c, r[:n]


def chain(n, mu):
    """The tridiagonal M^(-1/2) K M^(-1/2) of n masses between two walls, in units of k/M, with the mass mu M in
    the middle, as chain of eigen_test.go: the rows as (below, diagonal, above)."""
    m = [1.0] * n
    m[n // 2] = mu
    rows = []
    for i in range(n):
        lo = -1 / math.sqrt(m[i] * m[i - 1]) if i > 0 else 0.0
        hi = -1 / math.sqrt(m[i] * m[i + 1]) if i < n - 1 else 0.0
        rows.append((lo, 2 / m[i], hi))
    return rows


def band_vec(rows, x):
    """MatVec of the tridiagonal matrix: the zeros that MatVec adds change nothing, so the sums agree bit for bit."""
    n = len(x)
    y = [0.0] * n
    for i, (lo, d, hi) in enumerate(rows):
        if i > 0:
            y[i] += lo * x[i - 1]
        y[i] += d * x[i]
        if i < n - 1:
            y[i] += hi * x[i + 1]
    return y


def dot(x, y):
    s = 0.0
    for a, b in zip(x, y):
        s += a * b
    return s


def unit(x):
    n = math.sqrt(dot(x, x))
    return [v / n for v in x]


def power(rows, x, tol, most):
    """Power of lsqeig.go on a tridiagonal matrix: the estimate, the vector, the steps and every estimate."""
    x = unit(x)
    lam, seen = math.inf, []
    for k in range(1, most + 1):
        y = band_vec(rows, x)
        est = dot(x, y)
        seen.append(est)
        x = unit(y)
        if abs(est - lam) <= tol * abs(est):
            return est, x, k, seen
        lam = est
    return lam, x, most, seen
