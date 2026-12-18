"""M1, Chapter 12, fig:launch-family. Orbits of a body launched sideways at r0 with the speed k v_c.

The launch point is at r0 = 1 above the centre and the velocity is horizontal, at right angles to the radius. With
L = m r0 k v_c the semi-latus rectum is p = k^2 r0, the eccentricity e = |k^2 - 1| and the semi-major axis
a = r0 / (2 - k^2) (the same formulas as the orbit specimen of the site and launch() of _m1_12.py). For k < 1 the
launch point is the apoapsis; for k > 1 it is the periapsis. k = sqrt 2 is the parabola of escape (dashed). The
program checks for each k that the conic passes through the launch point and that a(1 - e) or a(1 + e) is r0.
This is the static state of the moving figure `orbit` (the slider k from 0.5 to 1.5).
"""

import math

import numpy as np
from _m1_12 import conic, launch

from phb.figlib import WIDE, figure, style

KS = [0.7, 0.85, 1.0, 1.15, 1.25]
for k in KS:
    a, e = launch(k)
    p = k * k
    assert abs(p - a * (1 - e * e)) < 1e-12
    assert abs((a * (1 - e) if k >= 1 else a * (1 + e)) - 1) < 1e-12

ALT = ("Five orbits that all pass through one launch point above a central dot, where the velocity is horizontal. "
       "The slowest launch gives a small ellipse that dips close to the centre, the circular speed gives a circle, "
       "faster launches give larger ellipses that reach far below the centre, and a dashed open curve shows the "
       "parabola of escape at the square root of two times the circular speed.")


@figure("m1-12-launch-family", size=(WIDE, 3.3), alt=ALT)
def launch_family(c):
    c.view(-2.3, 2.3, -3.8, 1.35)
    for k in KS:
        a, e = launch(k)
        w = math.pi / 2 if k >= 1 else -math.pi / 2
        pts = conic(k * k, e, w=w) if e > 0 else conic(1.0, 0.0)
        pts = pts[(pts[:, 1] > -3.75) & (np.abs(pts[:, 0]) < 2.25)]
        c.path(pts, color="accent", width=style.CURVE if k == 1.0 else style.VECTOR)
    par = conic(2.0, 1.0, -2.0, 2.0, w=math.pi / 2)
    par = par[(par[:, 1] > -3.75) & (np.abs(par[:, 0]) < 2.25)]
    c.path(par, color="muted", width=style.VECTOR, dash="dashed")
    c.point((0, 0), r=2.8)
    c.label((0, 0), "GM", pos="right", size="footnotesize")
    c.segment((0, 0), (0, 1), color="muted", width=style.CONSTR, dash="dashed")
    c.label((0, 0.5), "r_0", pos="left", size="footnotesize")
    c.arrow((0, 1), (0.55, 1), width=style.CURVE, label=r"k v_c", pos="above")
    c.point((0, 1), r=2.0)
    for k in KS:
        a, e = launch(k)
        low = 1 - 2 * a if k < 1 else -a * (1 + e)
        c.label((0, low), f"k={k:g}", pos="above" if k > 1.2 or k < 0.8 else "below", size="scriptsize")
    c.label((-2.2, -0.35), r"k=\sqrt{2}", pos="below right", size="scriptsize", color="muted")
