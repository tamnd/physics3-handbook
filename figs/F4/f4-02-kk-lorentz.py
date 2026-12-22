"""F4, Chapter 2, fig:ctr-kk-lorentz. The real part from the imaginary part, for one line.

The model medium of fig:ctr-opening, chi = omega_p^2/(omega_0^2 - omega^2 + 2 i gamma omega) with omega_p = 0.6
omega_0 and gamma = 0.05 omega_0, written chi = chi' - i chi''. (a) chi'' (accent) and chi' (ink) against
omega/omega_0 from 0 to 2.5; chi'' peaks near 3.6 and chi' swings between about +1.9 and -1.7. The dots are chi' at
omega/omega_0 = 0.25, 0.5, 0.75, 0.9, 1.1, 1.25, 1.5, 2 and 2.5 computed from chi'' only by the principal value of
eq:ctr-kk-even, on a grid of step 1e-4 up to 400 omega_0, with the pole at omega' = omega taken out analytically;
the removable point at omega' = omega takes the mean of its neighbours, and each
agrees with chi' to 1e-8 (asserted). (b) The index n = Re sqrt(1 + chi) (ink) and the narrow-line estimate
sqrt(1 + omega_p^2/(omega_0^2 - omega^2)) (dashed, cut where it leaves 0 to 2 or is not real), against
omega/omega_0; the dots at 0.5 and 2 are n = 1.215750 and 0.938376 (asserted), where the estimate gives 1.216553 and
0.938083.
"""

import math

import numpy as np
from _f4_02 import clip

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

WP, G = 0.6, 0.05


def chi(w):
    return WP ** 2 / (1 - w * w + 2j * G * w)


W = np.linspace(0.0, 2.5, 2501)
C = chi(W)
C1, C2 = C.real, -C.imag
assert abs(C2.max() - 3.6) < 0.01 and round(float(C1.max()), 1) == 1.9 and round(float(C1.min()), 1) == -1.7

GRID = np.arange(1, 4000001) * 1e-4
K2 = -chi(GRID).imag


def kk(w):
    """chi'(w) from chi'' by eq:ctr-kk-even, with the pole at w' = w taken out."""
    k0 = float(-chi(w).imag)
    with np.errstate(divide="ignore", invalid="ignore"):
        f = (GRID * K2 - w * k0) / (GRID * GRID - w * w)
    at = np.flatnonzero(np.abs(GRID - w) < 1e-9)
    f[at] = (f[at - 1] + f[at + 1]) / 2
    a, b = GRID[0], GRID[-1]
    integral = np.trapezoid(f, GRID) + w * k0 * math.log(abs((b - w) * (a + w) / ((b + w) * (a - w)))) / (2 * w)
    return 2 / math.pi * integral


WK = [0.25, 0.5, 0.75, 0.9, 1.1, 1.25, 1.5, 2.0, 2.5]
CK = [kk(w) for w in WK]
assert all(abs(ck - chi(w).real) < 1e-8 for w, ck in zip(WK, CK))

N = np.sqrt(1 + C).real
with np.errstate(divide="ignore", invalid="ignore"):
    V = 1 + WP ** 2 / (1 - W * W)
    EST = np.where(np.isfinite(V) & (V > 0), np.sqrt(np.abs(V)), np.nan)
NA, NB = np.sqrt(1 + chi(0.5)).real, np.sqrt(1 + chi(2.0)).real
assert round(NA, 6) == 1.215750 and round(NB, 6) == 0.938376
assert round(math.sqrt(1.48), 6) == 1.216553 and round(math.sqrt(0.88), 6) == 0.938083

ALT = ("(a) A graph against the frequency from 0 to 2.5 times the line frequency. The coloured curve, the absorbing "
       "part, is near zero except for a sharp peak of about 3.6 at the line. The dark curve, the real part, rises "
       "from 0.36 to about 1.9 a little below the line, swings to about minus 1.7 a little above it and climbs "
       "back toward "
       "zero. Dots computed from the absorbing part sit on the dark curve. (b) The index against the same "
       "frequency: it rises from about 1.17 to 1.8 below the line, drops to about 0.4 above it and climbs toward "
       "1. A dashed estimate follows it away from the line. Dots mark 0.5 and 2.")


@figure("f4-02-kk-lorentz", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def kk_lorentz(a, b):
    f = ph.Frame(a, (0, 2.5), (-2, 4), box=(0, 0, 2.4, 1.9))
    f.axes("\\omega/\\omega_0", "", xticks=[0, 0.5, 1, 1.5, 2, 2.5], yticks=[-2, 0, 2, 4], grid=False, xat=-2)
    a.path([f(0, 0), f(2.5, 0)], color="light", width=style.GRID)
    f.curve((W, C2), color="accent", width=style.CURVE)
    f.curve((W, C1), color="ink", width=style.CURVE)
    for w, ck in zip(WK, CK):
        f.point(w, ck, r=1.8)
    a.caption = "$\\chi''$ and $\\chi'$"

    g = ph.Frame(b, (0, 2.5), (0, 2), box=(0, 0, 2.4, 1.9))
    g.axes("\\omega/\\omega_0", "n", xticks=[0, 0.5, 1, 1.5, 2, 2.5], yticks=[0, 0.5, 1, 1.5, 2], grid=False)
    g.curve((W, N), color="ink", width=style.CURVE)
    for q in clip(g, W, EST):
        b.path(q, color="ink", width=style.CTRL, dash="dashed")
    g.point(0.5, NA, r=1.8)
    g.point(2.0, NB, r=1.8)
    b.caption = "the index"
