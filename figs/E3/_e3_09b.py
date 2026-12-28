"""E3, Chapter 9: the shared models of the figures of helper B (the etalon of 5 mm, and the stacks of films).

- the Airy function of an etalon of lossless mirrors, T = 1 / (1 + F sin^2(delta / 2)) with F = 4 R / (1 - R)^2
  (eq:fpi-airy); airy(delta, R).
- stack(layers, ns, lam, lam0, n0, th0, pol): the reflectance R and the transmittance T of lossless films on a
  substrate of index ns, by the characteristic matrices of the films, the same model as calc.py, calc2.py and
  calc3.py of the writer (function R_stack). layers is a list of (n, q) from the side of the light, q the optical
  thickness in quarter waves of lam0, so a film has the thickness d = q lam0 / (4 n). lam may be an array (nm). The
  light comes from a medium of index n0 at th0 degrees, s or p polarized; the tilted admittance of a film is
  n cos(t) for s and n / cos(t) for p, with n sin(t) = n0 sin(th0). The phase across a film is 2 pi n d cos(t) / lam,
  R = |r|^2, T = (Y_s / Y_0) |t|^2, and R + T = 1 (asserted).
- quarter(N, nH, nL): N pairs of quarter-wave films, H outside; filter_layers(): the filter of the text,
  (HL)^5 H, a spacer LL, H (LH)^5, 23 films.
- N_H, N_L, N_S = 2.35, 1.46, 1.52: titanium dioxide, silica and glass. The numbers of the text are asserted here:
  R at 550 nm is 0.043 for bare glass and 0.354, 0.675, 0.978 and 0.9998 for 1, 2, 5 and 10 pairs, the closed form
  Y_N = ns (nH / nL)^(2 N) (eq:fpi-stack) gives the same, and the films are 58.5 and 94.2 nm thick at 550 nm.
"""

from __future__ import annotations

import math

import numpy as np

from _e3_07 import W, grey, ray  # noqa: F401

C = 2.998e8
N_H, N_L, N_S = 2.35, 1.46, 1.52


def airy(delta, R):
    """The transmission of an etalon of lossless mirrors of reflectance R at the phase delta (eq:fpi-airy)."""
    F = 4 * R / (1 - R) ** 2
    return 1.0 / (1.0 + F * np.sin(np.asarray(delta, float) / 2) ** 2)


def stack(layers, ns, lam, lam0, n0=1.0, th0=0.0, pol="s"):
    """(R, T) of the films `layers` on the substrate ns at the wavelengths lam (nm); see the docstring."""
    lam = np.atleast_1d(np.asarray(lam, float))
    s0 = n0 * math.sin(math.radians(th0))

    def adm(n):
        ct = math.sqrt(1 - (s0 / n) ** 2)
        return (n * ct if pol == "s" else n / ct), ct

    m00 = np.ones(lam.shape, complex)
    m01 = np.zeros(lam.shape, complex)
    m10 = np.zeros(lam.shape, complex)
    m11 = np.ones(lam.shape, complex)
    for n, q in layers:
        y, ct = adm(n)
        d = q * lam0 / (4 * n)
        ph = 2 * math.pi * n * d * ct / lam
        c, s = np.cos(ph), np.sin(ph)
        a01, a10 = 1j * s / y, 1j * y * s
        m00, m01, m10, m11 = m00 * c + m01 * a10, m00 * a01 + m01 * c, m10 * c + m11 * a10, m10 * a01 + m11 * c
    ys, _ = adm(ns)
    y0, _ = adm(n0)
    b = m00 + m01 * ys
    cc = m10 + m11 * ys
    r = (y0 * b - cc) / (y0 * b + cc)
    t = 2 * y0 / (y0 * b + cc)
    return np.abs(r) ** 2, ys / y0 * np.abs(t) ** 2


def unpolarized(layers, ns, lam, lam0, n0=1.0, th0=0.0):
    """(R, T) for unpolarized light: the means of s and p."""
    rs, ts = stack(layers, ns, lam, lam0, n0, th0, "s")
    rp, tp = stack(layers, ns, lam, lam0, n0, th0, "p")
    return 0.5 * (rs + rp), 0.5 * (ts + tp)


def quarter(N, nH=N_H, nL=N_L):
    return [(nH, 1), (nL, 1)] * N


def filter_layers(k=5, nH=N_H, nL=N_L):
    return quarter(k, nH, nL) + [(nH, 1)] + [(nL, 2)] + [(nH, 1)] + [(nL, 1), (nH, 1)] * k


def closed_R(N, nH=N_H, nL=N_L, ns=N_S):
    """eq:fpi-stack: the reflectance of N quarter-wave pairs at lam0."""
    Y = ns * (nH / nL) ** (2 * N)
    return ((Y - 1) / (Y + 1)) ** 2


# ---------------------------------------------------------------------------------------------- checks
R_PAIRS = {N: float(stack(quarter(N), N_S, 550.0, 550.0)[0][0]) for N in range(11)}
assert [round(R_PAIRS[N], 3) for N in (0, 1, 2, 5)] == [0.043, 0.354, 0.675, 0.978]
assert round(R_PAIRS[10], 4) == 0.9998
assert all(abs(R_PAIRS[N] - closed_R(N)) < 1e-12 for N in range(11))
assert round(550 / (4 * N_H), 1) == 58.5 and round(550 / (4 * N_L), 1) == 94.2
for _pol in ("s", "p"):
    _R, _T = stack(filter_layers(), N_S, np.array([450.0, 532.0, 610.0]), 532.0, th0=30.0, pol=_pol)
    assert np.all(np.abs(_R + _T - 1) < 1e-12)
assert len(filter_layers()) == 23
