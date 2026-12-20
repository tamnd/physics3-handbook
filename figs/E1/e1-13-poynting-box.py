"""E1, Chapter 13, fig:emw-poynting-box. Poynting's theorem for a region V.

A closed region V with its surface. Arrows S cross the surface outward in a few places (and inward in one). Inside,
a resistor-like piece of matter with the current density J and the field E: the work J.E per volume. The label
u dV inside stands for the field energy in the region.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from _e1_13 import S_COLOR, S_WIDTH

T = np.linspace(0, 2 * math.pi, 241)
R = 1.0 + 0.12 * np.cos(3 * T) + 0.06 * np.sin(2 * T)
BX, BY = 1.6 * R * np.cos(T), 1.05 * R * np.sin(T)


def rim(t):
    """The point of the surface at the angle t and its outward normal."""
    i = int(round(t / (2 * math.pi) * 240)) % 240
    p = np.array([BX[i], BY[i]])
    d = np.array([BX[i + 1] - BX[i - 1], BY[i + 1] - BY[i - 1]])
    n = np.array([d[1], -d[0]]) / np.hypot(*d)
    return p, n


ALT = ("A closed curved outline marks a region V. Arrows S cross the outline outward at several places and inward "
       "at one. Inside, a short grey bar carries an arrow J for the current density and an arrow E beside it. The "
       "inside is labelled with the energy integral of u d V.")


@figure("e1-13-poynting-box", size=(FULL * 0.75, 2.2), aspect="equal", alt=ALT)
def poynting_box(c):
    c.view(-2.6, 2.6, -1.65, 1.6)
    pts = np.stack([BX, BY], axis=1)
    c.region(pts, color="muted", k=0.93, edge="ink")
    c.label((1.25, 0.95), "\\partial V", pos="above right")
    for deg, sign in ((20, 1), (100, 1), (160, -1), (230, 1), (310, 1)):
        p, n = rim(math.radians(deg))
        if sign > 0:
            c.arrow(p - 0.15 * n, p + 0.5 * n, color=S_COLOR, width=S_WIDTH)
        else:
            c.arrow(p + 0.55 * n, p - 0.1 * n, color=S_COLOR, width=S_WIDTH)
    p, n = rim(math.radians(20))
    c.label(p + 0.5 * n, "\\mathbf{S}", pos="right", color=S_COLOR)
    c.rounded_rect(-0.7, -0.45, 0.7, -0.2, 0.08, color="muted", width=style.CTRL, fill="light")
    c.arrow((-0.55, -0.6), (0.55, -0.6), color="series2", width=style.VECTOR, label="\\mathbf{J}", pos="right")
    c.arrow((-0.55, -0.05), (0.55, -0.05), color="ink", width=style.VECTOR, label="\\mathbf{E}", pos="right")
    c.label((-0.2, 0.5), "\\int_V u\\,\\mathrm{d}V", pos="center")
    c.label((-1.1, -0.3), "V", pos="center")
