"""F6, Chapter 4, Bayesian inference: the numbers of the chapter and the helpers of its figures.

The functions repeat the Go code of examples/F6/posterior: a posterior on the midpoints of equal cells, normalised so
that its cells add up to 1, the three priors of a Poisson mean, and the distance modulus Mu70(z, q0) of the expansion
of the luminosity distance to z^3 with the jerk 1, for H0 = 70 km/s/Mpc. The supernovae are the Hubble diagram of
DES-SN5YR in data/F6/des-sn5yr/extract/hd.csv. The asserts at the end check the values that the text prints.
"""
import csv
import math
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
EXTRACT = os.path.join(HERE, "..", "..", "data", "F6", "des-sn5yr", "extract", "hd.csv")
C = 299792.458          # km/s
M70 = -19.3232          # the absolute magnitude of the moduli of DES-SN5YR (H0 = 70)
MB_RIESS = -19.253      # M_B^0 of Riess and others (2022), Pantheon+ standardisation, +- 0.027


def read_sn(zmax):
    """The surveys, redshifts zHD, moduli MU and uncertainties MUERR_FINAL of the supernovae below zmax."""
    with open(EXTRACT, encoding="ascii") as fh:
        rows = [r for r in csv.DictReader(fh) if float(r["zHD"]) < zmax]
    return (np.array([int(r["IDSURVEY"]) for r in rows]), np.array([float(r["zHD"]) for r in rows]),
            np.array([float(r["MU"]) for r in rows]), np.array([float(r["MUERR_FINAL"]) for r in rows]))


def mu70(z, q0):
    """The distance modulus at z for H0 = 70 km/s/Mpc, deceleration q0 and jerk 1."""
    dl = C * z / 70 * (1 + (1 - q0) * z / 2 - (2 - q0 - 3 * q0 * q0) * z * z / 6)
    return 5 * np.log10(dl) + 25


def grid(logpost, lo, hi, n):
    """The midpoints, the density and the cell width of a posterior on n equal cells from lo to hi."""
    dx = (hi - lo) / n
    x = lo + (np.arange(n) + 0.5) * dx
    lp = np.array([logpost(v) for v in x])
    p = np.exp(lp - lp.max())
    return x, p / (p.sum() * dx), dx


def quantile(x, p, dx, q):
    """The point below which the grid posterior holds q, linear across a cell, as Quantile of the Go code."""
    c = 0.0
    for xi, pi in zip(x, p):
        if c + pi * dx >= q:
            return xi - dx / 2 + dx * (q - c) / (pi * dx)
        c += pi * dx
    return x[-1] + dx / 2


def logpoisson(k, mu):
    """ln P(k | mu)."""
    if mu <= 0:
        return 0.0 if k == 0 else -math.inf
    return k * math.log(mu) - mu - math.lgamma(k + 1)


PRIORS = {"flat": lambda mu: 0.0, "jeffreys": lambda mu: -0.5 * math.log(mu), "log": lambda mu: -math.log(mu)}


def gamma_pdf(mu, a, b=1.0):
    """The gamma density of shape a and rate b."""
    mu = np.asarray(mu, float)
    return np.exp(a * math.log(b) + (a - 1) * np.log(mu) - b * mu - math.lgamma(a))


def sn_logpost(z, m, u):
    """ln L(delta, q0) of the supernovae, up to a constant, as LogLikeSN."""
    def f(delta, q0):
        r = (m - mu70(z, q0) - delta) / u
        return -0.5 * float(r @ r)
    return f


def grid2(f, xlo, xhi, nx, ylo, yhi, ny):
    """The posterior of two parameters on nx by ny cells: midpoints, density P[i, j] and cell sizes."""
    dx, dy = (xhi - xlo) / nx, (yhi - ylo) / ny
    xs = xlo + (np.arange(nx) + 0.5) * dx
    ys = ylo + (np.arange(ny) + 0.5) * dy
    lp = np.array([[f(x, y) for y in ys] for x in xs])
    p = np.exp(lp - lp.max())
    return xs, ys, p / (p.sum() * dx * dy), dx, dy


def level(p, dx, dy, frac):
    """The density above which the cells hold the probability frac, as Level of the Go code."""
    d = np.sort(p.ravel())[::-1]
    c = np.cumsum(d) * dx * dy
    return float(d[np.searchsorted(c, frac)])


# the 2D posterior of Section 4.3: 955 supernovae below z = 0.5, statistical uncertainties only, flat priors
SURV5, Z5, MU5, U5 = read_sn(0.5)
BOX2 = (0.0, 0.064, -0.6, -0.3)
LP2 = sn_logpost(Z5, MU5, U5)
XS2, YS2, P2, DX2, DY2 = grid2(LP2, BOX2[0], BOX2[1], 128, BOX2[2], BOX2[3], 120)
W2 = P2 * DX2 * DY2
MX2, MY2 = float((W2.sum(1) * XS2).sum()), float((W2.sum(0) * YS2).sum())
SX2 = math.sqrt(float((W2.sum(1) * (XS2 - MX2) ** 2).sum()))
SY2 = math.sqrt(float((W2.sum(0) * (YS2 - MY2) ** 2).sum()))
R2 = float(((XS2[:, None] - MX2) * (YS2[None, :] - MY2) * W2).sum()) / (SX2 * SY2)

