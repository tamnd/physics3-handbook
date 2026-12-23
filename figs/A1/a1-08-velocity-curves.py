"""A1, Chapter 8, fig:hrd-velocity-curves. The spectroscopic binary of ex:hrd-sb-masses: circular orbits seen edge on,
P = 5.00 d, K1 = 81.0 km/s and K2 = 108.0 km/s, the velocity of the barycentre taken as 0. Top: the radial
velocities v1 = K1 sin(2 pi t/P) and v2 = -K2 sin(2 pi t/P) over two periods. Bottom: the line H-alpha (656.28 nm) in
the light of the pair at the moments a (t = P/4), b (P/2), c (3P/4) and d (P). Each star gives a dip of Gaussian
shape (width 0.05 nm) at its Doppler-shifted wavelength, lambda (1 + v/c): 81 km/s moves the line by 0.177 nm and
108 km/s by 0.236 nm. Star 1, the heavier and brighter, gives the deeper dip (0.40 against 0.25 of the continuum).
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

import _a1_08 as t

P, K1, K2 = t.EX_P, t.EX_K1, t.EX_K2
D1, D2 = t.H_ALPHA * K1 / t.C_KMS, t.H_ALPHA * K2 / t.C_KMS
assert abs(D1 - 0.177) < 0.001 and abs(D2 - 0.236) < 0.001
MOMENTS = [("a", P / 4), ("b", P / 2), ("c", 3 * P / 4), ("d", P)]
WIDTH, DEPTH1, DEPTH2 = 0.05, 0.40, 0.25


def v1(x: float) -> float:
    return K1 * math.sin(2 * math.pi * x / P)


def v2(x: float) -> float:
    return -K2 * math.sin(2 * math.pi * x / P)


def flux(lam: float, x: float) -> float:
    l1, l2 = t.H_ALPHA * (1 + v1(x) / t.C_KMS), t.H_ALPHA * (1 + v2(x) / t.C_KMS)
    return (1 - DEPTH1 * math.exp(-0.5 * ((lam - l1) / WIDTH) ** 2)
            - DEPTH2 * math.exp(-0.5 * ((lam - l2) / WIDTH) ** 2))


ALT = ("Top: two sine curves of radial velocity in kilometres per second against time in days, from 0 to 10 days. "
       "The solid curve of star 1 swings between plus and minus 81; the dashed curve of star 2 swings between minus "
       "and plus 108, always opposite to star 1. Dashed vertical lines mark the moments a, b, c and d at 1.25, 2.5, "
       "3.75 and 5 days. Bottom: four small plots of the light against wavelength near the line H-alpha at 656.3 "
       "nanometres, one for each moment. At a, the line is split in two: the deeper dip of star 1 to the red side "
       "and the shallower dip of star 2 to the blue side. At b and d there is one deep dip at 656.3. At c the "
       "line is split again, with the two dips on swapped sides.")


@figure("a1-08-velocity-curves", size=(5.3, 3.6), aspect="auto", alt=ALT)
def velocity_curves(c):
    f = ph.Frame(c, (0.0, 2 * P), (-130.0, 170.0), box=(0.0, 2.1, 4.6, 3.9))
    f.axes("t", r"v_\mathrm{r}", "d", "km/s", xticks=[0, 2, 4, 6, 8, 10],
           yticks=[-100, 0, 100], grid=False, over=(0.2, 0.15))
    c.path([f(0, 0), f(2 * P, 0)], color="muted", width=style.CONSTR)
    f.curve(v1, color="series1", width=style.CURVE)
    f.curve(v2, color="series2", width=style.CURVE, dash="dashed")
    c.text(f(6.25, K1), "star 1", pos="above right", gap=3, size="footnotesize", color="series1", halo=True)
    c.text(f(8.75, K2), "star 2", pos="above right", gap=3, size="footnotesize", color="series2", halo=True)
    for name, x in MOMENTS:
        c.path([f(x, -130), f(x, 125)], color="muted", width=style.CTRL, dash="dashed")
        c.label(f(x, 125), name, pos="above", gap=2, size="footnotesize")
    lo, hi = t.H_ALPHA - 0.5, t.H_ALPHA + 0.5
    for k, (name, x) in enumerate(MOMENTS):
        x0 = k * 1.2
        g = ph.Frame(c, (lo, hi), (0.3, 1.05), box=(x0, 0.0, x0 + 0.95, 1.2))
        lams = np.linspace(lo, hi, 301)
        c.path(g.pts(lams, [flux(l, x) for l in lams]), color="ink", width=style.VECTOR)
        c.path([g(lo, 0.3), g(hi, 0.3)], color="ink", width=style.AXIS)
        c.path([g(t.H_ALPHA, 0.3), g(t.H_ALPHA, 1.05)], color="muted", width=style.CTRL, dash="dashed")
        for lam in (t.H_ALPHA - 0.4, t.H_ALPHA, t.H_ALPHA + 0.4):
            c.tick(g(lam, 0.3), (0, 1))
        c.label(g(t.H_ALPHA - 0.4, 0.3), "655.9", pos="below", gap=2.6, size="footnotesize", tick=True)
        c.label(g(t.H_ALPHA + 0.4, 0.3), "656.7", pos="below", gap=2.6, size="footnotesize", tick=True)
        c.label(g(lo, 1.05), name, pos="right", gap=1, size="footnotesize")
    c.label((4.8, 0.0), r"\lambda\;(\mathrm{nm})", pos="right", gap=2)
