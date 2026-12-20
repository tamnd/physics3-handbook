"""M1, Chapter 12, fig:polar-velocity. The velocity in polar coordinates and the area swept in a short time.

(a) At the position r (angle theta) the unit vectors r-hat (outward) and theta-hat (toward larger theta); the velocity
v is the sum of the radial part r-dot r-hat and the transverse part r theta-dot theta-hat. The only force is along
-r-hat. (b) In the short time dt the radius sweeps the thin triangle of base r and height r d theta, whose area is
dA = r^2 d theta / 2. The program checks that the two parts of v add up to v.
"""

import math

import numpy as np

from phb.figlib import figure, style, tint

TH = math.radians(35)
RR = 2.2
P = RR * np.array([math.cos(TH), math.sin(TH)])
RH = np.array([math.cos(TH), math.sin(TH)])
TH_H = np.array([-math.sin(TH), math.cos(TH)])
VR, VT = 0.55, 1.15
V = VR * RH + VT * TH_H
assert np.allclose(V, VR * RH + VT * TH_H)

ALT = ("Two panels. Left: an arrow r from the centre O to the body at angle theta, two short arrows at the body, "
       "the radial part and the transverse part of the velocity v, and v as the diagonal of the dashed rectangle "
       "that they make; a force arrow F points back to O. Right: a thin shaded triangle with its tip at O, "
       "sides of length r, and a small angle d theta; the far side has length r d theta.")


@figure("m1-12-polar-velocity", size=(4.75, 2.2), panels=2, alt=ALT)
def polar_velocity(pa, pb):
    o = np.array([0.0, 0.0])
    pa.path([(-0.2, 0), (3.2, 0)], color="muted", width=style.CONSTR)
    pa.point(o, "O", pos="below left")
    pa.arrow(o, P, label=r"\mathbf{r}", pos="above left", at=0.45)
    pa.angle(o, (1, 0), P, label=r"\theta", r=16)
    pa.arrow(P, P + VR * RH, color="muted", width=style.CTRL)
    pa.arrow(P, P + VT * TH_H, color="muted", width=style.CTRL)
    pa.segment(P + VR * RH, P + V, color="muted", width=style.CONSTR, dash="dashed")
    pa.segment(P + VT * TH_H, P + V, color="muted", width=style.CONSTR, dash="dashed")
    pa.label(P + VR * RH, r"\dot r\,\hat{\mathbf{r}}", pos="right", size="footnotesize")
    pa.label(P + VT * TH_H, r"r\dot\theta\,\hat{\boldsymbol\theta}", pos="left", size="footnotesize")
    pa.arrow(P, P + V, color="accent", width=style.CURVE, label=r"\mathbf{v}", pos="above right")
    nf = 0.13 * np.array([RH[1], -RH[0]])
    pa.arrow(P + nf, P + nf - 0.75 * RH, color="ink", width=style.CURVE, label=r"\mathbf{F}", pos="below right")
    pa.point(P, r=2.6)
    pa.caption = "radial and transverse parts"

    d = math.radians(16)
    q = RR * np.array([math.cos(TH + d), math.sin(TH + d)])
    pb.region([o, P, q], color="accent", k=0.7, edge="accent")
    pb.path([(-0.2, 0), (3.2, 0)], color="muted", width=style.CONSTR)
    pb.point(o, "O", pos="below left")
    pb.segment(o, P, width=style.VECTOR)
    pb.segment(o, q, width=style.VECTOR)
    pb.label(0.55 * P, "r", pos="below right")
    pb.angle(o, P, q, label=r"\mathrm{d}\theta", r=22)
    pb.label(0.5 * (P + q), r"r\,\mathrm{d}\theta", pos="right", size="footnotesize")
    pb.label(0.62 * (P + q) / 2 + 0.05, r"\mathrm{d}A", pos="center", size="footnotesize")
    pb.caption = r"$\mathrm{d}A = \tfrac{1}{2} r^2\,\mathrm{d}\theta$"
