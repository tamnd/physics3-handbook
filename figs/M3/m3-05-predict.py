"""M3, Chapter 5, fig:orb-predict. A planet on an ellipse round the Sun (e = 0.4, drawn larger than Mercury's 0.21),
inside a ring of matter of radius 2.4 a that goes round the Sun in the same plane, a model of an outer planet spread
along its orbit. The near point (perihelion) is marked."""

import math

import numpy as np

from phb.figlib import figure, style

A, E, RING = 1.0, 0.4, 2.4
PHI = np.linspace(0, 2 * math.pi, 241)
RR = A * (1 - E * E) / (1 + E * np.cos(PHI))
ORB = np.stack([RR * np.cos(PHI), RR * np.sin(PHI)], axis=1)
ALT = ("A dot for the Sun inside an ellipse, the orbit of a planet, with an arrow on it for the way it goes round. "
       "A wide grey circle round both is a ring of matter. The near point of the ellipse, the perihelion, is marked "
       "on the right of the Sun. Two curved arrows at the perihelion point forward and back along the ring.")


@figure("m3-05-predict", size=(2.9, 2.6), alt=ALT)
def predict(a):
    a.circle((0, 0), RING, color="light", width=6.0)
    a.circle((0, 0), RING, color="muted", width=style.CONSTR)
    a.text((RING * math.cos(math.radians(130)), RING * math.sin(math.radians(130))), "ring of matter",
           pos="above left", gap=4)
    a.path(ORB, color="ink", width=style.CURVE, closed=True)
    a.arrow(tuple(ORB[60]), tuple(ORB[64]), color="ink", width=style.CURVE)
    a.point((0, 0), color="accent", r=3.0)
    a.text((0, 0), "Sun", pos="below", gap=4)
    rp = A * (1 - E)
    a.point((rp, 0), color="ink", r=1.8)
    a.text((rp, 0), "perihelion", pos="above left", gap=3)
    a.segment((0, 0), (rp, 0), color="muted", width=style.CONSTR, dash="dashed")
    a.arc((0, 0), rp + 0.35, 6, 30, color="accent", width=style.CTRL, arrow="->")
    a.arc((0, 0), rp + 0.35, -30, -6, color="accent", width=style.CTRL, arrow="<-")
    a.text((rp + 0.4, 0.0), "?", pos="right", gap=2)