# the numbers of the text
assert len(Z5) == 955 and len(read_sn(0.1)[1]) == 197 and len(read_sn(2.0)[1]) == 1829
assert abs(MX2 - 0.0317) < 0.0002 and abs(MY2 + 0.449) < 0.001
assert abs(SX2 - 0.0082) < 0.0002 and abs(SY2 - 0.0267) < 0.0005 and abs(R2 - 0.835) < 0.005


def hpd(x, p, dx, frac):
    """The interval of highest density that holds frac: the cells of the largest density, taken in turn until they
    hold frac, as HPD of the Go code."""
    order = np.argsort(-p, kind="stable")
    k = int(np.searchsorted(np.cumsum(p[order]) * dx, frac)) + 1
    sel = x[order[:k]]
    return float(sel.min() - dx / 2), float(sel.max() + dx / 2)


def at(x, p, dx, v):
    """The density at v, linear between the midpoints of the cells and zero outside the grid, as At."""
    v = np.asarray(v, float)
    out = np.interp(v, x, p)
    return np.where((v < x[0] - dx / 2) | (v > x[-1] + dx / 2), 0.0, out)


def moments(x, p, dx):
    """The mean and the standard deviation of a grid posterior."""
    m = float((x * p).sum() * dx)
    return m, math.sqrt(float(((x - m) ** 2 * p).sum() * dx))


def h0(delta, m):
    """The Hubble constant for the offset delta and the absolute magnitude m, as H0 of the Go code."""
    return 70 * 10 ** ((m - M70 - delta) / 5)


def post_h0(xd, pd, dxd, m, um, lo, hi, n, nm):
    """The posterior of H0 on n cells from lo to hi with a flat prior, the offset with the posterior pd and the
    absolute magnitude with a Gaussian prior integrated out, as PostH0."""
    dh = (hi - lo) / n
    hs = lo + (np.arange(n) + 0.5) * dh
    dm = 12 * um / nm
    mk = m - 6 * um + (np.arange(nm) + 0.5) * dm
    w = np.exp(-0.5 * ((mk - m) / um) ** 2)
    p = (at(xd, pd, dxd, mk[None, :] - M70 - 5 * np.log10(hs[:, None] / 70)) * w[None, :]).sum(1)
    return hs, p / (p.sum() * dh), dh


U_MB = 0.027                                   # the uncertainty of MB_RIESS
MARG2 = P2.sum(1) * DY2                        # the marginal of the offset, q0 integrated out


def slice_q0(q0, z=Z5, m=MU5, u=U5):
    """The posterior of the offset with q0 fixed, on 3000 cells from -0.1 to 0.2."""
    f = sn_logpost(z, m, u)
    return grid(lambda d: f(d, q0), -0.1, 0.2, 3000)


SLICE_MODE, SLICE_SM = slice_q0(-0.449), slice_q0(-0.55)
HS, PH, DH = post_h0(XS2, MARG2, DX2, MB_RIESS, U_MB, 60, 85, 1000, 200)
_HM, _HS = moments(HS, PH, DH)
_SM = moments(*SLICE_SM)
_NEAR = moments(*slice_q0(-0.449, *read_sn(0.1)[1:]))


def h0_sd(delta, sd):
    """H0 for the offset delta and its total standard deviation, with the uncertainty of the absolute magnitude."""
    h = h0(delta, MB_RIESS)
    return h, h * math.log(10) / 5 * math.hypot(sd, U_MB)


# Planck, the slice at q0 = -0.55, the 197 supernovae below z = 0.1, the marginal, SH0ES
H0_FIVE = [(67.4, 0.5), h0_sd(*_SM), h0_sd(*_NEAR), (_HM, _HS), (73.04, 1.04)]

assert abs(moments(*SLICE_MODE)[0] - 0.0317) < 0.0002 and abs(moments(*SLICE_MODE)[1] - 0.0045) < 0.0001
assert abs(_SM[0] - 0.0052) < 0.0001 and abs(_SM[1] - 0.0045) < 0.0001
assert abs(_HM - 71.27) < 0.01 and abs(_HS - 0.93) < 0.01
assert all(abs(a - b) < 0.02 for a, b in zip(hpd(HS, PH, DH, 0.68), (70.33, 70.17 + 2)))
assert abs(H0_FIVE[1][0] - 72.13) < 0.01 and abs(H0_FIVE[2][0] - 71.01) < 0.01
