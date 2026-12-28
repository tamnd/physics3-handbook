"""Q1, Chapter 12, fig:wpk-shull-setup. Shull's double-crystal spectrometer seen from above, a sketch not to scale
(inches). The neutrons come from the lower left at 41.6 degrees to the first crystal, whose face runs at 20.8
degrees, and leave along the x axis. They pass a slit at x = 2.4 between two bars with gadolinium edges and spread
into a fan (dashed, far wider than it is). The second crystal at x = 3.9 is drawn turned by epsilon = 7 degrees
from the parallel setting (thin dashed line), and the reflected beam leaves at twice its angle to a detector. The
program checks the law of reflection at both crystals.
"""

import math

from phb.figlib import FULL, figure, style

ALT = ("A sketch seen from above, not to scale. A wide arrow labelled neutrons from the reactor comes from the lower "
       "left to a long thin block labelled first silicon crystal. A narrow beam leaves it to the right and passes a "
       "gap between two short dark bars labelled slit with gadolinium edges. Behind the slit the beam spreads into a "
       "thin fan drawn dashed. It reaches a second long thin block labelled second silicon crystal, which is drawn "
       "turned by a small angle epsilon, and the reflected beam goes up to a box labelled detector.")

R1, R2, XS = (1.2, 1.0), (3.9, 1.0), 2.4
IN = 41.6
F1 = IN / 2
EPS = 7.0
F2 = F1 + EPS
OUT = 2 * F2


def unit(deg):
    r = math.radians(deg)
    return (math.cos(r), math.sin(r))


def mirror(deg, face):
    """The direction (degrees) of a ray at deg after reflection from a face at the angle face."""
    return (2 * face - deg) % 360


assert abs(mirror(IN, F1) - 0) < 1e-9 and abs(mirror(0, F2) - OUT) < 1e-9


def block(c, p, face, side):
    """A thin crystal with one face through p at the angle face, on the side side (+1 left of the face, -1 right)."""
    t, n = unit(face), unit(face + 90 * side)
    pts = []
    for a, b in ((-0.4, 0), (0.4, 0), (0.4, 0.07), (-0.4, 0.07)):
        pts.append((p[0] + a * t[0] + b * n[0], p[1] + a * t[1] + b * n[1]))
    c.polygon(pts, fill="light", color="ink", width=style.CTRL)
    return pts


@figure("q1-12-shull-setup", size=(FULL, 2.2), alt=ALT)
def shull_setup(c):
    d = unit(IN)
    nrm = unit(IN + 90)
    tip = (R1[0] - 0.04 * d[0], R1[1] - 0.04 * d[1])
    tail = (R1[0] - 1.2 * d[0], R1[1] - 1.2 * d[1])
    neck = (R1[0] - 0.3 * d[0], R1[1] - 0.3 * d[1])
    shape = []
    for base, w in ((tail, 0.07), (neck, 0.07), (neck, 0.13), (tip, 0), (neck, -0.13), (neck, -0.07),
                    (tail, -0.07)):
        shape.append((base[0] + w * nrm[0], base[1] + w * nrm[1]))
    c.polygon(shape, fill="light", color="ink", width=style.CTRL)
    c.text(tail, "neutrons from the reactor", pos="below right", size="footnotesize", gap=3)
    b1 = block(c, R1, F1, 1)
    c.text(b1[0], "first silicon crystal", pos="above left", size="footnotesize", gap=3)
    c.path([R1, (XS, R1[1])], color="accent", width=style.VECTOR)
    c.path([(XS, 1.04), (XS, 1.34)], color="ink", width=3.0)
    c.path([(XS, 0.66), (XS, 0.96)], color="ink", width=3.0)
    c.text((XS, 1.34), "slit with gadolinium edges", pos="above", size="footnotesize", gap=4)
    c.path([(XS, 1.0), R2], color="accent", width=style.VECTOR)
    for s in (1, -1):
        c.path([(XS, 1.0), (R2[0], R2[1] + s * 0.11)], color="accent", width=style.CTRL, dash="dashed")
    ref = unit(F1)
    c.path([(R2[0] - 0.5 * ref[0], R2[1] - 0.5 * ref[1]), (R2[0] + 0.6 * ref[0], R2[1] + 0.6 * ref[1])],
           color="muted", width=style.CONSTR, dash="dashed")
    b2 = block(c, R2, F2, -1)
    c.text((R2[0], b2[3][1]), "second silicon crystal", pos="below", size="footnotesize", gap=6)
    f2 = unit(F2)
    c.angle(R2, (R2[0] + 0.6 * ref[0], R2[1] + 0.6 * ref[1]), (R2[0] + 0.6 * f2[0], R2[1] + 0.6 * f2[1]),
            label=r"\varepsilon", r=34)
    o = unit(OUT)
    end = (R2[0] + 0.8 * o[0], R2[1] + 0.8 * o[1])
    c.arrow(R2, end, color="accent", width=style.VECTOR)
    c.polygon([(end[0] - 0.2, end[1]), (end[0] + 0.2, end[1]), (end[0] + 0.2, end[1] + 0.28),
               (end[0] - 0.2, end[1] + 0.28)], fill="light", color="ink", width=style.CTRL)
    c.text((end[0] + 0.2, end[1] + 0.14), "detector", pos="right", size="footnotesize", gap=3)
