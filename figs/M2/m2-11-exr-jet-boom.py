"""M2, Chapter 11, exercise exr:wsp-sonic-boom. A jet flies level at the height h = 2.0 km at Mach 1.5 (v_src = 1.5 v).
The Mach cone trails behind it at the angle theta_M with sin(theta_M) = 1/1.5, so 41.8 degrees. The cone meets an
observer O on the ground when the jet has passed the point above O by x = h/tan(theta_M) = 2236 m. Drawn to scale."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A jet flies to the right at the height h above flat ground. A straight line, one edge of the Mach cone, "
       "runs from the jet down and back to an observer O on the ground. The angle theta M between the flight path "
       "and this line is marked at the jet. The horizontal distance x from the point above O to the jet is marked.")


@figure("m2-11-exr-jet-boom", size=(FULL, 2.0), alt=ALT)
def jet(c):
    h = 2.0
    th = math.asin(1 / 1.5)
    x = h / math.tan(th)
    assert abs(x - 2.236) < 1e-3
    O = np.array([0.0, 0.0])
    J = np.array([x, h])
    ph.ground(c, -1.2, x + 1.4, 0.0)
    c.path([(-1.2, h), (x + 1.2, h)], color="muted", width=style.CONSTR, dash="dashed")
    c.path([J, O + (O - J) * 0.25], color="accent", width=style.CURVE)
    ph.particle(c, J, None, color="accent")
    c.arrow(J, J + (0.9, 0), color="accent", width=1.2, label="\\text{Mach }1.5", pos="above")
    ph.particle(c, O, "O", pos="below")
    c.helper(O, (0, h))
    ph.dimension(c, (0, h), J, "x", offset=0.35)
    c.label((0, h / 2), "h", pos="left")
    c.angle(J, (-1, h), O, r=26, label="\\theta_\\mathrm{M}")
