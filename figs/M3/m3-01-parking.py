"""M3, Chapter 1, fig:cns-parking. Parallel parking, seen from above, in metres. The middle of the rear axle backs on
an arc of radius RHO while the car turns by ALPHA, then on an arc of the same radius turned the other way. Each step
of the path obeys @eq:cns-no-sideslip: the axle moves along the heading. The car ends parallel to where it began,
2 RHO sin ALPHA farther back and 2 RHO (1 - cos ALPHA) nearer the kerb. The angle here is larger than in
exr:cns-parking, so that the step sideways is a car width."""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

RHO, ALPHA = 5.0, math.radians(40)
BACK, FRONT, HALF = 0.9, 3.5, 0.9         # the car about its rear axle: rear overhang, length ahead, half width
END = np.array([0.0, 1.0])                # the rear axle at the end
START = END + np.array([2 * RHO * math.sin(ALPHA), 2 * RHO * (1 - math.cos(ALPHA))])


def drive():
    """The path of the rear axle, integrated step by step from the start: backward along the heading psi, which
    grows by ALPHA on the first arc and falls back on the second."""
    n = 400
    ds = RHO * ALPHA / n
    p, psi = START.copy(), 0.0
    pts, mid = [p.copy()], None
    for k in range(2 * n):
        sign = 1.0 if k < n else -1.0
        p = p - ds * np.array([math.cos(psi + sign * ds / RHO / 2), math.sin(psi + sign * ds / RHO / 2)])
        psi += sign * ds / RHO
        pts.append(p.copy())
        if k == n - 1:
            mid = (p.copy(), psi)
    return np.array(pts), mid, psi


PATH, MID, PSI_END = drive()
assert np.linalg.norm(PATH[-1] - END) < 1e-3 and abs(PSI_END) < 1e-9

ALT = ("A kerb along the bottom, with two parked cars and a gap between them. A car starts beside the front "
       "parked car, drawn dashed. A curved path of its rear axle runs backward and toward the kerb in an S shape. "
       "A dashed outline halfway shows the car turned at an angle. At the end the car is in the gap, parallel to "
       "the kerb, drawn solid.")


def car(c, p, psi, **kw):
    u = np.array([math.cos(psi), math.sin(psi)])
    n = np.array([-u[1], u[0]])
    corners = [p - BACK * u - HALF * n, p + FRONT * u - HALF * n, p + FRONT * u + HALF * n, p - BACK * u + HALF * n]
    c.path(corners, closed=True, **kw)
    c.segment(p - 0.75 * HALF * n, p + 0.75 * HALF * n, color=kw.get("color") or "ink", width=style.CTRL)


@figure("m3-01-parking", size=(FULL, 1.9), alt=ALT)
def parking(c):
    c.view(-6.7, 10.4, -0.45, 5.5)
    ph.ground(c, -6.6, 10.3, 0.0)
    for x in (-5.5, 5.7):
        car(c, np.array([x, 1.0]), 0.0, color="muted", width=ph.PART, fill=tint("muted", 0.8))
    car(c, START, 0.0, color="ink", width=style.CTRL, dash="dashed")
    car(c, MID[0], MID[1], color="ink", width=style.CTRL, dash="dashed")
    car(c, END, 0.0, color="ink", width=ph.PART, fill=tint("accent", 0.8))
    c.path(PATH, color="accent", width=style.CURVE)
    k = len(PATH) // 4
    c.arrow(PATH[k], PATH[k + 8], color="accent", width=style.CURVE)
    c.text(START + np.array([FRONT, HALF]), "start", pos="above left", gap=2)
    c.text(END + np.array([-BACK, HALF]), "end", pos="above right", gap=2)
