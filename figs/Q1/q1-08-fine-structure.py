"""Q1, Chapter 8, fig:bhr-fine-structure. The seven components of H-alpha (n = 3 to 2) from the levels of H I in the
NIST Atomic Spectra Database (data/Q1/nist-levels), in wave number minus Bohr's wave number with the reduced mass,
R_H (1/4 - 1/9), R_H = R_inf/(1 + m_e/m_p) (CODATA 2022). The strength of a component (n l j) to (2 l' j') is
(2j + 1)(2j' + 1) max(l, l') {l j 1/2; j' l' 1}^2 |int R_nl R_2l' r^3 dr|^2, for upper levels filled in proportion to
their numbers of states (2j + 1); the radial integrals are summed numerically from the hydrogen functions R_nl. The
curve is the sum of the components with the Doppler width of atoms of mass m_H at 300 K (a Gaussian of standard
deviation sigma/sigma_0 = sqrt(kT/(m c^2))). The NIST line is the observed air wavelength 656.279 nm
(data/Q1/nist-h-lines) put into vacuum with Edlen's formula.
"""

import math
from fractions import Fraction

import numpy as np
from _q1_01 import C, K_B, M_U, rows

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A plot against the wave number minus Bohr's wave number of H alpha, from minus 0.2 to 0.6 per centimetre. "
       "Seven vertical sticks have heights from 0.01 to 1: the tallest stands at 0.073 and the second tallest, 0.56,"
       " at 0.403, with smaller sticks at minus 0.061, 0.037, 0.259, 0.305 and 0.368. A smooth curve over them has "
       "two peaks near 0.07 and 0.39. A dashed line at 0 is labelled Bohr, and a dashed line at 0.216 is labelled "
       "NIST.")

R_INF, MP = 10973731.568157, 1836.152673426
L_OF = "spdfgh"
LEV = {(int(r["n"]), L_OF.index(r["l"]), float(Fraction(r["j"]))): float(r["level_cm-1"])
       for r in rows("nist-levels", "h-levels") if r["n"] != "limit"}


def radial(n, l, r):
    rho = 2 * r / n
    k, a = n - l - 1, 2 * l + 1
    lag0, lag1 = np.ones_like(rho), 1 + a - rho
    lag = lag0 if k == 0 else lag1
    for i in range(1, k):
        lag0, lag1 = lag1, ((2 * i + 1 + a - rho) * lag1 - (i + a) * lag0) / (i + 1)
        lag = lag1
    norm = math.sqrt((2 / n) ** 3 * math.factorial(n - l - 1) / (2 * n * math.factorial(n + l)))
    return norm * np.exp(-rho / 2) * rho ** l * lag


R_GRID = np.arange(1, 100000) * 0.002


def dipole(n1, l1, n2, l2):
    return float(np.sum(radial(n1, l1, R_GRID) * radial(n2, l2, R_GRID) * R_GRID ** 3) * 0.002)


def sixj(a, b, c, d, e, f):
    def tri(x, y, z):
        return (math.factorial(round(x + y - z)) * math.factorial(round(x - y + z)) * math.factorial(round(-x + y + z))
                / math.factorial(round(x + y + z + 1)))
    pre = math.sqrt(tri(a, b, c) * tri(a, e, f) * tri(d, b, f) * tri(d, e, c))
    s = 0.0
    for t in range(40):
        args = [t - a - b - c, t - a - e - f, t - d - b - f, t - d - e - c, a + b + d + e - t, a + c + d + f - t,
                b + c + e + f - t]
        if min(args) < -1e-9:
            continue
        s += (-1) ** t * math.factorial(t + 1) / math.prod(math.factorial(round(x)) for x in args)
    return pre * s


def components(nu):
    out = []
    for (n1, l1, j1), e1 in LEV.items():
        for (n2, l2, j2), e2 in LEV.items():
            if n1 == nu and n2 == 2 and abs(l1 - l2) == 1 and abs(j1 - j2) <= 1:
                s = (2 * j1 + 1) * (2 * j2 + 1) * max(l1, l2) * sixj(l1, j1, 0.5, j2, l2, 1) ** 2
                out.append((e1 - e2, s * dipole(nu, l1, 2, l2) ** 2))
    return out


def edlen(lam_vac_nm):
    s2 = (1000 / lam_vac_nm) ** 2
    return 1 + 1e-8 * (8342.13 + 2406030 / (130 - s2) + 15997 / (38.9 - s2))


BOHR = R_INF / (1 + 1 / MP) * (1 / 4 - 1 / 9) / 100          # cm^-1
COMP = sorted((e - BOHR, s) for e, s in components(3))
TOP = max(s for _, s in COMP)
COMP = [(x, s / TOP) for x, s in COMP]
LAM_AIR = {int(r["n_upper"]): float(r["obs_wl_nm"]) for r in rows("nist-h-lines", "h-lines")
           if r["series"] == "Balmer"}[3]
LAM_VAC = LAM_AIR
for _ in range(5):
    LAM_VAC = LAM_AIR * edlen(LAM_VAC)
NIST = 1e7 / LAM_VAC - BOHR
SIG = BOHR * math.sqrt(K_B * 300 / (1.00782503 * M_U * C ** 2))


def profile(x):
    return sum(s * math.exp(-((x - x0) / SIG) ** 2 / 2) for x0, s in COMP)


XS = [-0.2 + 0.8 * i / 400 for i in range(401)]
YS = [profile(x) for x in XS]
PEAKS = [XS[i] for i in range(1, 400) if YS[i] > YS[i - 1] and YS[i] > YS[i + 1]]
YMAX = max(YS)
assert len(COMP) == 7 and f"{BOHR:.4f}" == "15232.9977"
assert [f"{x:.3f}" for x, _ in COMP] == ["-0.061", "0.037", "0.073", "0.259", "0.305", "0.368", "0.403"]
assert [f"{s:.2f}" for _, s in COMP] == ["0.02", "0.11", "1.00", "0.12", "0.01", "0.23", "0.56"]
assert len(PEAKS) == 2 and abs(PEAKS[0] - 0.07) < 0.015 and abs(PEAKS[1] - 0.39) < 0.015
assert f"{NIST:.3f}" == "0.216"


@figure("q1-08-fine-structure", size=(FULL, 2.6), alt=ALT)
def fine_structure(c):
    g = ph.Frame(c, (-0.2, 0.6), (0, 1.2), box=(0, 0, 9.0, 3.6))
    g.axes("", "", xticks=[-0.2, 0, 0.2, 0.4, 0.6], yticks=[0, 0.5, 1.0], yticklabels=["0", "0.5", "1"],
           grid=False)
    c.label(g(0.6, 0) + (0.25, 0), r"\sigma - \sigma_\mathrm{Bohr}\ (\mathrm{cm^{-1}})", pos="below", gap=8)
    c.text(g(-0.2, 1.2) + (0, 0.25), "relative strength", pos="right", size="footnotesize", gap=4)
    for x0, s in COMP:
        c.segment(g(x0, 0), g(x0, s), color="ink", width=style.CURVE)
    c.curve([g(x, y / YMAX) for x, y in zip(XS, YS, strict=True)], color="accent")
    for x, name in ((0.0, "Bohr"), (NIST, "NIST")):
        c.segment(g(x, 0), g(x, 1.15), color="muted", width=style.CTRL, dash="dashed")
        c.text(g(x, 1.15), name, pos="above", size="footnotesize", gap=2)
