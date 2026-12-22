"""F3, Chapter 9, fig:crv-unit-vectors. The local unit vectors of cylindrical and spherical coordinates at a point.

(a) The point P with s = 1.2, phi = 130 degrees and z = 0.9: the dashed circle of radius s at the height z, the dotted
drop to the foot in the xy plane, the dashed segment s from the origin to the foot and the arc of phi; s-hat (accent),
phi-hat and z-hat of length 0.55 at P. (b) The point P with r = 1.5, theta = 50 degrees and phi = 130 degrees: the
dashed segment r from the origin, the arc of theta from the z axis, the dotted meridian and circle of latitude
through P; r-hat (accent), theta-hat and phi-hat of eq:crv-spherical-unit, of length 0.55. The three vectors of each
set are at right angles (asserted), and the phi-hat of (a) and (b) are the same vector (asserted).
"""

import math

import numpy as np
from _f3_09 import sph, sph_units

from phb.figlib import FULL, figure, style

S, PH, Z = 1.2, 130.0, 0.9
R, TH = 1.5, 50.0
U = 0.55
p = math.radians(PH)
CYL = (np.array([math.cos(p), math.sin(p), 0.0]), np.array([-math.sin(p), math.cos(p), 0.0]), np.array([0, 0, 1.0]))
SPH = sph_units(TH, PH)
for e in (CYL, SPH):
    m = np.array(e)
    assert np.allclose(m @ m.T, np.eye(3))
assert np.allclose(CYL[1], SPH[2])

ALT = ("Two drawings of axes x, y and z in space with a point P. (a) P sits on a dashed circle round the z axis, "
       "at the height z above the xy plane; a dotted line drops from P to the plane, and a dashed segment s joins "
       "the origin to that foot, at the angle phi from the x axis. At P three arrows: s hat straight away from the "
       "z axis, phi hat along the circle, and z hat up. (b) A dashed segment r joins the origin to P at the angle "
       "theta from the z axis. Dotted curves through P show its meridian and its circle of latitude. At P three "
       "arrows: r hat straight away from the origin, theta hat down along the meridian, and phi hat along the "
       "circle of latitude, the same as the phi hat of (a).")


def axes(c):
    c.axes3(length=(1.7, 1.9, 1.9), labels=("x", "y", "z"), color="muted")


def arc_xy(c, r, a1):
    c.path([(r * math.cos(t), r * math.sin(t), 0.0) for t in np.linspace(0, math.radians(a1), 30)],
           color="ink", width=style.CTRL)
    m = math.radians(a1 / 2)
    c.label((r * math.cos(m), r * math.sin(m), 0.0), "\\varphi", pos="below", gap=1.5)


@figure("f3-09-unit-vectors", size=(FULL, 2.6), panels=2, view=(20, 25), alt=ALT)
def unit_vectors(a, b):
    axes(a)
    P = np.array([S * math.cos(p), S * math.sin(p), Z])
    foot = np.array([P[0], P[1], 0.0])
    a.path([(S * math.cos(t), S * math.sin(t), Z) for t in np.linspace(0, 2 * math.pi, 121)], color="muted",
           width=style.CONSTR, dash="dashed")
    a.segment3(P, foot, color="muted", width=style.CONSTR, dash="dotted")
    a.segment3((0, 0, 0), foot, color="muted", width=style.CONSTR, dash="dashed")
    a.label(foot / 2, "s", pos="below right", gap=1.5)
    arc_xy(a, 0.45, PH)
    a.point(P, r=1.5)
    a.label(P, "P", pos="below left", gap=2)
    for e, name, color, pos in zip(CYL, ("\\hat{\\mathbf{s}}", "\\hat{\\boldsymbol{\\varphi}}", "\\hat{\\mathbf{z}}"),
                                   ("accent", "ink", "ink"), ("below", "right", "left")):
        a.arrow3(P, P + U * e, color=color, width=style.CURVE if color == "accent" else style.VECTOR)
        a.label(P + U * e, name, pos=pos, color=color, gap=2)
    a.caption = "cylindrical"

    axes(b)
    P = sph(R, TH, PH)
    b.segment3((0, 0, 0), P, color="muted", width=style.CONSTR, dash="dashed")
    b.label(P / 2, "r", pos="above left", gap=1.5)
    b.path([sph(R, t, PH) for t in np.linspace(0, 90, 46)], color="muted", width=style.CONSTR, dash="dotted")
    b.path([sph(R, TH, x) for x in np.linspace(0, 360, 121)], color="muted", width=style.CONSTR, dash="dotted")
    b.path([sph(0.5, t, PH) for t in np.linspace(0, TH, 30)], color="ink", width=style.CTRL)
    b.label(sph(0.5, TH / 2, PH), "\\theta", pos="above right", gap=1.5)
    b.point(P, r=1.5)
    b.label(P, "P", pos="left", gap=2.5)
    for e, name, color, pos in zip(SPH, ("\\hat{\\mathbf{r}}", "\\hat{\\boldsymbol{\\theta}}",
                                         "\\hat{\\boldsymbol{\\varphi}}"), ("accent", "ink", "ink"),
                                   ("above", "below", "right")):
        b.arrow3(P, P + U * e, color=color, width=style.CURVE if color == "accent" else style.VECTOR)
        b.label(P + U * e, name, pos=pos, color=color, gap=2)
    b.caption = "spherical"
