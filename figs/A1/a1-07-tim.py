"""A1, Chapter 7, fig:str-tim. An electrical-substitution radiometer in a cut through its axis, drawn after the
Total Irradiance Monitor of SORCE (kopp2005; butler2008): sunlight from the left passes the shutter (drawn open) and
the precision aperture of area A at the front, and falls into a cone blackened inside. A heater on the cone and a
heat sink around it keep the cone at a fixed temperature; when the shutter opens, the electrical power drops by
Delta P, and the flux is Delta P / A. Not to scale.
"""

import numpy as np

from phb.figlib import figure, style

from _a1_07 import not_to_scale

AP = 0.42                         # the half-width of the precision aperture
X_AP, X_SH = 3.0, 2.2             # the aperture and the hinge of the shutter
CONE = [(4.0, 0.75), (8.4, 0.0), (4.0, -0.75)]

ALT = ("A cut through a radiometer, not to scale. Sunlight comes in from the left as three arrows. It passes an open "
       "shutter and a precision aperture of area A, a round hole in a plate at the front, and enters a cone that is "
       "black inside. A zigzag heater wraps the cone, and a heat sink surrounds it. A note says that when the shutter "
       "opens the heater power drops by delta P, and the flux is delta P over A.")


def zigzag(a, b, n=14, h=0.12):
    a, b = np.asarray(a, float), np.asarray(b, float)
    d = b - a
    nrm = np.array([-d[1], d[0]]) / np.hypot(*d)
    return [a + d * i / n + (h if i % 2 else 0.0) * nrm for i in range(n + 1)]


@figure("a1-07-tim", size=(4.25, 2.2), alt=ALT)
def tim(c):
    for y in (-0.28, 0.0, 0.28):
        c.arrow((0.0, y), (3.45, y), color="accent", width=style.VECTOR)
    c.text((0.95, 0.3), "sunlight", pos="above")
    # the shutter, open, hinged above the beam
    c.path([(X_SH, 0.62), (X_SH + 0.55, 1.25)], color="ink", width=2.0)
    c.text((X_SH + 0.55, 1.25), "shutter", pos="above")
    # the precision aperture: a plate with a hole
    c.path([(X_AP, AP), (X_AP, 1.35)], color="ink", width=2.4)
    c.path([(X_AP, -AP), (X_AP, -1.35)], color="ink", width=2.4)
    c.text((X_AP, -1.35), "precision aperture, area $A$", pos="below")
    # the heat sink round the cavity
    c.rounded_rect(3.6, -1.1, 9.0, 1.1, 0.12, color="muted", width=style.VECTOR, fill="light")
    c.text((8.9, 1.1), "heat sink", pos="above left")
    # the black cone and the heater on it
    c.polygon(CONE, color="ink", width=style.VECTOR, fill="ink!80")
    c.path(zigzag((4.25, 0.71), (8.1, 0.06)), color="accent", width=style.VECTOR)
    c.path(zigzag((4.25, -0.71), (8.1, -0.06), h=-0.12), color="accent", width=style.VECTOR)
    c.text((6.2, -0.88), "black cone", pos="center")
    c.text((6.2, 0.88), "heater", pos="center", color="accent")
    c.text((6.3, -1.45), r"flux $= \Delta P / A$", pos="below")
    not_to_scale(c, (0.95, 1.3))
