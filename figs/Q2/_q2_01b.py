"""Q2, Chapter 1, sections 5 to 11: the packets that the figures share.

HM = hbar/m_e in nm^2/fs. A Gaussian packet of an electron of 1.0 eV starts at x = 0 with the width S = 1 nm; sig(t) is
its width, rho(x, t) its density in 1/nm, cur(x, t) its current in 1/fs (eq:wfn-current-phase), inside(a, b, t) the
probability between two marks. cross(...) solves the Schrodinger equation for a packet that meets a thin hill
of potential energy, by the method of Crank and Nicolson.
"""

import cmath
import math

HB, ME, QE, MN = 1.054571817e-34, 9.1093837139e-31, 1.602176634e-19, 1.67492750056e-27      # SI, CODATA 2022
HM = HB / ME * 1e3                                                   # nm^2/fs
HB_EV = HB / QE * 1e15                                               # eV fs
K0 = math.sqrt(2 * ME * QE) / HB * 1e-9                              # 1/nm, for 1.0 eV
V, S = HM * K0, 1.0                                                  # nm/fs, nm
TAU = 2 * S * S / HM                                                 # fs
assert (f"{HM:.4f}", f"{K0:.3f}", f"{V:.4f}", f"{TAU:.2f}") == ("0.1158", "5.123", "0.5931", "17.28")


def bell(x, s):
    return math.exp(-x * x / (2 * s * s)) / (s * math.sqrt(2 * math.pi))


def sig(t):
    return S * math.sqrt(1 + (t / TAU) ** 2)


def rho(x, t):
    return bell(x - V * t, sig(t))


def cur(x, t):
    return rho(x, t) * (V + (x - V * t) * S * S * t / TAU ** 2 / sig(t) ** 2)


def inside(a, b, t):
    f = [0.5 * (1 + math.erf((x - V * t) / sig(t) / math.sqrt(2))) for x in (a, b)]
    return f[1] - f[0]


def cross(u0, w, s=1.5, x0=-9.0, end=30.0, dx=0.05, dt=0.02, half=24.0):
    """A packet of 1.0 eV against the hill u0 exp(-x^2/(2 w^2)). Returns the places, the first and the last density,
    the pairs (t, mean place) for each femtosecond and the probability to the right of the hill."""
    n = int(2 * half / dx) + 1
    xs = [-half + i * dx for i in range(n)]
    psi = [(2 * math.pi * s * s) ** -0.25 * cmath.exp(-(x - x0) ** 2 / (4 * s * s) + 1j * K0 * x) for x in xs]
    a, r = -HM / 2 / dx ** 2, 0.5j * dt
    hill = [u0 / HB_EV * math.exp(-x * x / (2 * w * w)) - 2 * a for x in xs]
    diag, off = [1 + r * h for h in hill], r * a
    den, up = [diag[0]], []
    for i in range(1, n):
        up.append(off / den[-1])
        den.append(diag[i] - off * up[-1])
    first, means = [abs(p) ** 2 for p in psi], []
    for step in range(round(end / dt) + 1):
        if step % round(1 / dt) == 0:
            d = [abs(p) ** 2 for p in psi]
            means.append((step * dt, sum(x * q for x, q in zip(xs, d)) / sum(d)))
        pad = [0, *psi, 0]
        y = [psi[i] - r * (hill[i] * psi[i] + a * (pad[i] + pad[i + 2])) for i in range(n)]
        y[0] /= den[0]
        for i in range(1, n):
            y[i] = (y[i] - off * y[i - 1]) / den[i]
        for i in range(n - 2, -1, -1):
            y[i] -= up[i] * y[i + 1]
        psi = y
    assert abs(sum(d) * dx - 1) < 1e-6
    return xs, first, d, means, sum(q for x, q in zip(xs, d) if x > 0) * dx
