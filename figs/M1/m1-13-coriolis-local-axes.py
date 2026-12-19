"""M1, Chapter 13, fig:coriolis-local-axes. A cut of the Earth through the axis, with the North Pole up. At a point P
at the latitude lambda (40 degrees in the drawing) the local axes are x to the east (into the page), y to the north
along the ground and z up. The angular velocity Omega of the Earth, drawn at P parallel to the axis through the
poles, has the part Omega cos(lambda) along y and Omega sin(lambda) along z."""

import math

from phb.figlib import figure, style, tint

from _m1_13 import add

ALT = ("A circle, the Earth cut through its axis, with the North Pole at the top and the axis drawn as a dashed "
       "vertical line with the arrow Omega at the top. A point on the right of the circle, at the latitude lambda "
       "above the equator, carries three axes: z up, away from the centre, y north, along the ground, and x east, "
       "into the page, drawn as a cross in a circle. At the point an arrow Omega parallel to the axis of the Earth "
       "makes the angle lambda with y; dashed lines split it into Omega cos lambda along y and Omega sin lambda "
       "along z.")

LAM = math.radians(40)
R = 1.6
L_AX, L_OM = 1.25, 1.0


@figure("m1-13-coriolis-local-axes", size=(3.2, 2.9), alt=ALT)
def axes(c):
    c.circle((0, 0), R, color="ink", width=style.VECTOR, fill=tint("muted", 0.9))
    c.segment((0, -R - 0.25), (0, R + 0.1), color="muted", width=style.CTRL, dash="dashed")
    c.arrow((0, R + 0.1), (0, R + 0.65), color="accent", width=1.2, label="\\boldsymbol{\\Omega}", pos="left")
    c.label((0, R), "N", pos="below left", math=False)
    c.segment((-R - 0.1, 0), (R + 0.1, 0), color="muted", width=style.CTRL, dash="dashed")
    c.text((-0.8, 0.0), "equator", pos="below", color="mutedtext")
    up = (math.cos(LAM), math.sin(LAM))
    north = (-math.sin(LAM), math.cos(LAM))
    p = (R * up[0], R * up[1])
    c.segment((0, 0), p, color="muted", width=style.CONSTR)
    c.angle((0, 0), (1, 0), p, label="\\lambda", r=16)
    c.arrow(p, add(p, up, L_AX), color="ink", label="z\\ (\\text{up})", pos="right")
    c.arrow(p, add(p, north, L_AX), color="ink", label="y\\ (\\text{north})", pos="left")
    c.circle(p, 0.09, color="ink", width=style.CTRL, fill="white")
    d = 0.09 / math.sqrt(2)
    c.segment(add(p, (-d, -d)), add(p, (d, d)), color="ink", width=style.CTRL)
    c.segment(add(p, (-d, d)), add(p, (d, -d)), color="ink", width=style.CTRL)
    c.label(p, "x\\ (\\text{east})", pos="below right", gap=5)
    tip = add(p, (0, L_OM))
    c.arrow(p, tip, color="accent", width=1.2, label="\\boldsymbol{\\Omega}", pos="above")
    fz = add(p, up, L_OM * math.sin(LAM))
    fy = add(p, north, L_OM * math.cos(LAM))
    c.helper(tip, fz)
    c.helper(tip, fy)
    c.point(fz, color="accent", r=1.6)
    c.point(fy, color="accent", r=1.6)
    c.label(fz, "\\Omega\\sin\\lambda", pos="below right", color="accent")
    c.label(fy, "\\Omega\\cos\\lambda", pos="below left", color="accent")
    c.angle(p, tip, add(p, north), label="\\lambda", r=14)
