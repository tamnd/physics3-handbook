"""M1, front matter, fig:m1-newtons-cannon. Newton's cannon: a stone thrown level from a high mountain, at five speeds.

The program integrates the motion under the inverse-square law, with GM = 1 and the radius of the planet 1, by the
fourth-order Runge-Kutta method. The launch is level, at the height R0 above the centre, at the speed k times the speed
of a circular orbit at that height. A path stops when it meets the ground. The checks: the path with k = 1 keeps its
distance from the centre to 1 part in 10^6, and the closed ellipse comes back to its start after one period.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, tint

R0 = 1.3                      # the top of the mountain, drawn far too high, as Newton drew it
KS = [0.45, 0.65, 0.85, 1.0, 1.12]


def rk4(k, dt=1e-3, turns=1.0):
    """The path for the speed k times the circular speed; it stops at the ground or after `turns` periods."""
    v = k / math.sqrt(R0)
    s = np.array([0.0, R0, v, 0.0])
    a_ = 1.0 / (2.0 / R0 - v * v)                 # the semi-major axis from the vis-viva equation
    period = 2 * math.pi * a_ ** 1.5

    def f(s):
        r3 = (s[0] ** 2 + s[1] ** 2) ** 1.5
        return np.array([s[2], s[3], -s[0] / r3, -s[1] / r3])

    pts, t = [s[:2].copy()], 0.0
    while t < turns * period:
        k1 = f(s)
        k2 = f(s + dt / 2 * k1)
        k3 = f(s + dt / 2 * k2)
        k4 = f(s + dt * k3)
        s = s + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        t += dt
        if math.hypot(s[0], s[1]) < 1.0:
            break
        pts.append(s[:2].copy())
    return np.array(pts), s


circle, _ = rk4(1.0)
assert np.max(np.abs(np.hypot(circle[:, 0], circle[:, 1]) - R0)) < 1e-6
ellipse, end = rk4(1.12)
assert math.hypot(end[0], end[1] - R0) < 5e-3

ALT = ("A round planet with a tall mountain on top. Five paths start level from the top of the mountain and go to "
       "the right. The three slower paths curve down and hit the ground further and further around the planet. "
       "The fourth path is a circle around the planet. The fifth is an ellipse that goes out beyond the circle "
       "and comes back to the mountain.")


@figure("m1-00-newtons-cannon", size=(FULL, 3.5), alt=ALT)
def cannon(c):
    c.circle((0, 0), 1.0, color="ink", width=0.6, fill=tint("muted", 0.82))
    c.polygon([(-0.12, 0.993), (0.0, R0), (0.12, 0.993)], fill=tint("muted", 0.55), color="ink", width=0.5)
    c.text((0, 0), "the Earth", color="ink")
    for k in KS:
        pts, _ = rk4(k)
        pts = np.vstack([pts[::40], pts[-1:]])      # one point in 40 is enough for the drawing
        if k == 1.0:
            c.curve(pts, color="accent", width=1.1)
        elif k > 1.0:
            c.curve(pts, color="ink", width=0.7, dash="dashed")
        else:
            c.curve(pts, color="ink", width=0.7)
            c.point(pts[-1], color="ink")
    c.label((0.0, R0 + 0.04), r"\mathbf{v}", pos="above left")
    c.arrow((0.0, R0), (0.35, R0), width=0.8)
    near = lambda pts, q: pts[np.argmin(np.hypot(pts[:, 0] - q[0], pts[:, 1] - q[1]))]
    for words, at, pts, side, colour in (
            ("slow: the stone falls back", (1.9, 1.25), rk4(0.65)[0], "right", "ink"),
            ("the circular speed: an orbit", (-2.0, 1.0), circle, "left", "accent"),
            ("faster: an ellipse", (-2.0, -1.4), ellipse, "left", "ink")):
        c.text(at, words, pos=side, color=colour)
        q = near(pts, at)
        c.segment((at[0] + (-0.03 if side == "right" else 0.03), at[1]), q, color="muted", width=0.4)
    c.view(-3.7, 3.7, -2.3, 1.55)
