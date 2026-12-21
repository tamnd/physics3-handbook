"""E1, Chapter 7, fig:mag-helix. A helix round a field line.

B along +x, drawn to the right. A positive charge with v_perp and v_par: its angular velocity is -qB/m x, so seen
from the tip of B it turns with the clock. Drawn: radius r = 0.55, pitch d = 1.1, two and a half turns. The velocity
at one point on the near side splits into v_par along B and v_perp along the circle.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style

R, D, TURNS = 0.55, 1.1, 2.5


def at(t):
    """The point of the helix at the angle t: x = d t / 2 pi along B, and (y, z) = r (cos t, -sin t), so that the
    angle in the (y, z) plane falls with time and the charge turns with the clock seen from +x."""
    return np.array([D * t / (2 * math.pi), R * math.cos(t), -R * math.sin(t)])


T = np.linspace(0, TURNS * 2 * math.pi, 600)
PTS = np.array([at(t) for t in T])
# turning with the clock seen from +x (x = y cross z): z falls first while y = r
assert PTS[1, 2] < 0
# the force q v x B (q > 0, B = +x) at t = 0 points to the axis, -y
_v0 = (at(1e-6) - at(0)) / 1e-6
assert np.cross(_v0, [1.0, 0, 0])[1] < 0

ALT = ("A drawing in space. A field B points to the right along a horizontal axis. A charge moves on a helix round "
       "the axis. At one point its velocity is split into a part along B, v parallel, and a part round the circle, v "
       "perpendicular. The radius of the helix is r and the distance along B between two turns is the pitch d.")


@figure("e1-07-helix", size=(FULL * 0.8, 2.4), view=(-55, 0), alt=ALT)
def helix(c):
    xe = D * TURNS + 0.55
    c.segment3((-0.35, 0, 0), (xe, 0, 0), color="accent", width=style.VECTOR, arrow=True)
    c.label((xe, 0, 0), r"\mathbf{B}", pos="right", color="accent")
    # the near half of each turn (y < 0, toward the eye) solid, the far half (y > 0) grey and dashed
    bounds = [0.0] + [math.pi / 2 + k * math.pi for k in range(int(TURNS * 2) + 1)] + [TURNS * 2 * math.pi]
    bounds = sorted(set(min(b, TURNS * 2 * math.pi) for b in bounds))
    for t0, t1 in zip(bounds, bounds[1:]):
        ts = np.linspace(t0, t1, 120)
        far = math.cos((t0 + t1) / 2) > 0
        c.curve(np.array([at(t) for t in ts]), color="muted" if far else "ink",
                width=style.CTRL if far else style.CURVE, dash="dashed" if far else "solid")
    # the radius at the first top of the helix, t = 3 pi / 2
    xr = 0.75 * D
    c.segment3((xr, 0, 0), (xr, 0, R), color="muted", width=style.CTRL, dash="dashed")
    c.label((xr, 0, R / 2), "r", pos="left")
    # the velocity on the near side, t = 3 pi: v_perp points up (+z), v_par along B (+x)
    t = 3 * math.pi
    p = at(t)
    vperp = np.array([0.0, 0.0, 0.75])
    vpar = np.array([0.75 * D / (2 * math.pi * R), 0.0, 0.0])
    c.segment3(p, p + vperp, color="ink", width=style.VECTOR, arrow=True)
    c.segment3(p, p + vpar, color="ink", width=style.VECTOR, arrow=True)
    c.segment3(p, p + vperp + vpar, color="ink", width=1.1, arrow=True)
    c.label(p + vperp, r"\mathbf{v}_\perp", pos="left")
    c.label(p + vpar, r"\mathbf{v}_\parallel", pos="below right")
    c.label(p + vperp + vpar, r"\mathbf{v}", pos="right")
    c.point(p, r=2.4, color="accent")
    # the pitch below the helix, between two lowest points, t = pi / 2 and t = 5 pi / 2
    z = -R - 0.3
    x0, x1 = 0.25 * D, 1.25 * D
    for x in (x0, x1):
        c.segment3((x, 0, -R), (x, 0, z - 0.08), color="muted", width=style.CONSTR)
    c.segment3((x0, 0, z), (x1, 0, z), color="muted", width=style.CONSTR, arrow=True)
    c.segment3((x1, 0, z), (x0, 0, z), color="muted", width=style.CONSTR, arrow=True)
    c.label(((x0 + x1) / 2, 0, z), "d", pos="below")
