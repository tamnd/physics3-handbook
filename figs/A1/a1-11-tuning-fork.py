"""A1, Chapter 11, fig:hub-tuning-fork. The tuning fork of Hubble's classes of galaxies (hubble1926; the fork shape
that Hubble gave them later), a sketch. The handle holds the ellipticals E0, E3 and E7, ovals with b/a = 1 - n/10,
so 1, 0.7 and 0.3. At the fork sits S0, a disc with a large bulge and no arms. The upper prong holds the spirals Sa,
Sb and Sc, the lower one the barred spirals SBa, SBb and SBc: from a to c the bulge shrinks and the arms open out
and grow patchy. The irregulars, Irr, stand apart. The arms are logarithmic spirals r = r0 exp(k theta), with k =
0.18, 0.30 and 0.45 for a, b and c.
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph
from phb.figlib import tint

ELL = [(0, 1.0), (3, 0.7), (7, 0.3)]
assert all(abs(q - (1 - n / 10)) < 1e-9 for n, q in ELL)
ARMS = {"a": (0.18, 0.40), "b": (0.30, 0.26), "c": (0.45, 0.14)}   # pitch k and the radius of the bulge
FILL = tint("ink", 0.35)

ALT = ("A sketch shaped like a tuning fork lying on its side. Along the handle on the left, three filled ovals "
       "labelled E0, E3 and E7 go from round to flat. At the fork, S0 is a flat disc with a large bright middle. "
       "The upper prong holds three spirals, Sa, Sb and Sc: Sa has a large middle and tightly wound arms, Sc a "
       "small middle and loose, open arms. The lower prong holds SBa, SBb and SBc, the same with a straight bar "
       "through the middle from whose ends the arms start. Apart, at the far right, a ragged patchy shape is "
       "labelled Irr.")


def arms(c, p, k: float, r0: float, rmax: float, start: float = 0.0):
    """Two arms r = r0 exp(k t) from the angle `start`, out to rmax."""
    tmax = math.log(rmax / r0) / k
    t = np.linspace(0, tmax, 80)
    r = r0 * np.exp(k * t)
    for s in (0, math.pi):
        a = t + start + s
        c.path(np.stack([p[0] + r * np.cos(a), p[1] + r * np.sin(a)], axis=1), color="ink", width=style.CURVE)


def spiral(c, p, kind: str, barred: bool):
    k, rb = ARMS[kind]
    c.circle(p, rb, color=None, fill=FILL)
    if barred:
        c.path([(p[0] - 0.42, p[1]), (p[0] + 0.42, p[1])], color=FILL, width=4.0)
        arms(c, p, k, 0.42, 0.85, start=0.0)
    else:
        arms(c, p, k, rb, 0.85)


@figure("a1-11-tuning-fork", size=(5.3, 2.5), aspect="equal", alt=ALT)
def fork(c):
    # the frame of the fork
    c.path([(0.0, 0.0), (4.6, 0.0)], color="light", width=3.0)
    c.path([(4.6, 0.0), (5.4, 1.4), (10.2, 1.4)], color="light", width=3.0)
    c.path([(4.6, 0.0), (5.4, -1.4), (10.2, -1.4)], color="light", width=3.0)
    for k, (n, q) in enumerate(ELL):
        ph.ellipse(c, (0.6 + 1.45 * k, 0.0), 0.55, 0.55 * q, color="ink", width=style.CTRL, fill=FILL)
        c.text((0.6 + 1.45 * k, -0.75), f"E{n}", pos="center")
    ph.ellipse(c, (4.6, 0.0), 0.62, 0.2, color="ink", width=style.CTRL, fill=tint("ink", 0.15))
    ph.ellipse(c, (4.6, 0.0), 0.3, 0.17, color=None, fill=FILL)
    c.text((4.6, -0.55), "S0", pos="center")
    for j, kind in enumerate("abc"):
        x = 6.2 + 1.9 * j
        spiral(c, (x, 1.4), kind, False)
        c.text((x, 2.45), "S" + kind, pos="center")
        spiral(c, (x, -1.4), kind, True)
        c.text((x, -2.45), "SB" + kind, pos="center")
    rng = np.random.default_rng(3)
    for _ in range(9):
        p = (11.6 + rng.uniform(-0.45, 0.45), rng.uniform(-0.4, 0.4))
        c.circle(p, rng.uniform(0.08, 0.2), color=None, fill=FILL)
    c.text((11.6, -0.75), "Irr", pos="center")
