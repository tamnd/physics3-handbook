"""Shared numbers of E4, Chapter 1: boundary value problems.

EPS0, K              the constants of constants.yaml (CODATA 2022) that the figures need.
pot(charges, x, y)   the potential sum q / r of point charges [(q, x0, y0), ...] in the plane z = 0, in units of
                     1/(4 pi eps0); charges in the plane, so the field is that of point charges, not of lines.
                     It is inf on a charge, so that the contour leaves that cell out.
keep(lines, inside)  cut polylines (from physics.contour) to the parts where inside(x, y) is true.
box_series(x, y, z)  the potential of a cube of side 1 with the face z = 1 at V0 = 1 and the others grounded,
                     eq:bnd-box, summed over odd n, m up to NMAX; sinh(g z)/sinh(g) is written with exponentials.
power_line(x)        the RMS field at the ground in V/m under the three phases of sec:bnd-lines (400 kV, h = 12 m,
                     8 m apart, r_eq = 0.21 m), from the coefficients of potential with the images in the ground;
                     power_line_one(x) is one phase at 231 kV by itself. charges() gives the three |lambda| in C/m.
tray_series(L, W, a, s)  the potential and the lines of current round a round body at the centre of a tray with
                     foils at the ends and side walls (sec:bnd-relaxation), as a series in r^k cos k phi fitted to
                     the boundary; s = -1 for a bare tin, +1 for a taped one.
"""

import cmath
import math

import numpy as np

EPS0 = 8.8541878188e-12
K = 1 / (4 * math.pi * EPS0)
NMAX = 79


def pot(charges, x, y):
    rs = [(q, math.hypot(x - x0, y - y0)) for q, x0, y0 in charges]
    return math.inf if min(r for _, r in rs) == 0 else sum(q / r for q, r in rs)


def keep(lines, inside):
    out = []
    for p in lines:
        cur = []
        for q in p:
            if inside(q[0], q[1]):
                cur.append(q)
            elif cur:
                if len(cur) > 1:
                    out.append(np.array(cur))
                cur = []
        if len(cur) > 1:
            out.append(np.array(cur))
    return out


def box_series(x, y, z, nmax=NMAX):
    x, y, z = (np.asarray(v, dtype=float) for v in (x, y, z))
    v = np.zeros(np.broadcast(x, y, z).shape)
    for n in range(1, nmax + 1, 2):
        for m in range(1, nmax + 1, 2):
            g = math.pi * math.hypot(n, m)
            ratio = np.exp(g * (z - 1)) * (1 - np.exp(-2 * g * z)) / (1 - math.exp(-2 * g))
            v = v + 16 / (math.pi ** 2 * n * m) * np.sin(n * math.pi * x) * np.sin(m * math.pi * y) * ratio
    return v


V_PHASE = 400e3 / math.sqrt(3)
H_LINE, R_EQ, SPACING = 12.0, 0.21, 8.0
X_PHASE = (-SPACING, 0.0, SPACING)


def _solve(a, b):
    """Gauss elimination for a small complex system a x = b."""
    n = len(b)
    m = [list(map(complex, a[i])) + [complex(b[i])] for i in range(n)]
    for c in range(n):
        piv = m[c][c]
        m[c] = [v / piv for v in m[c]]
        for r in range(n):
            if r != c:
                f = m[r][c]
                m[r] = [vr - f * vc for vr, vc in zip(m[r], m[c])]
    return [m[i][n] for i in range(n)]


def charges():
    p = [[0.0] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            if i == j:
                p[i][j] = math.log(2 * H_LINE / R_EQ) / (2 * math.pi * EPS0)
            else:
                d = abs(X_PHASE[i] - X_PHASE[j])
                p[i][j] = math.log(math.hypot(d, 2 * H_LINE) / d) / (2 * math.pi * EPS0)
    volts = [V_PHASE * cmath.exp(1j * k * 2 * math.pi / 3) for k in (0, -1, 1)]
    return _solve(p, volts)


LAMBDA = charges()
LAMBDA_ONE = 2 * math.pi * EPS0 * V_PHASE / math.acosh(H_LINE / R_EQ)


def power_line(x):
    s = sum(lam * 2 * H_LINE / ((x - xi) ** 2 + H_LINE ** 2) for lam, xi in zip(LAMBDA, X_PHASE))
    return abs(s) / (2 * math.pi * EPS0)


def power_line_one(x):
    return LAMBDA_ONE * 2 * H_LINE / (x * x + H_LINE ** 2) / (2 * math.pi * EPS0)


def tray_series(length, width, a, s, nk=41, m=1200):
    """The potential of a round body of radius a at the centre of a tray length x width, with the foils at
    x = -+length/2 at V = -+1/2 (so E0 = 1/length far from the body) and side walls y = +-width/2 that carry no
    current. s = -1 for a conductor, +1 for an insulator. V = sum over odd k of c_k (rho^k + s alpha^2k rho^-k)
    cos k phi with rho = r/R0 and alpha = a/R0, fitted by least squares to V = 1/2 on the foil and dV/dy = 0 on the
    wall at m points each; symmetry does the rest. Gives back (V, psi, res): V(x, y) and its conjugate psi(x, y),
    whose level lines are the lines of current, both for arrays, and the largest misfit on the boundary."""
    ks = np.arange(1, 2 * nk, 2)
    t = (np.arange(m) + 0.5) / m
    r0 = 0.5 * math.hypot(length, width)
    al = a / r0
    xe, ye = np.full(m, length / 2), t * width / 2
    r, ph = np.hypot(xe, ye) / r0, np.arctan2(ye, xe)
    ae = np.stack([(r ** k + s * al ** (2 * k) * r ** -k) * np.cos(k * ph) for k in ks], 1)
    xw, yw = t * length / 2, np.full(m, width / 2)
    r, ph = np.hypot(xw, yw) / r0, np.arctan2(yw, xw)
    cols = []
    for k in ks:
        f, g = r ** k, s * al ** (2 * k) * r ** -k
        cols.append(np.sin(ph) * k / r * (f - g) * np.cos(k * ph) - np.cos(ph) / r * (f + g) * k * np.sin(k * ph))
    aw = np.stack(cols, 1)
    amat = np.vstack([ae, aw])
    rhs = np.concatenate([np.full(m, 0.5), np.zeros(m)])
    coef = np.linalg.lstsq(amat, rhs, rcond=None)[0]
    res = float(np.abs(amat @ coef - rhs).max())

    def v(x, y):
        rr, pp = np.hypot(x, y) / r0, np.arctan2(y, x)
        return sum(c * (rr ** k + s * al ** (2 * k) * rr ** -k) * np.cos(k * pp) for c, k in zip(coef, ks))

    def psi(x, y):
        rr, pp = np.hypot(x, y) / r0, np.arctan2(y, x)
        return sum(c * (rr ** k - s * al ** (2 * k) * rr ** -k) * np.sin(k * pp) for c, k in zip(coef, ks))

    return v, psi, res
