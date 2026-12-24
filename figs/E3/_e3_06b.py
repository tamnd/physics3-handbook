"""E3, Chapter 6, part 2: the shared models, numbers and drawings of the figures of Brewster's angle, total internal
reflection and the lab (sections frs-brewster, frs-tir and frs-brewster-lab). The models of part 1 stay in _e3_06.

- tir_phases(t1, n): the phase shifts delta_s, delta_p and Delta = delta_p - delta_s (degrees) of total internal
  reflection at t1 degrees, for light in a material of index n against air (eq:frs-tir-phase);
- ftir(d, t1, pol, n, lam): the transmittance of a gap of air of width d (nm) between two blocks of index n, for
  light at t1 degrees and vacuum wavelength lam (nm), s or p, from the boundary conditions at both faces:
  T = 1 / (1 + ((q1^2 + kappa^2)^2 / (4 q1^2 kappa^2)) sinh^2(kappa d)), with kappa = k0 sqrt(n^2 sin^2 t1 - 1),
  q = k0 n cos t1, and q1 = q for s light, q / n^2 for p light; kappa(t1, n, lam) gives kappa in 1/nm;
- pile(N, R): the s light that passes N plates with the bounces (eq:frs-pile), pile_plain(N, R) without them, and
  degree(T) = (1 - T)/(1 + T), the degree of polarization of the light that passes (eq:pol-degree);
- s_dots(c, p, q, k): k dots along the beam from p to q, the field of s light across the page; p_arrows(c, p, q, k):
  k short double arrows across the beam, the field of p light in the page.

The numbers of the text are asserted here: Delta = 46.3 degrees at 50 degrees (delta_s = 62.5, delta_p = 108.8),
the largest Delta 46.4 degrees at 51.1 degrees, Delta = 45 degrees at 47.9 and 55.2 degrees; for the gap at 45
degrees with n = 1.51509 and 632.8 nm, 1/kappa = 262 nm, T_s = 0.726 at 100 nm and 0.0775 at 400 nm, T_p = 0.863 and
0.167; for the pile with R_s = 0.15529, T_s = 0.731, 0.405 and 0.214 for 1, 4 and 10 plates, P = 0.155, 0.42, 0.65.
"""

from __future__ import annotations

import math

import numpy as np

from _e3_06 import N_GLASS, W, ray, snell  # noqa: F401

N_HENE = 1.51509          # N-BK7 at 632.8 nm
N_SILICA = 1.4570         # fused silica at 632.8 nm
LAM_HENE = 632.8


def tir_phases(t1, n=N_GLASS):
    s, c = math.sin(math.radians(t1)), math.cos(math.radians(t1))
    b = math.sqrt(max(0.0, (n * s) ** 2 - 1))
    ds = 2 * math.degrees(math.atan2(b, n * c))
    dp = 2 * math.degrees(math.atan2(n * b, c))
    return ds, dp, dp - ds


def kappa(t1=45.0, n=N_HENE, lam=LAM_HENE):
    return 2 * math.pi / lam * math.sqrt((n * math.sin(math.radians(t1))) ** 2 - 1)


def ftir(d, t1=45.0, pol="s", n=N_HENE, lam=LAM_HENE):
    k0 = 2 * math.pi / lam
    ka = kappa(t1, n, lam)
    q = k0 * n * math.cos(math.radians(t1))
    q1 = q if pol == "s" else q / n ** 2
    return 1 / (1 + ((q1 * q1 + ka * ka) ** 2 / (4 * q1 * q1 * ka * ka)) * math.sinh(ka * d) ** 2)


def pile(N, R):
    return (1 - R) / (1 + (2 * N - 1) * R)


def pile_plain(N, R):
    return (1 - R) ** (2 * N)


def degree(T):
    return (1 - T) / (1 + T)


def _bisect(f, a, b):
    for _ in range(80):
        m = (a + b) / 2
        if (f(a) < 0) == (f(m) < 0):
            a = m
        else:
            b = m
    return (a + b) / 2


# ---------------------------------------------------------------------------------------------- numbers of the text
_p50 = tir_phases(50.0)
assert [round(v, 1) for v in _p50] == [62.5, 108.8, 46.3]
DELTA_MAX_AT = _bisect(lambda t: tir_phases(t + 1e-6)[2] - tir_phases(t - 1e-6)[2], 45.0, 60.0)
DELTA_MAX = tir_phases(DELTA_MAX_AT)[2]
assert round(DELTA_MAX, 1) == 46.4 and round(DELTA_MAX_AT, 1) == 51.1
CROSS45 = (_bisect(lambda t: tir_phases(t)[2] - 45, 42.0, DELTA_MAX_AT),
           _bisect(lambda t: tir_phases(t)[2] - 45, DELTA_MAX_AT, 89.0))
assert [round(v, 1) for v in CROSS45] == [47.9, 55.2]
assert round(1 / kappa(), 0) == 262
assert round(ftir(100.0), 3) == 0.726 and round(ftir(400.0), 4) == 0.0775
assert round(ftir(100.0, pol="p"), 3) == 0.863 and round(ftir(400.0, pol="p"), 3) == 0.167
assert abs(ftir(0.0) - 1) < 1e-15
R_B = 0.15529
assert [round(pile(N, R_B), 3) for N in (1, 4, 10)] == [0.731, 0.405, 0.214]
assert [round(degree(pile(N, R_B)), 2) for N in (1, 4, 10)] == [0.16, 0.42, 0.65]
assert round(degree(pile(1, R_B)), 3) == 0.155 and round(pile_plain(10, 0.1553), 3) == 0.034


# ---------------------------------------------------------------------------------------------- drawings
def s_dots(c, p, q, k=3, color="ink", r=1.3, ends=0.2):
    """k dots along the beam from p to q, spread over the part between the fractions ends and 1 - ends."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    for f in np.linspace(ends, 1 - ends, k):
        c.point(p + f * (q - p), r=r, color=color)


def p_arrows(c, p, q, k=3, size=0.1, color="ink", ends=0.2):
    """k short double arrows across the beam from p to q, each of half length size, in drawing units."""
    from phb.figlib import style
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = (q - p) / np.linalg.norm(q - p)
    nrm = np.array([-d[1], d[0]])
    for f in np.linspace(ends, 1 - ends, k):
        m = p + f * (q - p)
        c.arrow(m - size * nrm, m + size * nrm, color=color, width=style.CTRL, both=True)
