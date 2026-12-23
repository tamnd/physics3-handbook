"""F4, Chapter 5: the shared tools of the figures of the Laplace transform.

- the circuit of the opening: R = 200 ohm, L = 100 mH, C = 1.0 uF and a step of V0 = 5.0 V, so omega_0 = 1/sqrt(LC)
  = 3162.28 rad/s, alpha = R/2L = 1000 1/s and omega_d = 3000 rad/s; its poles are -1000 +- 3000i 1/s (asserted);
- vstep(t): the capacitor voltage after the switch closes, V0 [1 - e^(-alpha t)(cos omega_d t + (alpha/omega_d)
  sin omega_d t)], zero before;
- step2(t, sig, om): the step response 1 - e^(sig t)(cos om t - (sig/om) sin om t) of a pair of poles sig +- i om
  with the gain 1 at s = 0;
- splane(c, x0, x1, y0, y1, ...): the axes of the s plane, named Re s and Im s;
- cross(c, p, d, color): the mark of a pole, an x of half-size d at p; zero(c, p, r, color): the mark of a zero.
"""

from __future__ import annotations

import math

import numpy as np
from phb.figlib import MAIN, style
from phb.figlib.geom import fmt

R, L, C, V0 = 200.0, 0.100, 1.0e-6, 5.0
W0 = 1 / math.sqrt(L * C)
ALPHA = R / (2 * L)
WD = math.sqrt(W0 * W0 - ALPHA * ALPHA)
assert round(W0, 2) == 3162.28 and ALPHA == 1000.0 and abs(WD - 3000.0) < 1e-9


def vstep(t):
    t = np.asarray(t, float)
    tp = np.clip(t, 0, None)
    v = V0 * (1 - np.exp(-ALPHA * tp) * (np.cos(WD * tp) + ALPHA / WD * np.sin(WD * tp)))
    return np.where(t > 0, v, 0.0)


TPEAK = math.pi / WD
VPEAK = V0 * (1 + math.exp(-ALPHA * TPEAK))
assert round(TPEAK * 1e3, 4) == 1.0472 and round(VPEAK, 4) == 6.7546


def step2(t, sig, om):
    t = np.asarray(t, float)
    tp = np.clip(t, 0, None)
    y = 1 - np.exp(sig * tp) * (np.cos(om * tp) - sig / om * np.sin(om * tp))
    return np.where(t > 0, y, 0.0)


def splane(c, x0, x1, y0, y1, xticks=(), yticks=(), xticklabels=None, yticklabels=None, zero="0", yside="left"):
    """Axes for the s plane. The names sit past the arrow tips (Re s to the right, Im s above), so that they keep
    clear of the ticks and of poles near the axes. yside="right" puts the numbers of the y ticks right of the axis,
    for planes whose poles sit just left of it."""
    over = 0.06 * (x1 - x0)
    ylabs = yticklabels if yticklabels else [fmt(y) for y in yticks]
    c.axes(x0, x1, y0, y1, xlabel="", ylabel="", xticks=xticks, yticks=yticks, xticklabels=xticklabels,
           yticklabels=[""] * len(yticks) if yside == "right" else ylabs, over=over, zero=zero)
    for seg in ([(x0, 0), (x1, 0)], [(0, y0), (0, y1)]):   # again over the shaded half planes
        c.path(seg, color="ink", width=style.AXIS, layer=MAIN)
    c.label((x1 + over, 0), "\\operatorname{Re}s", pos="right", gap=2)
    c.label((0, y1 + over), "\\operatorname{Im}s", pos="above", gap=2)
    if yside == "right":
        for y, lab in zip(yticks, ylabs):
            if lab:
                c.label((0, y), lab, pos="right", size="footnotesize", gap=2.6, tick=True)


def cross(c, p, d, color="accent", width=style.CURVE):
    x, y = p
    c.path([(x - d, y - d), (x + d, y + d)], color=color, width=width)
    c.path([(x - d, y + d), (x + d, y - d)], color=color, width=width)


def zero(c, p, r, color="accent"):
    c.circle(p, r, color=color, width=style.CURVE)
