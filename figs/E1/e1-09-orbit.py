"""E1, Chapter 9, fig:mmt-orbit. An electron on a circular orbit of radius r round a nucleus, seen from above at a
slant (the circle drawn as an ellipse). The electron goes round counterclockwise seen from above, so its angular
momentum L points up. Its charge is negative, so the current I goes the other way round and the magnetic moment m
points down: m = -(e/2m_e) L."""

import math

import numpy as np
from _e1_09 import ellipse_pts

from phb.figlib import HALF, figure, style

RX, RY = 2.0, 0.62

ALT = ("A circular orbit seen at a slant, with the nucleus at its centre. The electron moves counterclockwise seen "
       "from above, with its velocity v along the orbit. The current I, drawn on the far side of the orbit, goes the "
       "other way. The angular momentum L points up from the nucleus and the magnetic moment m points down.")


def at(t):
    return np.array([RX * math.cos(t), RY * math.sin(t)])


def tangent(t):
    d = np.array([-RX * math.sin(t), RY * math.cos(t)])
    return d / np.hypot(*d)


@figure("e1-09-orbit", size=(HALF + 0.6, 2.5), alt=ALT)
def orbit(c):
    c.view(-2.6, 2.9, -1.75, 1.85)
    back = ellipse_pts(0, 0, RX, RY, 0, math.pi)
    front = ellipse_pts(0, 0, RX, RY, math.pi, 2 * math.pi)
    c.path(back, color="ink", width=style.VECTOR)
    c.path(front, color="ink", width=style.VECTOR)
    # L up (ink), m down (accent), from the nucleus
    c.arrow((0, 0.12), (0, 1.55), color="ink", width=style.VECTOR)
    c.label((0, 1.45), r"\mathbf{L}", pos="right")
    c.arrow((0, -0.12), (0, -1.45), color="accent", width=style.CURVE)
    c.label((0, -1.35), r"\mathbf{m}", pos="right", color="accent")
    c.circle((0, 0), 0.12, color="accent", fill="accent", width=style.CTRL, layer=3)
    c.label((0, 0), "+", pos="center", color="white", gap=0)
    # the electron and its velocity
    te = -math.radians(55)
    pe = at(te)
    c.segment((0, 0), pe, color="muted", width=style.CTRL, dash="dashed")
    c.label(0.5 * pe, "r", pos="above right")
    c.circle(pe, 0.12, color="ink", fill="white", width=style.CTRL, layer=3)
    c.label(pe, "-", pos="center", gap=0)
    c.arrow(pe + 0.16 * tangent(te), pe + 0.95 * tangent(te), color="ink", width=style.VECTOR)
    c.label(pe + 0.95 * tangent(te), r"\mathbf{v}", pos="right")
    # the current on the far side, against the motion
    ti = math.radians(125)
    pi_ = at(ti)
    d = -tangent(ti)
    c.arrow(pi_ - 0.15 * d, pi_ + 0.15 * d, color="accent", width=style.CURVE)
    c.label(pi_, "I", pos="above", color="accent")
    c.text((-RX - 0.1, -0.05), "orbit", pos="left", color="mutedtext")
