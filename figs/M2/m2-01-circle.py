"""M2, Chapter 1, fig:sho-circle. The circle of reference and the motion of its shadow.

(a) The point P on the circle of radius A at the angle omega0 t - phi = 50 degrees, and its shadow Q on the x axis.
At P: the velocity (size A omega0, along the tangent) and the acceleration (size A omega0^2, toward the centre),
drawn for omega0 = 1 in units of the drawing at 0.75 of their size. At Q, below the axis: their x parts, -A omega0
sin and -A omega0^2 cos (@eq:sho-velocity). (b) x(t) = A cos(omega0 t - phi) for phi = 0, with the dot at the time
of panel (a).
"""

import math

from _m2_01 import ACC, DASH, V, X

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TH = math.radians(50)
S = 0.75
P = (math.cos(TH), math.sin(TH))
Q = (math.cos(TH), 0.0)
VEL = (-S * math.sin(TH), S * math.cos(TH))
AC = (-S * math.cos(TH), -S * math.sin(TH))

ALT = ("(a) A circle of radius A about the origin of an x axis. A point P on the circle at 50 degrees above the "
       "axis, with the angle omega zero t minus phi marked at the centre. A dashed vertical line drops from P to its "
       "shadow Q on the axis. At P, an arrow v along the tangent, up and to the left, and an arrow a toward the "
       "centre. Below Q, two arrows along the axis, both to the left: x dot, the part of v along x, and x double dot, "
       "the part of a along x. (b) A graph of x against t: a cosine between minus A and A, with a dot at the time "
       "of panel (a).")


@figure("m2-01-circle", size=(FULL, 2.6), panels=2, ratios=(1.0, 1.35), share=False, alt=ALT)
def circle(a, b):
    a.path([(-1.35, 0), (1.45, 0)], color="ink", width=style.AXIS, arrow="->")
    a.label((1.45, 0), "x", pos="right")
    a.circle((0, 0), 1.0, color="muted", width=style.VECTOR)
    a.segment((0, 0), P, color="ink", width=style.CTRL)
    a.label((-0.71, 0.71), "A", pos="above left", gap=1.5)
    a.angle((0, 0), (1, 0), P, r=10)
    a.segment((0.16 * math.cos(math.radians(25)), 0.16 * math.sin(math.radians(25))), (-0.28, -0.2), color="ink",
              width=style.CONSTR)
    a.label((-0.28, -0.2), "\\omega_0 t - \\varphi", pos="below left", gap=1)
    a.segment(P, Q, color="muted", width=style.CTRL, dash="dashed")
    a.point(P, "P", pos="above right", r=2.2)
    a.point(Q, "Q", pos="below right", r=2.2, color=X)
    a.arrow(P, (P[0] + VEL[0], P[1] + VEL[1]), color=V, width=style.VECTOR, label="\\mathbf{v}", pos="above")
    a.arrow(P, (P[0] + AC[0], P[1] + AC[1]), color=ACC, width=style.VECTOR)
    a.label((P[0] + 0.5 * AC[0], P[1] + 0.5 * AC[1]), "\\mathbf{a}", pos="above left", color=ACC, gap=2)
    a.arrow((Q[0], -0.25), (Q[0] + VEL[0], -0.25), color=V, width=style.VECTOR, label="\\dot{x}", pos="left")
    a.arrow((Q[0], -0.5), (Q[0] + AC[0], -0.5), color=ACC, width=style.VECTOR, label="\\ddot{x}", pos="left")
    a.caption = "the circle of reference"

    f = ph.Frame(b, (0, 2 * math.pi * 1.6), (-1.3, 1.3), box=(0, 0, 4.6, 2.4))
    f.axes("t", "x", xticks=[0, math.pi, 2 * math.pi, 3 * math.pi],
           xticklabels=["0", "T/2", "T", "3T/2"], yticks=[-1, 0, 1], yticklabels=["-A", "0", "A"], xat=0)
    f.curve(lambda t: math.cos(t), 0, 2 * math.pi * 1.6, color=X)
    f.point(TH, math.cos(TH), r=2.2, color=X)
    b.caption = "the shadow against time"
