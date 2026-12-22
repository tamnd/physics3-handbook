"""A1, Chapter 6, fig:dst-velocity-triangle. The velocity of a star seen from the Sun, not to scale: the space velocity
v splits into the radial velocity v_r along the line of sight and the tangential velocity v_t across it, at right
angles, so v^2 = v_r^2 + v_t^2 (eq:dst-space-velocity). In a year the star moves across the sky by the angle mu, and
the tangential velocity is d mu (eq:dst-tangential).

The velocities drawn are those of a star that moves away, with v_r = 3 and v_t = 4 in units of the drawing, so the
angle theta of v from the line of sight is 53 degrees.
"""

import math

import numpy as np

import _a1_01 as k1
import _a1_06 as k
from phb.figlib import WIDE, figure

S = np.array([0.0, 0.0])
STAR = np.array([4.6, 0.9])
U = (STAR - S) / np.linalg.norm(STAR - S)
N = np.array([-U[1], U[0]])
VR, VT = 0.9, 1.2
assert round(math.degrees(math.atan2(VT, VR))) == 53

ALT = ("A drawing, not to scale. The Sun is at the lower left, and a long line of sight runs from it up to the right to "
       "a star at the distance d. From the star, an arrow v_r points straight on along the line of sight, an arrow "
       "v_t points across it at a right angle, and the arrow v, the space velocity, joins the start of the two to the "
       "corner opposite, the long side of a right triangle. The angle theta lies between v and the line of sight. A "
       "small angle mu at the Sun spans the step of the star across the sky in one year.")


@figure("a1-06-velocity-triangle", size=(WIDE, 2.0), alt=ALT)
def velocity_triangle(c):
    k1.sun(c, S, r=0.16, ray=0.1)
    c.text(S, "Sun", pos="below", gap=10)
    end = STAR + 1.25 * U
    c.path([S, end], color="muted", width=0.6, dash="dashed")
    c.text(end, "line of sight", pos="right", gap=3, color="mutedtext")
    c.point(STAR, color="ink", r=2.4)
    c.text(STAR, "star", pos="below right", gap=4)
    pr, pt = STAR + VR * U, STAR + VT * N
    c.arrow(STAR, pr, color="ink", width=1.0, label=r"v_\mathrm{r}", pos="below right")
    c.arrow(STAR, pt, color="ink", width=1.0, label=r"v_\mathrm{t}", pos="left")
    c.arrow(STAR, pr + VT * N, color="accent", width=1.4, label="v", pos="above")
    c.path([pt, pr + VT * N, pr], color="muted", width=0.5, dash="dotted")
    c.right_angle(STAR, pr, pt)
    c.angle(STAR, pr, pr + VT * N, label=r"\theta", r=16)
    # the step of the star across the sky in a year, and the angle mu at the Sun
    q = STAR + 0.55 * N
    c.path([S, q], color="muted", width=0.5)
    c.angle(S, STAR, q, label=r"\mu", r=60)
    mid = (S + STAR) / 2
    c.label(mid, "d", pos="below right", gap=3)
    k.not_to_scale(c, (1.6, -0.75))
