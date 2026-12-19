"""E1, Chapter 3, exr:gau-disc-cone. A point charge q on the axis of a disc of radius a, at the distance d from its
centre (side view). The lines from q to the rim make the half angle theta of a cone. The flux through the disc equals
the flux through the cap of the sphere of radius sqrt(d^2 + a^2) that the cone cuts out (dashed). Here d = a, and
the flux through the disc, summed over thin rings from Coulomb's law, is (1 - cos theta)/2 = 0.146 of q/eps0
(assert)."""

import math

import numpy as np
from _e1_03 import charge

from phb.figlib import figure, style

D, A = 1.0, 1.0
TH = math.atan2(A, D)
RS = np.linspace(0, A, 200001)
FLUX = float(np.trapezoid(D / (4 * math.pi * (D * D + RS * RS) ** 1.5) * 2 * math.pi * RS, RS))  # in q/eps0
assert abs(FLUX - (1 - math.cos(TH)) / 2) < 1e-6 and abs(FLUX - 0.1464) < 1e-4
RC = math.hypot(D, A)

ALT = ("A side view of a flat disc of radius a with a positive charge q on its axis at the distance d. Two straight "
       "lines from the charge to the rim of the disc make the half angle theta with the axis, and a dashed arc of "
       "a sphere centred on the charge passes through the rim.")


@figure("e1-03-exr-disc-cone", size=(3.3, 2.3), alt=ALT)
def cone(c):
    q = (0.0, 0.0)
    c.path([(D, -A), (D, A)], color="accent", width=style.CURVE * 1.8)
    for s in (1, -1):
        c.path([q, (D, s * A)], color="ink", width=style.CTRL)
    c.path([q, (RC + 0.15, 0)], color="muted", width=style.CONSTR, dash="dashed")
    ts = np.linspace(-TH, TH, 81)
    c.path(list(zip(RC * np.cos(ts), RC * np.sin(ts))), color="ink", width=style.VECTOR, dash="dashed")
    c.angle(q, (1, 0), (D, A), r=22, label=r"\theta")
    c.label((D / 2, 0), "d", pos="below")
    c.path([(D + 0.12, 0), (D + 0.12, A)], color="ink", width=style.CTRL, arrow="<->")
    c.label((D + 0.12, A / 2), "a", pos="right")
    c.text((D, -A), "disc", pos="below", color="accent")
    charge(c, q, 1, r=0.07, label="q", pos="left")
