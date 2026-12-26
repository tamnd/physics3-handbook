"""R1, Chapter 1, fig:gal-aberration and eq:gal-aberration. The aberration of starlight, drawn with tan(alpha) = 0.35
in place of 1e-4 so that the angle shows (the caption says so).

(a) Rain falls straight down (grey streaks) on a person who walks to the right at w. In the frame of the person the
drops move down at r and back at w, so they come slanting from in front at tan(alpha) = w / r, and the umbrella
tilts forward by alpha. The triangle of velocities: r down, w back, their sum along the slant.

(b) Light from a star overhead falls straight down at c, and the telescope moves to the right at v. The tube is drawn
when the light enters its top (grey) and when the light leaves its bottom (ink), a time T = h / c later; in that time
the tube moves v T = h tan(alpha), so the vertical ray runs down the axis of the moving tube. tan(alpha) = v / c.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TAN = 0.35
ALPHA = math.atan(TAN)
H = 1.8                        # the length of the tube, drawn
assert abs(math.degrees(ALPHA) - 19.29) < 0.01

ALT = ("Two drawings. (a) Rain falls straight down on a person who walks to the right. A small triangle of arrows "
       "shows the velocity of the rain relative to the person: straight down, plus backward, giving a slanted arrow "
       "that comes from the front. The umbrella tilts forward along that slant, by the angle alpha. (b) Light from "
       "a star overhead falls straight down. A telescope moves to the right with the speed v. It is drawn twice, "
       "in grey when the light enters its top and in black when the light leaves its bottom. The vertical ray runs "
       "down the middle of the moving tube, so the tube tilts forward by the angle alpha from the vertical, with "
       "tangent alpha equal to v over c.")


def tube(c, x_bottom, color):
    """The telescope as a tube of width 0.3 from (x_bottom, 0) tilted forward by alpha; gives back its axis."""
    u = np.array([math.sin(ALPHA), math.cos(ALPHA)])
    n = np.array([math.cos(ALPHA), -math.sin(ALPHA)])
    b = np.array([x_bottom, 0.0])
    t = b + H * u
    for s in (-0.15, 0.15):
        c.segment(b + s * n, t + s * n, color=color, width=ph.PART)
    c.segment(b - 0.15 * n, b + 0.15 * n, color=color, width=style.CTRL)
    return b, t


@figure("r1-01-aberration", size=(FULL, 2.6), panels=2, alt=ALT)
def aberration(a, b):
    # ------------------------------------------------------------------------------------- (a) rain
    a.segment((-1.1, 0), (1.8, 0), color="ink", width=ph.PART)
    # the person: legs, body, head, arm
    a.segment((0.2, 0), (0.3, 0.45), color="ink", width=1.2)
    a.segment((0.4, 0), (0.3, 0.45), color="ink", width=1.2)
    a.segment((0.3, 0.45), (0.3, 0.95), color="ink", width=1.2)
    a.circle((0.3, 1.05), 0.09, color="ink", width=1.2)
    # the arm, from the shoulder down to the elbow and up to the hand on the handle
    a.path([(0.3, 0.88), (0.37, 0.66), (0.42, 0.8)], color="ink", width=1.2)
    # the umbrella: the handle along the slant, tilted forward by alpha, and its canopy
    u = np.array([math.sin(ALPHA), math.cos(ALPHA)])
    n = np.array([math.cos(ALPHA), -math.sin(ALPHA)])
    hand = np.array([0.42, 0.8])
    top = hand + 0.75 * u
    a.segment(hand, top, color="ink", width=1.0)
    a.path([top - 0.5 * n - 0.12 * u, top - 0.25 * n + 0.02 * u, top, top + 0.25 * n + 0.02 * u,
            top + 0.5 * n - 0.12 * u], color="accent", width=1.6)
    # the rain: streaks that stop on the canopy, and none under it, so that no streak crosses the person
    canopy = [top - 0.5 * n - 0.12 * u, top - 0.25 * n + 0.02 * u, top, top + 0.25 * n + 0.02 * u,
              top + 0.5 * n - 0.12 * u]
    cx = [float(p[0]) for p in canopy]
    cy = [float(p[1]) for p in canopy]
    for x in (-0.9, -0.5, -0.1, 0.3, 0.7, 1.1, 1.5):
        for y0 in (1.2, 1.9):
            y1 = y0 - 0.35
            if cx[0] <= x <= cx[-1]:
                yc = float(np.interp(x, cx, cy)) + 0.05
                if y0 <= yc:
                    continue
                y1 = max(y1, yc)
            a.segment((x, y0), (x, y1), color="muted", width=style.CONSTR)
    a.arrow((0.0, -0.3), (0.6, -0.3), color="ink", width=style.VECTOR, label="w", pos="right")
    # the triangle of velocities of the rain relative to the person, at the right
    p0 = np.array([1.5, 1.45])
    a.arrow(p0, p0 + (0, -0.9), color="ink", width=style.VECTOR)
    a.label(p0 + (0, -0.45), "r", pos="right")
    a.arrow(p0 + (0, -0.9), p0 + (-0.9 * TAN, -0.9), color="ink", width=style.VECTOR)
    a.label(p0 + (-0.45 * TAN, -0.9), "w", pos="below")
    a.arrow(p0, p0 + (-0.9 * TAN, -0.9), color="accent", width=style.VECTOR)
    a.angle(p0, p0 + (-TAN, -1.0), p0 + (0, -1.0), label=r"\alpha", r=16)
    a.caption = "rain"
    # ------------------------------------------------------------------------------------- (b) starlight
    vt = H * math.cos(ALPHA) * TAN          # the distance the tube moves while the light falls through it
    x1 = 0.0
    x0 = x1 - vt
    tube(b, x0, "muted")
    bb, tt = tube(b, x1, "ink")
    xr = x1                                 # the ray falls down the line x = x1 from the top of the grey tube
    ytop = H * math.cos(ALPHA)
    assert abs((x0 + H * math.sin(ALPHA)) - xr) < 1e-12   # the top of the grey tube is above the bottom of the ink tube
    b.arrow((xr, ytop + 0.7), (xr, 0.05), color="accent", width=1.1)
    b.label((xr, ytop + 0.45), "c", pos="left", color="accent")
    b.point((xr, ytop + 0.85), color="accent", r=2.4)
    b.text((xr, ytop + 0.85), "star", pos="right", gap=4)
    b.segment(bb, bb + (0, 1.0), color="muted", width=style.CONSTR, dash="dashed")
    b.angle(bb, tt, bb + (0, 1.0), label=r"\alpha", r=26)
    b.arrow((0.9, 0.4), (1.5, 0.4), color="ink", width=style.VECTOR, label="v", pos="right")
    b.caption = "starlight"
