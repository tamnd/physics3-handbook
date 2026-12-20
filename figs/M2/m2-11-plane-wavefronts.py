"""M2, Chapter 11, fig:wsp-plane-wavefronts. A plane wave seen from above: its crests are parallel lines at right
angles to the wave vector k, one wavelength apart. Drawn in units of the wavelength (lambda = 1), with k at 30 degrees
to the x axis. The point P lies on a crest; its position vector r has the part n.r along the direction of k, and
every point of the same crest has the same n.r, so the same phase omega t - k.r. The grey dashed lines are the crests a
quarter of a period later: they have moved a quarter of a wavelength along k."""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

from _m2_11e import unit

ALT = ("Parallel straight lines, the crests of a plane wave, cross a rectangle at an angle. An arrow labelled k "
       "points at right angles to the lines, and the distance between two neighbouring lines is marked lambda. Grey "
       "dashed lines a quarter of the spacing farther along k show the crests a little later. From an origin O an "
       "arrow r goes to a point P on a crest, and a dashed line shows its part along the direction of k.")

ANG = 30.0
BOX = (0.0, 5.4, 0.0, 3.0)


@figure("m2-11-plane-wavefronts", size=(WIDE, 2.4), alt=ALT)
def plane(c):
    n = unit(ANG)
    t = np.array([-n[1], n[0]])
    c.view(BOX[0] - 0.05, BOX[1] + 0.05, BOX[2] - 0.05, BOX[3] + 0.05)
    c.polygon([(BOX[0], BOX[2]), (BOX[1], BOX[2]), (BOX[1], BOX[3]), (BOX[0], BOX[3])], color="muted",
              width=style.CONSTR)
    for m in range(0, 7):
        p = m * n                       # n.r = m: the crest m
        c.line(p, p + t, color="ink", width=style.VECTOR)
        q = (m + 0.25) * n
        c.line(q, q + t, color="muted", width=style.CTRL, dash="dashed")
    o = np.array([0.45, 0.35])
    c.point(o, "O", pos="below left")
    # P on the crest n.r = 4 (crest through 4 n), at a point inside the box
    P = 4 * n + 0.9 * t
    assert abs(float(P @ n) - 4) < 1e-12
    c.arrow(o, P, color="ink", width=style.VECTOR, label="\\mathbf{r}", pos="above left", at=0.55)
    c.point(P, "P", pos="above right")
    foot = o + float((P - o) @ n) * n
    c.helper(o, foot)
    c.helper(foot, P)
    c.right_angle(foot, o, P, s=5)
    # the wave vector
    k0 = 1.0 * n + 1.6 * t
    c.arrow(k0, k0 + 1.25 * n, color="accent", width=1.2, label="\\mathbf{k}", pos="above left")
    # one wavelength between crests 2 and 3
    a = 2 * n - 0.75 * t
    ph.dimension(c, a, a + n, "\\lambda", offset=0.0)
    assert abs(math.degrees(math.atan2(n[1], n[0])) - ANG) < 1e-9
