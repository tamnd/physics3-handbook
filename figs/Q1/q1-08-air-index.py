"""Q1, Chapter 8, fig:bhr-air-index. The refractive index of standard air (15 degrees C, 101325 Pa, 0.03 percent of
CO2) by Edlen's formula of 1966 (eq:bhr-edlen), (n - 1) 1e8 = 8342.13 + 2406030/(130 - s^2) + 15997/(38.9 - s^2),
with s the vacuum wave number in 1/um, from 200 nm to 2000 nm. (a) n - 1; (b) lambda_vac - lambda_air =
lambda_vac (n - 1)/n. The dots are the four Balmer lines in vacuum from R_H (eq:bhr-balmer-vac), with
R_inf = 10973731.568157 /m and m_p/m_e = 1836.152673426 (CODATA 2022).
"""

import math

from _q1_01 import log_ticks

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels against the wavelength in vacuum from 200 nm to 2000 nm on a logarithmic axis. Panel (a): the "
       "refractive index of air minus 1, in units of ten to the minus 4, falls from 3.24 at 200 nm to 2.76 at 656 "
       "nm and levels off near 2.73. Panel (b): the vacuum wavelength minus the air wavelength, in nanometres, rises"
       " from 0.065 at 200 nm through 0.181 at 656 nm to 0.546 at 2000 nm. Four dots on each curve mark the Balmer"
       " lines from 410 nm to 656 nm.")

R_H = 10973731.568157 / (1 + 1 / 1836.152673426)


def n1(lam):
    s2 = (1000 / lam) ** 2
    return 1e-8 * (8342.13 + 2406030 / (130 - s2) + 15997 / (38.9 - s2))


def dl(lam):
    return lam * n1(lam) / (1 + n1(lam))


BALMER = [1e9 / (R_H * (0.25 - 1 / n ** 2)) for n in (3, 4, 5, 6)]
assert f"{n1(200) * 1e4:.2f}" == "3.24" and f"{n1(BALMER[0]) * 1e4:.2f}" == "2.76"
assert f"{n1(2000) * 1e4:.2f}" == "2.73"
assert f"{dl(200):.3f}" == "0.065" and f"{dl(BALMER[0]):.3f}" == "0.181" and f"{dl(2000):.3f}" == "0.546"
LO, HI = math.log10(200), math.log10(2000)
LABELS = {200: "200", 500: "500", 1000: "1000", 2000: "2000"}


def lam_axis(c, g, y0):
    c.path([g(LO, y0), g(HI, y0) + (0.3, 0)], color="ink", width=style.AXIS, arrow="->")
    for v in (200, 300, 400, 500, 600, 700, 800, 900, 1000, 2000):
        c.tick(g(math.log10(v), y0), (0, 1), length=3.0 if v in LABELS else 1.6)
        if v in LABELS:
            c.label(g(math.log10(v), y0), LABELS[v], pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label(g(HI, y0) + (0.3, 0), r"\lambda\ (\mathrm{nm})", pos="right", gap=3)


def curve(c, g, f):
    xs = [LO + (HI - LO) * i / 200 for i in range(201)]
    c.curve([g(x, f(10 ** x)) for x in xs], color="accent")
    for lam in BALMER:
        g.point(math.log10(lam), f(lam), color="ink", r=2.0)


@figure("q1-08-air-index", size=(FULL, 2.4), alt=ALT)
def air_index(c):
    g = ph.Frame(c, (LO, HI), (2.6, 3.4), box=(0, 0, 4.4, 3.2))
    lam_axis(c, g, 2.6)
    c.path([g(LO, 2.6), g(LO, 3.4) + (0, 0.3)], color="ink", width=style.AXIS, arrow="->")
    for y in (2.6, 2.8, 3.0, 3.2, 3.4):
        c.tick(g(LO, y), (1, 0))
        c.label(g(LO, y), f"{y:.1f}", pos="left", size="footnotesize", gap=2.6, tick=True)
    c.label(g(LO, 3.4) + (0, 0.3), r"(n_\mathrm{air} - 1)\ (10^{-4})", pos="right", gap=4)
    curve(c, g, lambda lam: n1(lam) * 1e4)
    c.text(g(HI, 3.4), "(a)", pos="below left")
    h = ph.Frame(c, (LO, HI), (0, 0.6), box=(6.6, 0, 10.6, 3.2))
    lam_axis(c, h, 0)
    c.path([h(LO, 0), h(LO, 0.6) + (0, 0.3)], color="ink", width=style.AXIS, arrow="->")
    for y in (0, 0.2, 0.4, 0.6):
        c.tick(h(LO, y), (1, 0))
        c.label(h(LO, y), f"{y:.1f}", pos="left", size="footnotesize", gap=2.6, tick=True)
    c.label(h(LO, 0.6) + (0, 0.3), r"\lambda_\mathrm{vac} - \lambda_\mathrm{air}\ (\mathrm{nm})", pos="right", gap=4)
    curve(c, h, dl)
    c.text(h(LO, 0.6), "(b)", pos="below right", gap=8)
