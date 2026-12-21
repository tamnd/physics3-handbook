"""A1, Chapter 1, fig:sky-pole-latitude. A section of the Earth through the poles and the observer O at the
latitude phi: the plumb line at O, the horizon at right angles to it, and the line from O toward the celestial pole,
parallel to the axis of the Earth. The angle of that line above the horizon is phi (eq:sky-pole-altitude).

The drawing takes phi = 35 degrees and is not to scale: the pole of the sky is at a distance so large that a line
parallel to the axis points at it.
"""

import math

import numpy as np

import _a1_01 as k
from phb.figlib import WIDE, figure

PHI = 35.0
f = math.radians(PHI)
O = np.array([math.cos(f), math.sin(f)])           # the observer, on a circle of radius 1
up = O.copy()                                      # the plumb line points away from the centre
t = np.array([-math.sin(f), math.cos(f)])          # the horizon at O, toward the north
ax = np.array([0.0, 1.0])                          # the axis of the Earth


def ang(u, v):
    return math.degrees(math.acos(float(np.clip(u @ v, -1, 1))))


# the pole of the sky is phi above the horizon, and 90 - phi from the plumb line
assert abs(ang(t, ax) - PHI) < 1e-9 and abs(ang(up, ax) - (90 - PHI)) < 1e-9 and abs(up @ t) < 1e-12

ALT = ("A circle is the Earth cut through its poles, with the axis of the Earth vertical and the equator "
       "horizontal. The observer O is on the circle at the latitude phi, the angle at the centre between the "
       "equator and O. The plumb line at O points away from the centre, and the horizon at O is a thick line at "
       "right angles to it. From O an arrow goes straight up, parallel to the axis, toward the north celestial "
       "pole. It makes the angle 90 degrees minus phi with the plumb line and the angle phi with the horizon. The "
       "drawing is not to scale.")


@figure("a1-01-pole-latitude", size=(WIDE, 2.9), alt=ALT)
def pole_latitude(c):
    C = np.zeros(2)
    c.circle(C, 1.0, color="ink", width=0.8, fill="white")
    # the axis and the equator of the Earth
    c.segment((0, -1.3), (0, 1.3), color="ink", width=0.5, dash="dashed")
    c.segment((-1.0, 0), (1.0, 0), color="muted", width=0.4)
    c.point((0, 1), r=1.4)
    c.point((0, -1), r=1.4)
    c.text((0, 1.3), "axis of the Earth", pos="above", gap=1.5)
    c.text((0, 1), "North Pole", pos="above left", gap=2)
    c.text((0, -1), "South Pole", pos="below left", gap=2)
    c.text((-0.5, 0), "equator", pos="above", gap=1.5, color="muted")
    # the latitude at the centre
    c.segment(C, O, color="muted", width=0.4)
    c.angle(C, (1, 0), O, r=16)
    c.label(0.3 * np.array([math.cos(f / 2), math.sin(f / 2)]), r"\phi", pos="center")
    # the plumb line, the horizon and the line to the pole
    c.segment(O, O + 0.95 * up, color="ink", width=0.5, dash="dashed")
    c.text(O + 0.95 * up, "zenith", pos="above right", gap=1.5)
    h0, h1 = O - 0.75 * t, O + 0.6 * t
    c.path([h0, h1], color="ink", width=k.HORIZON)
    c.right_angle(O, O + up, O - t)
    c.arrow(O, O + 1.05 * ax, color="accent", width=1.2)
    c.text(O + 1.05 * ax, "to the north celestial pole", pos="above", gap=1.5, color="accent")
    c.angle(O, O + ax, O + t, r=22)
    c.label(O + 0.5 * np.array([math.cos(f / 2 + math.pi / 2), math.sin(f / 2 + math.pi / 2)]), r"\phi",
            pos="center")
    c.angle(O, O + up, O + ax, r=34, color="muted")
    a = math.radians((PHI + 90) / 2)
    c.label(O + 0.66 * np.array([math.cos(a), math.sin(a)]), r"90^\circ - \phi", pos="center", halo=True)
    c.point(O, r=1.8)
    c.label(O, "O", pos="below", gap=4, halo=True)
    c.text(h0, "horizon", pos="right", gap=2)
    c.text(O + 0.6 * up, "plumb line", pos="right", gap=3)
    k.not_to_scale(c, (1.7, -1.1))
