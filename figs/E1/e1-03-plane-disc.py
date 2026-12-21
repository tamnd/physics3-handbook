"""E1, Chapter 3, fig:gau-plane-disc. The field on the axis of a uniform disc of radius R and charge per area sigma,
as a fraction of sigma/(2 eps0), against the height z/R: E_z = (sigma/2 eps0) sign(z) (1 - |z|/sqrt(z^2 + R^2)), from
the sum of the fields of rings (the formula is checked against a sum of 4000 rings, assert). Near the disc
(|z| << R) it is close to the field of an infinite sheet, sigma/(2 eps0) on each side and pointing away, with a
jump of sigma/eps0 across the sheet; far away it falls as the field of a point charge."""

import numpy as np
from _e1_03 import Frame

from phb.figlib import WIDE, figure, style


def disc(z):
    return np.sign(z) * (1 - abs(z) / np.sqrt(z * z + 1))


def rings(z, n=4000):
    """The axial field of n thin rings (radii s, width ds) in units of sigma/(2 eps0): the ring field is
    k dq z/(z^2 + s^2)^(3/2) with dq = sigma 2 pi s ds, so each ring adds z s ds/(z^2 + s^2)^(3/2)."""
    s = (np.arange(n) + 0.5) / n
    return float((z * s / n / (z * z + s * s) ** 1.5).sum())


for z in (-1.5, -0.2, 0.05, 0.5, 2.0):
    assert abs(rings(z) - disc(z)) < 2e-3, (z, rings(z), disc(z))

ZS = np.linspace(-2, 2, 801)
ZS = ZS[ZS != 0]

ALT = ("A graph of the field on the axis of a charged disc against the height above it, from minus 2 to 2 disc radii. "
       "The field points away from the disc on both sides, so it is negative below and positive above. Next to the "
       "disc it is close to the constant field of an infinite sheet, shown as a dashed step that jumps from minus "
       "one to one at the sheet; farther away the field of the disc falls toward zero.")


@figure("e1-03-plane-disc", size=(WIDE, 2.4), alt=ALT)
def plane(c):
    f = Frame(c, (-2, 2), (-1.2, 1.2), (0, 0, 4.4, 2.5))
    f.axes(r"z/R", r"E_z\,/\,(\sigma/2\varepsilon_0)", xticks=(-2, -1, 0, 1, 2), yticks=(-1, -0.5, 0, 0.5, 1))
    f.hline(0, color="muted", width=style.CTRL)   # the axis sits at the bottom, clear of the curves; this is E = 0
    f.curve([-2, -1e-9], [-1, -1], color="ink", width=style.VECTOR, dash="dashed")
    f.curve([1e-9, 2], [1, 1], color="ink", width=style.VECTOR, dash="dashed")
    f.curve(ZS[ZS < 0], disc(ZS[ZS < 0]), color="accent")
    f.curve(ZS[ZS > 0], disc(ZS[ZS > 0]), color="accent")
    c.path([f(0, -1.2), f(0, 1.2)], color="accent", width=2.4, layer=1)
    c.text(f(1.2, 1.0), "infinite sheet", pos="above", color="ink")
    c.text(f(0.6, disc(0.6)), "disc", pos="above right", color="accent")
