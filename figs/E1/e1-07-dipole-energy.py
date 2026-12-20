"""E1, Chapter 7, fig:mag-dipole-energy. The energy and the torque of a magnetic dipole against its angle to B.

U = -m B cos(theta) and the torque along the turn is tau = -m B sin(theta), positive when it turns the moment to a
larger theta. Both are in units of m B, for theta from 0 to 2 pi. The energy is lowest at theta = 0, where the torque
is zero and turns the moment back (stable), and highest at theta = pi, where the torque is zero but turns the moment
away (unstable). The torque is minus the slope of the energy: tau = -dU/dtheta.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

th = np.linspace(0, 2 * math.pi, 4001)
U = -np.cos(th)
TAU = -np.sin(th)
assert np.allclose(TAU, -np.gradient(U, th, edge_order=2), atol=1e-4)
assert abs(th[np.argmin(U[:2000])]) < 1e-9 and abs(th[np.argmax(U)] - math.pi) < 1e-3

ALT = ("A graph against the angle theta between the moment and the field, from 0 to 2 pi. A solid curve, the energy "
       "U in units of m B, starts at minus 1 at theta 0, rises to plus 1 at pi and falls back to minus 1 at 2 pi. A "
       "dashed curve, the torque in units of m B, starts at 0, falls to minus 1 at pi over 2, goes through 0 at pi, "
       "rises to plus 1 at 3 pi over 2 and comes back to 0. A filled dot at theta 0 is marked stable and an open dot "
       "at pi is marked unstable.")


@figure("e1-07-dipole-energy", size=(WIDE * 0.7, 2.4), alt=ALT)
def dipole_energy(c):
    f = ph.Frame(c, (0, 2 * math.pi), (-1.45, 1.45), box=(0, 0, 4.2, 2.3))
    f.axes(r"\theta", None, xticks=[0, math.pi / 2, math.pi, 3 * math.pi / 2, 2 * math.pi], yticks=[-1, 0, 1],
           xticklabels=["0", r"\pi/2", r"\pi", r"3\pi/2", r"2\pi"], grid=True)
    f.curve(lambda x: 0.0, color="ink", width=style.AXIS)
    f.curve(lambda x: -math.sin(x), color="muted", dash="dashed")
    f.curve(lambda x: -math.cos(x), color="accent")
    c.label(f(1.0, 0.45), r"U/mB", pos="center", size="footnotesize", color="accent")
    c.label(f(4.2, -0.55), r"\tau/mB", pos="center", size="footnotesize", color="muted")
    c.point(f(0, -1), r=2.0, color="ink")
    c.point(f(math.pi, 1), r=2.0, color="ink", hollow=True)
    c.text(f(0, -1.0), "stable", pos="below right", size="footnotesize")
    c.text(f(math.pi, 1.0), "unstable", pos="above", size="footnotesize")
