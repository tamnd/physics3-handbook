"""A1, Chapter 10, fig:mwy-kapteyn. Kapteyn's universe of 1922 beside the galaxy as we know it today, both seen edge-on
and drawn to one scale, with the Sun at the same place in both.

(a) Kapteyn 1922 (kapteyn1922, Table I, p. 303): the surfaces of equal star density are ellipsoids of axis ratio 5.1.
The three drawn are those of density 0.63, 0.1 and 0.01 of the density near the Sun, with semi-axes 602 by 118 pc,
2820 by 553 pc and 8465 by 1660 pc; the last bounds "the whole extent of the stellar system" (p. 304). He found the
Sun about 650 pc from the centre (eq. 37, p. 323) and 38 pc from the plane. (Kapteyn's centre lay toward galactic
longitude 77 degrees of the old system, not toward Sagittarius; an edge-on drawing cannot show the direction.)
(b) Today (blandhawthorn2016): the thin disk of scale height 300 pc and the thick disk of scale height 900 pc, drawn
out to 15 kpc, and the bulge; the Sun is 8.2 kpc from the centre and 25 pc above the plane (too small to show).
"""

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

from _a1_10 import R0

KAPTEYN = [(0.01, 8.465, 1.660), (0.1, 2.820, 0.553), (0.63, 0.602, 0.118)]   # density, semi-axes in kpc
K_SUN = 0.650                                                                   # kpc from his centre
YA, YB = 3.4, -1.6                                                              # the mid-planes of (a) and (b)
T = np.linspace(0, 2 * np.pi, 181)

ALT = ("Two edge-on pictures of the galaxy on one scale, one above the other, with the Sun on one vertical line "
       "through both. Top, Kapteyn's universe of 1922: three nested flat ellipses, the largest about 17 "
       "kiloparsecs long and 3.3 thick, with their centre only 0.65 kiloparsecs from the Sun. Bottom, the galaxy "
       "today: a thin disk 30 kiloparsecs across with a bulge at its centre, 8.2 kiloparsecs from the Sun. "
       "Kapteyn's whole system would fit inside the part of the disk around the Sun.")


def ellipse(c, x0: float, y0: float, a: float, b: float, **kw):
    c.polygon(np.stack([x0 + a * np.cos(T), y0 + b * np.sin(T)], axis=1), **kw)


@figure("a1-10-kapteyn", size=(FULL, 1.95), alt=ALT)
def kapteyn(c):
    xk = -K_SUN
    for k, (rho, a, b) in enumerate(KAPTEYN):
        ellipse(c, xk, YA, a, b, fill=tint("ink", 0.9 - 0.2 * k), color="muted", width=style.CONSTR)
    c.point((xk, YA), color="ink", r=1.4)
    c.path([(xk, YA), (xk - 3.0, YA + 2.1)], color="muted", width=style.CONSTR)
    c.text((xk - 3.0, YA + 2.1), "his centre", pos="left", gap=2)
    c.text((-21.5, YA), "(a) Kapteyn 1922", pos="right", gap=0)

    xc = -R0
    ellipse(c, xc, YB, 15.0, 0.9, fill=tint("ink", 0.9), color=None)
    ellipse(c, xc, YB, 15.0, 0.3, fill=tint("ink", 0.7), color=None)
    ellipse(c, xc, YB, 1.8, 1.1, fill=tint("ink", 0.55), color=None)
    c.point((xc, YB), color="ink", r=1.4)
    c.text((xc, YB - 1.1), "centre", pos="below", gap=2)
    c.text((-21.5, YB + 1.6), "(b) today", pos="right", gap=0)

    c.path([(0, YB - 1.4), (0, YA + 2.2)], color="accent", width=style.CTRL, dash="dashed")
    c.point((0, YA), color="accent", r=2.0)
    c.point((0, YB), color="accent", r=2.0)
    c.text((0, YA + 2.2), "Sun", pos="above", gap=1, color="accent")
    ph.dimension(c, (-21.5, YA - 1.6), (-16.5, YA - 1.6), r"5\ \mathrm{kpc}")
