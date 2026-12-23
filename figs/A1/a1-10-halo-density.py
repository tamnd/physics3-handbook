"""A1, Chapter 10, fig:mwy-halo-density. How dense the dark halo is, against the stars of the disk, on log scales.

The halo is the one that keeps the rotation curve flat at v = 230 km/s (V0): the mass inside r is v^2 r / G, so its
density is rho = v^2 / (4 pi G r^2), drawn from 1 to 100 kpc in solar masses per cubic parsec (G = 4.30091e-3 pc
(km/s)^2 / Msun). At the Sun, 8.2 kpc out, it is 0.0146 Msun/pc^3. The stars of the disk are a model: the density in
the plane of an exponential disk of scale length 2.6 kpc (blandhawthorn2016), rho0 exp(-R / 2.6 kpc), with rho0 set so
that the stars near the Sun have 0.04 Msun/pc^3 (rho0 = 0.94 Msun/pc^3); drawn to 30 kpc, where it is 9e-6. Near the
Sun the stars are 2.7 times as dense as the halo, but the halo falls only as r^-2 and the disk exponentially, so the
two cross at 13.4 kpc (the program finds it), and the halo fills a sphere, not a thin disk.
"""

import math

import numpy as np

from _a1_10 import H_DISK, R0, V0
from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

G_PC = 4.30091e-3                 # pc (km/s)^2 / Msun
RHO_SUN_STARS = 0.04              # Msun/pc^3 of stars near the Sun (model)
RHO0 = RHO_SUN_STARS * math.exp(R0 / H_DISK)


def halo(r_kpc: float) -> float:
    return V0 ** 2 / (4 * math.pi * G_PC * (1e3 * r_kpc) ** 2)


def disk(r_kpc: float) -> float:
    return RHO0 * math.exp(-r_kpc / H_DISK)


lo, hi = 5.0, 30.0
for _ in range(100):
    mid = 0.5 * (lo + hi)
    lo, hi = (mid, hi) if disk(mid) > halo(mid) else (lo, mid)
R_CROSS = 0.5 * (lo + hi)
assert round(halo(R0), 4) == 0.0146, halo(R0)
assert round(RHO0, 2) == 0.94 and round(RHO_SUN_STARS / halo(R0), 1) == 2.7 and round(R_CROSS, 1) == 13.4, R_CROSS
assert 0.9 < halo(1.0) < 1.0 and 9e-5 < halo(100.0) < 1e-4 and 9e-6 < disk(30.0) < 1e-5

ALT = ("A graph on log scales of the density, from one millionth to 10 solar masses per cubic parsec, against the "
       "distance from the centre, from 1 to 100 kiloparsecs. A straight line for the dark halo of a flat rotation "
       "curve at 230 kilometres per second falls from about 1 at 1 kiloparsec to 0.0001 at 100 kiloparsecs, by a "
       "factor 100 for each factor 10 in distance. A curve for the stars of the disk, a model, starts near 0.6 at "
       "1 kiloparsec and bends down ever more steeply, to about 0.00001 at 30 kiloparsecs. At the Sun, at 8.2 "
       "kiloparsecs, the stars have 0.04 and the halo 0.015 solar masses per cubic parsec. The two cross near 13 "
       "kiloparsecs; beyond it the halo is the denser.")


@figure("a1-10-halo-density", size=(WIDE, 2.7), aspect="auto", alt=ALT)
def halo_density(c):
    f = ph.Frame(c, (0, 2), (-6, 1), box=(0.0, 0.0, 3.2, 2.3))
    f.axes("r", r"\rho", r"\mathrm{kpc}", r"M_\odot/\mathrm{pc^3}", xticks=[0, 1, 2], xticklabels=["1", "10", "100"],
           yticks=list(range(-6, 2)), yticklabels=["10^{-6}", "", "10^{-4}", "", "10^{-2}", "", "1", ""],
           over=(0.12, 0.12))
    for dec in (0, 1):
        for m in range(2, 10):
            c.tick(f(dec + math.log10(m), -6), (0, 1), length=1.8)
    xs = np.linspace(0, 2, 101)
    f.curve((xs, [math.log10(halo(10 ** x)) for x in xs]), color="accent", width=style.CURVE)
    xd = np.linspace(0, math.log10(30), 101)
    f.curve((xd, [math.log10(disk(10 ** x)) for x in xd]), color="ink", width=style.CURVE)
    ls = math.log10(R0)
    c.segment(f(ls, -6), f(ls, 1), color="muted", width=style.CTRL, dash="dashed")
    c.text(f(ls, -5.6), "Sun", pos="right", gap=2, color="mutedtext")
    c.point(f(ls, math.log10(halo(R0))), color="accent", r=1.8)
    c.point(f(ls, math.log10(disk(R0))), color="ink", r=1.8)
    c.text(f(1.55, math.log10(halo(10 ** 1.55))), "dark halo", pos="above right", gap=2, color="accent")
    c.text(f(0.04, 0.2), "stars of the disk (model)", pos="above right", gap=2)
