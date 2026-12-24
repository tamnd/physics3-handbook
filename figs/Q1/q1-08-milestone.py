"""Q1, Chapter 8, fig:bhr-milestone. The residuals of tbl:bhr-milestone in parts per million: the air wavelength of
each Balmer line from Bohr's model with the reduced mass, R_H = R_inf/(1 + m_e/m_p) (CODATA 2022), and Edlen's
formula (eq:bhr-edlen), minus the observed NIST wavelength (data/Q1/nist-h-lines), with the NIST uncertainty as the
bar. The squares are the same comparison for the centre of the fine structure of each line: the mean wave number of
its components from the NIST levels (data/Q1/nist-levels), weighted by the strengths (2j + 1)(2j' + 1) max(l, l')
{l j 1/2; j' l' 1}^2 |int R_nl R_2l' r^3 dr|^2, for upper levels filled in proportion to their numbers of states.
"""

import math
from fractions import Fraction

import numpy as np
from _q1_01 import rows

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A plot of the residual in parts per million, from minus 20 to 20, for the four lines H alpha, H beta, H "
       "gamma and H delta, with a dashed line at zero. Filled dots labelled Bohr with reduced mass lie at 14.2, 6.1,"
       " 8.7 and 10.6, with error bars of 4.6, 10.3, 1.4 and 1.5. Open squares labelled centre of the fine "
       "structure lie at 0.8, minus 5.1, minus 2.0 and 0.2, with the same error bars.")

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


R_H = R_INF / (1 + 1 / MP)
OBS = {int(r["n_upper"]): (float(r["obs_wl_nm"]), float(r["unc_nm"])) for r in rows("nist-h-lines", "h-lines")
       if r["series"] == "Balmer" and int(r["n_upper"]) <= 6}
ROWS = []
for nu in (3, 4, 5, 6):
    lam, u = OBS[nu]
    bohr_vac = 1e9 / (R_H * (1 / 4 - 1 / nu ** 2))
    comp = components(nu)
    centre_vac = 1e7 / (sum(e * s for e, s in comp) / sum(s for _, s in comp))
    ROWS.append(((bohr_vac / edlen(bohr_vac) - lam) / lam * 1e6, (centre_vac / edlen(centre_vac) - lam) / lam * 1e6,
                 u / lam * 1e6))
assert [f"{b:.1f}" for b, _, _ in ROWS] == ["14.2", "6.1", "8.7", "10.6"]
assert [f"{u:.1f}" for _, _, u in ROWS] == ["4.6", "10.3", "1.4", "1.5"]
assert [f"{m:.1f}" for _, m, _ in ROWS] == ["0.8", "-5.1", "-2.0", "0.2"]
NAMES = [r"\mathrm{H}\alpha", r"\mathrm{H}\beta", r"\mathrm{H}\gamma", r"\mathrm{H}\delta"]


@figure("q1-08-milestone", size=(FULL, 2.6), alt=ALT)
def milestone(c):
    g = ph.Frame(c, (0.4, 4.6), (-20, 20), box=(0, 0, 6.4, 3.8))
    g.axes("", r"\Delta\lambda/\lambda\ (10^{-6})", xticks=[1, 2, 3, 4], xticklabels=NAMES,
           yticks=[-20, -15, -10, -5, 0, 5, 10, 15, 20], grid=False)
    c.segment(g(0.4, 0), g(4.6, 0), color="muted", width=style.CTRL, dash="dashed")
    for i, (b, m, u) in enumerate(ROWS):
        g.errorbars([i + 0.9], [b], yerr=[u], color="ink", r=2.2)
        g.errorbars([i + 1.1], [m], yerr=[u], color="accent", r=0.01)
        p = g(i + 1.1, m)
        c.polygon([p + (-0.07, -0.07), p + (0.07, -0.07), p + (0.07, 0.07), p + (-0.07, 0.07)], fill="white",
                  color="accent", width=style.VECTOR)
    p = g(4.75, 17)
    c.point(p + (0.1, 0), color="ink", r=2.2)
    c.text(p + (0.25, 0), "Bohr with reduced mass", pos="right", size="footnotesize")
    q = g(4.75, 13) + (0.1, 0)
    c.polygon([q + (-0.07, -0.07), q + (0.07, -0.07), q + (0.07, 0.07), q + (-0.07, 0.07)], fill="white",
              color="accent", width=style.VECTOR)
    c.text(q + (0.15, 0), "centre of the fine structure", pos="right", size="footnotesize", color="accent")
