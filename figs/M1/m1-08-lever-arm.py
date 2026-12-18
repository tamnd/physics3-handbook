"""M1, Chapter 8, fig:lever-arm. Three ways to read the size of a torque about O. (a) tau = r F sin phi, with phi the
angle from r to F. (b) The lever arm r_perp = r sin phi is the distance from O to the line of action of F: tau =
r_perp F. (c) Only the part F_perp = F sin phi at right angles to r turns the bar: tau = r F_perp. The drawing uses
phi = 50 degrees."""

import math

from _m1_08 import axis_dot

from phb.figlib import FULL, figure, style, tint

ALT = ("Three copies of a bar pivoted at O, with a force F at its end P that makes the angle phi with the bar. (a) The "
       "bar is the vector r and the angle phi is marked between r and F. (b) The line of action of F is drawn "
       "dashed, and a short line from O meets it at a right angle: its length is the lever arm r perp. (c) The force "
       "is split into a part along the bar and a part F perp at right angles to the bar.")

PHI = 50.0
L = 2.0
FL = 1.1


def bar(c, ox, name):
    o = (ox, 0.0)
    p = (ox + L, 0.0)
    c.polygon([(ox - 0.1, -0.07), (ox + L + 0.08, -0.07), (ox + L + 0.08, 0.07), (ox - 0.1, 0.07)],
              fill=tint("muted", 0.8), color="ink", width=style.CTRL)
    axis_dot(c, o, label="O", pos="below left")
    a = math.radians(PHI)
    f = (p[0] + FL * math.cos(a), p[1] + FL * math.sin(a))
    c.text((ox - 0.3, 1.45), name, pos="right")
    return o, p, f, a


@figure("m1-08-lever-arm", size=(FULL, 2.0), alt=ALT)
def lever(c):
    o, p, f, a = bar(c, 0.0, "(a)")
    c.arrow(o, p, color="ink", width=style.VECTOR, label=r"\mathbf{r}", pos="below", at=0.6)
    c.arrow(p, f, color="accent", width=style.CURVE, label=r"\mathbf{F}", pos="right")
    c.helper(p, (p[0] + 0.6, p[1]))
    c.angle(p, (p[0] + 1, p[1]), f, label=r"\phi", r=14)
    c.label((1.0, -1.7), r"\tau = rF\sin\phi", pos="center")
    o, p, f, a = bar(c, 3.4, "(b)")
    c.arrow(p, f, color="accent", width=style.CURVE, label=r"\mathbf{F}", pos="right")
    back = (p[0] - 1.6 * math.cos(a), p[1] - 1.6 * math.sin(a))
    c.segment(back, p, color="muted", width=style.CTRL, dash="dashed")
    # the foot of the perpendicular from O on the line of action
    ux, uy = math.cos(a), math.sin(a)
    t = (o[0] - p[0]) * ux + (o[1] - p[1]) * uy
    foot = (p[0] + t * ux, p[1] + t * uy)
    c.segment(o, foot, color="accent", width=style.VECTOR)
    c.right_angle(foot, o, p)
    c.label(((o[0] + foot[0]) / 2, (o[1] + foot[1]) / 2), r"r_\perp", pos="left", color="accent")
    c.label((o[0] + 1.0, -1.7), r"\tau = r_\perp F", pos="center")
    o, p, f, a = bar(c, 6.8, "(c)")
    fperp = (p[0], p[1] + FL * math.sin(a))
    fpar = (p[0] + FL * math.cos(a), p[1])
    c.arrow(p, f, color="muted", width=style.VECTOR, label=r"\mathbf{F}", pos="right")
    c.arrow(p, fperp, color="accent", width=style.CURVE, label=r"F_\perp", pos="left")
    c.arrow(p, fpar, color="ink", width=style.CTRL, label=r"F_\parallel", pos="below")
    c.helper(fperp, f)
    c.helper(fpar, f)
    c.label((o[0] + 1.0, -1.7), r"\tau = rF_\perp", pos="center")
