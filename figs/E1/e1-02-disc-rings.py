"""E1, Chapter 2, fig:efl-disc-rings. A disc of radius R and charge density sigma, seen at a slant, cut into thin
rings. The ring of radius s and width ds has the charge dq = sigma 2 pi s ds; it gives the axial field of a ring at
P, at the distance z on the axis."""

import math

import numpy as np

from phb.figlib import WIDE, figure, tint

ALT = ("A disc seen at a slant, as an ellipse, with its axis drawn horizontally through its centre and a point P on "
       "the axis at a distance z. A thin ring of the disc, of radius s and width ds, is shaded. Dotted lines join the "
       "ring to P, and at P an arrow dE_z points along the axis, away from the disc.")

R, Z, S, DS = 1.6, 3.0, 1.0, 0.18
SL = 0.3     # the slant: the width of the ellipse over its height


def ellipse(r):
    t = np.linspace(0, 2 * math.pi, 200)
    return np.stack([SL * r * np.cos(t), r * np.sin(t)], axis=1)


@figure("e1-02-disc-rings", size=(WIDE, 2.4), alt=ALT)
def disc(c):
    c.view(-1.2, 5.6, -2.1, 2.1)
    c.path(ellipse(R), color="ink", width=0.8, closed=True, fill=tint("accent", 0.9), layer=1)
    outer, inner = ellipse(S + DS / 2), ellipse(S - DS / 2)
    c.path(np.vstack([outer, inner[::-1]]), color=None, closed=True, fill=tint("accent", 0.45), layer=1)
    c.path(outer, color="accent", width=0.6, closed=True)
    c.path(inner, color="accent", width=0.6, closed=True)
    c.path([(-0.9, 0), (5.2, 0)], color="muted", width=0.5, arrow="->")
    c.label((5.2, 0), "z", pos="right", gap=2)
    p = np.array([Z, 0.0])
    c.point(p, label="P", pos="below right")
    c.arrow(p, p + np.array([1.1, 0.0]), label=r"\mathrm{d}E_z", pos="above")
    c.segment((0, 0), (0, S), color="ink", width=0.5)
    c.label((0, S / 2), "s", pos="left", gap=3)
    c.segment((0, S + DS / 2), (-0.5, 1.75), color="muted", width=0.4)
    c.label((-0.5, 1.75), r"\mathrm{d}s", pos="left", gap=2)
    c.segment((0, -R), (0.0, 0.0), color="muted", width=0.4, dash="dashed")
    c.label((0, -(S + R) / 2), "R", pos="right", gap=3)
    for y in (S, -S):
        c.segment((0, y), p, color="muted", width=0.4, dash="dotted")
    c.brace((Z, -0.1), (0.05, -0.1), label="z")
