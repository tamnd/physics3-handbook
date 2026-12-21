"""F3, Chapter 7, fig:lsi-exr-panel. The solar panel of exr:lsi-panel, seen from the side.

Sunlight of 1000 W/m^2 (a model value) comes from the sun 50 degrees above the horizon. The panel of 1.6 m^2 leans at
30 degrees to the ground, toward the sun, so its normal makes 10 degrees with the light: the power that reaches it is
1575.7 W. Flat on the ground it gets 1225.7 W, and at the best tilt of 40 degrees 1600 W (all asserted).
"""

import math

import numpy as np

from phb.figlib import HALF, figure, style

S, AREA, SUN, TILT = 1000.0, 1.6, math.radians(50), math.radians(30)


def power(tilt):
    n = np.array([math.sin(tilt), math.cos(tilt)])
    return S * AREA * float(np.dot(n, (math.cos(SUN), math.sin(SUN))))


assert round(power(TILT), 1) == 1575.7 and round(power(0), 1) == 1225.7 and round(power(math.radians(40))) == 1600

ALT = ("A side view of a flat panel on the ground that leans up toward the left at 30 degrees. Parallel rays of "
       "sunlight come down from the upper right at 50 degrees above the horizon. An arrow at the middle of the panel "
       "shows its unit normal, which points up and to the right, close to the way back to the sun.")


@figure("f3-07-exr-panel", size=(HALF, 1.9), alt=ALT)
def exr_panel(c):
    c.view(0.6, 3.8, -0.3, 2.0)
    c.path([(0.6, 0), (3.8, 0)], color="ink", width=style.CURVE)
    p0 = np.array([2.6, 0.0])
    t = np.array([-math.cos(TILT), math.sin(TILT)])
    p1 = p0 + 1.4 * t
    c.path([p0, p1], color="ink", width=3 * style.CURVE)
    c.path([p1, (p1[0], 0)], color="muted", width=style.CONSTR)
    mid = (p0 + p1) / 2
    n = np.array([t[1], -t[0]])
    c.path([mid, mid + 0.6 * n], color="accent", width=style.VECTOR, arrow="->")
    c.label(mid + 0.6 * n, r"\hat{\mathbf{n}}", pos="above", color="accent", gap=2)
    d = np.array([math.cos(SUN), math.sin(SUN)])
    for k in (-0.5, 0.0, 0.5):
        q = mid + k * t + 0.15 * d
        c.path([q + 1.0 * d, q], color="muted", width=style.VECTOR, arrow="->")
    c.path([p0 + (-0.45, 0), p0 + 0.45 * t], color="muted", width=style.CONSTR)
    c.label(p0 + (-0.5, 0.1), r"30^\circ", pos="left", size="footnotesize", gap=2)
    c.text(mid + 1.15 * d - 0.5 * t, "sunlight", pos="right", size="footnotesize")
