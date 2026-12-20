"""E1, Chapter 13, fig:emw-poynting-flux. The energy that crosses an area A in the time dt.

A plane wave moves along z. The strip shows u = eps0 E0^2 cos^2(kz - wt) as shading (darker where u is larger).
The area A stands across z; the box of length c dt behind it holds the energy that crosses A in the time dt.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style

L = 3.0                    # the wavelength in drawing units
ZA = 6.6                   # the place of the area A
CDT = 0.9                  # the length c dt
H = 0.9                    # half the height of the strip

ALT = ("A long horizontal strip with bands of shading that are dark every half wavelength, for the energy per "
       "volume of a wave moving to the right. A vertical plate marked A stands across the strip near the right. "
       "Just to the left of it, a box of length c d t is outlined. An arrow S points to the right through A.")


@figure("e1-13-poynting-flux", size=(FULL * 0.85, 1.7), alt=ALT)
def poynting_flux(c):
    c.view(-0.3, 9.4, -1.5, 1.35)
    n = 120
    zs = np.linspace(0, 9, n + 1)
    for z0, z1 in zip(zs[:-1], zs[1:]):
        u = math.cos(2 * math.pi * (z0 + z1) / 2 / L) ** 2
        k = 0.97 - 0.32 * u
        c.region([(z0, -H), (z1, -H), (z1, H), (z0, H)], color="series1", k=k)
    c.polygon([(0, -H), (9, -H), (9, H), (0, H)], color="muted", width=style.CONSTR)
    c.polygon([(ZA - CDT, -0.6), (ZA, -0.6), (ZA, 0.6), (ZA - CDT, 0.6)], color="ink", width=style.VECTOR,
              dash="dashed")
    c.segment((ZA, -0.75), (ZA, 0.75), color="ink", width=style.CURVE)
    c.label((ZA, 0.75), "A", pos="above")
    c.arrow((ZA - CDT, -1.15), (ZA, -1.15), color="ink", width=style.CTRL, both=True)
    c.label((ZA - CDT / 2, -1.15), "c\\,\\mathrm{d}t", pos="below")
    c.arrow((ZA, 0.0), (ZA + 1.4, 0.0), color="ink", width=style.CURVE, label="\\mathbf{S}", pos="above")
