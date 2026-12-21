"""F3, Chapter 7, fig:lsi-exr-dome. The dome of exr:lsi-dome, in cut.

A half sphere of radius R = 0.20 m stands on a flat base in a uniform field E0 = 150 N/C that points up. Unit normals
point out of the closed surface: up and out on the dome, down on the base. The flux out through the dome is pi R^2 E0
= 18.85 N m^2/C (asserted by a sum over the dome), the flux through the base is -18.85 N m^2/C, and the total is 0.
"""

import math

import numpy as np

from phb.figlib import HALF, figure, style

R, E0 = 0.20, 150.0
TH = np.linspace(0, math.pi / 2, 2001)
MID = (TH[1:] + TH[:-1]) / 2
DOME = float(np.sum(E0 * np.cos(MID) * 2 * math.pi * R * R * np.sin(MID) * np.diff(TH)))
assert round(DOME, 2) == round(math.pi * R * R * E0, 2) == 18.85

ALT = ("A half circle on a flat base, the cut of a dome, in a field of parallel arrows that point straight up. Short "
       "arrows of the unit normal point outward from the dome at three places, and one points down from the middle "
       "of the base. The radius R is marked.")


@figure("f3-07-exr-dome", size=(HALF, 2.0), alt=ALT)
def exr_dome(c):
    c.view(-1.6, 1.6, -0.6, 1.5)
    for x in np.arange(-1.4, 1.41, 0.4):
        c.path([(x, -0.55), (x, 1.4)], color="muted", width=style.CONSTR, arrow="->")
    t = np.linspace(0, math.pi, 121)
    c.path(np.stack([np.cos(t), np.sin(t)], axis=1), color="ink", width=style.CURVE)
    c.path([(-1, 0), (1, 0)], color="ink", width=style.CURVE)
    for a in (30, 90, 150):
        u = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
        c.path([u, 1.35 * u], color="accent", width=style.VECTOR, arrow="->")
    c.path([(0.3, 0), (0.3, -0.35)], color="accent", width=style.VECTOR, arrow="->")
    c.label((0.3, -0.35), r"\hat{\mathbf{n}}", pos="right", color="accent", gap=2, halo=True)
    c.path([(0, 0), (-math.cos(1.0), math.sin(1.0))], color="ink", width=style.CONSTR)
    c.label((-math.cos(1.0) / 2, math.sin(1.0) / 2), r"R", pos="above right", gap=1, halo=True)
    c.label((1.4, 1.4), r"\mathbf{E}", pos="right", gap=2)
