"""M1, Chapter 10, fig:exr-cube-cylinder and exr:cube-on-cylinder. A cube of side a on a fixed cylinder of radius R
(drawn with a = 1.4 R). (a) At rest, with its centre above the axis. (b) Turned by phi = 25 degrees: it rolls without
slipping, so the point of contact P is at the arc R phi from the top of the cylinder, and the centre C of the lower
face is at the distance R phi from P along the face. The height of the centre of the cube above the axis is
y = (R + a/2) cos(phi) + R phi sin(phi); it rises for a < 2R, so the cube is stable."""

import math

from _m1_10 import BODY, add, cg_mark, mul, polar

from phb.figlib import FULL, figure, style, tint

R, A, PHI = 0.8, 1.12, 25.0
assert abs(A / R - 1.4) < 1e-12


def centre(phi_deg):
    """The centre of the cube and the corners, after a turn of phi_deg (clockwise, rolling to the right)."""
    f = math.radians(phi_deg)
    p = (R * math.sin(f), R * math.cos(f))
    t = (math.cos(f), -math.sin(f))
    nrm = (math.sin(f), math.cos(f))
    cf = add(p, mul(-R * f, t))
    g = add(cf, mul(A / 2, nrm))
    corners = [add(cf, mul(s * A / 2, t), mul(h, nrm)) for s, h in ((-1, 0), (1, 0), (1, A), (-1, A))]
    return p, cf, g, corners


for d in (5.0, 15.0, PHI):
    f = math.radians(d)
    y = (R + A / 2) * math.cos(f) + R * f * math.sin(f)
    assert abs(centre(d)[2][1] - y) < 1e-12 and y > R + A / 2   # the formula, and a rise for a < 2R

ALT = ("Two drawings of a cube on a horizontal cylinder seen from its end, as a circle of radius R. (a) The cube rests "
       "on the top of the cylinder, with its centre right above the axis. (b) The cube has rolled to the right by "
       "the angle phi. Its lower face touches the cylinder at the point P, at the angle phi from the top. An arc on "
       "the cylinder from the top to P and a segment along the face from P to C, the centre of the lower face, both "
       "have the length R phi. The centre of the cube is marked.")


@figure("m1-10-exr-cube-cylinder", size=(FULL, 2.4), alt=ALT)
def cube(c):
    for i, phi in enumerate((0.0, PHI)):
        o = (i * 3.2, 0.0)
        c.circle(o, R, color="ink", width=style.VECTOR, fill=tint("ink", 0.9))
        c.point(o, color="ink", r=1.6)
        p, cf, g, corners = centre(phi)
        c.polygon([add(o, q) for q in corners], fill=BODY, color="ink", width=style.VECTOR)
        cg_mark(c, add(o, g), r=0.06)
        if i == 0:
            c.segment(o, add(o, polar(R, 210)), color="mutedtext", width=style.CTRL)
            c.label(add(o, polar(R / 2, 210)), "R", pos="above left", color="mutedtext")
            c.label(add(o, mul(0.5, add(corners[2], corners[3]))), "a", pos="above")
            c.text((o[0], -1.15), "(a)", pos="center")
        else:
            c.segment(o, add(o, (0, R + 0.25)), color="muted", width=style.CONSTR, dash="dotted")
            c.segment(o, add(o, p), color="muted", width=style.CONSTR, dash="dotted")
            c.angle(o, add(o, p), add(o, (0, 1)), label="\\phi", r=20)
            c.arc(o, R, 90 - phi, 90, color="accent", width=style.CURVE)
            c.segment(add(o, p), add(o, cf), color="accent", width=style.CURVE)
            c.point(add(o, p), "P", pos="right", color="ink", r=1.8)
            c.point(add(o, cf), "C", pos="above left", color="ink", r=1.8)
            c.label(add(o, polar(R + 0.08, 90 - phi / 2)), "R\\phi", pos="above right", color="accent")
            c.text((o[0], -1.15), "(b)", pos="center")
