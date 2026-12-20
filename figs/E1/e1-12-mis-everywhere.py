"""E1, Chapter 12, fig:mxw-mis-everywhere, for mis:mxw-only-capacitors. The displacement current eps0 dE/dt is
wherever E changes, not only between plates. (a) A radio mast over the ground: the field lines of E run from the
mast through the air to the ground, and the field grows and falls with the signal, so a displacement current
(accent) crosses the air along the lines. (b) A wave in empty space, E = E0 cos(kz - wt) (ex:mxw-check-field) at
t = 0: the displacement current density eps0 dE/dt = eps0 w E0 sin(kz - wt) (accent arrows) is a quarter
wavelength ahead of E, and it is the only current there is."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. (a) A tall mast stands on the ground. Curved field lines of E run from the mast through the "
       "air down to the ground on both sides, and arrows in the accent colour along them mark the displacement "
       "current in the air. (b) A cosine curve of E along the z axis of a wave in empty space, with arrows in the "
       "accent colour at points along the axis for the displacement current, a quarter wavelength ahead of the "
       "curve. A note says that there are no charges and no wires.")

GROUND = -0.8


@figure("e1-12-mis-everywhere", size=(FULL, 2.1), panels=2, cols=2, alt=ALT)
def mis_everywhere(a, b):
    a.view(-1.6, 1.6, -1.05, 1.05)
    ph.ground(a, -1.5, 1.5, GROUND)
    a.segment((0, GROUND), (0, 0.8), color="ink", width=2.4)
    a.text((0, 0.8), "mast", pos="above", size="footnotesize")
    for h, w in ((0.15, 0.6), (0.5, 1.0), (0.75, 1.35)):
        t = np.linspace(0, math.pi / 2, 50)
        for s in (-1, 1):
            pts = np.stack([s * (0.04 + w * np.sin(t)), GROUND + (h - GROUND) * np.cos(t)], axis=1)
            a.path(pts, color="ink", width=style.VECTOR)
            i = 24
            d = pts[i + 2] - pts[i]
            d = 0.16 * d / np.hypot(*d)
            q = pts[i] + 0.09 * np.array([-d[1], d[0]]) * s / 0.16
            a.arrow(q, q + d, color="accent", width=style.CURVE)
    a.label((1.0, 0.45), r"\mathbf{E}", pos="center")
    a.label((-1.05, 0.55), r"\varepsilon_0\,\partial\mathbf{E}/\partial t", pos="center", color="accent")
    a.caption = "under a radio mast"

    b.view(-0.3, 4.2, -1.05, 1.05)
    b.arrow((0, 0), (4.0, 0), color="ink", width=style.AXIS)
    b.label((4.0, 0), "z", pos="right")
    z = np.linspace(0, 3.8, 200)
    k = 2 * math.pi / 2.0
    b.path(np.stack([z, 0.65 * np.cos(k * z)], axis=1), color="ink", width=style.CURVE)
    b.label((0, 0.65), r"\mathbf{E}", pos="left")
    for zz in np.arange(0.25, 3.8, 0.25):
        v = 0.55 * math.sin(k * zz)
        if abs(v) > 0.05:
            b.arrow((zz, 0), (zz, v), color="accent", width=style.VECTOR)
    b.label((0.5, 0.55), r"\varepsilon_0\,\partial\mathbf{E}/\partial t", pos="above right", color="accent")
    b.text((2.0, -0.95), "no charges, no wires", size="footnotesize")
    b.caption = "in a wave"
