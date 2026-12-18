"""M1, Chapter 8, fig:torque-derivation-particles. Two particles i and j of a rigid body push or pull on each other
with forces F_ij and F_ji that are equal, opposite and along the line between them (Newton's third law in its strong
form). Both forces have the same lever arm about O, so their torques cancel. Only the external forces are left in the
sum of the torques."""

import math

from _m1_08 import axis_dot

from phb.figlib import WIDE, figure, style, tint

ALT = ("A flat body pivoted at O. Two particles i and j of the body are joined by a dashed line. On particle i an "
       "arrow points toward j, and on particle j an equal arrow points toward i. A short line from O meets the "
       "dashed line at a right angle: it is the common lever arm of the two forces. An external force acts on another "
       "point of the body.")

SHAPE = [(-1.2, -0.8), (0.4, -1.1), (1.9, -0.6), (2.3, 0.5), (1.4, 1.3), (-0.3, 1.2), (-1.4, 0.4)]


@figure("m1-08-torque-derivation-particles", size=(WIDE, 2.4), alt=ALT)
def parts(c):
    c.polygon(SHAPE, fill=tint("muted", 0.88), color="ink", width=style.VECTOR)
    o = (0.0, 0.0)
    pi, pj = (-0.6, 0.75), (1.7, -0.15)
    c.segment((pi[0] - 0.5 * (pj[0] - pi[0]), pi[1] - 0.5 * (pj[1] - pi[1])),
              (pj[0] + 0.3 * (pj[0] - pi[0]), pj[1] + 0.3 * (pj[1] - pi[1])), color="muted", width=style.CTRL,
              dash="dashed")
    d = (pj[0] - pi[0], pj[1] - pi[1])
    n = math.hypot(*d)
    u = (d[0] / n, d[1] / n)
    k = 0.55
    c.arrow(pi, (pi[0] + k * u[0], pi[1] + k * u[1]), color="accent", width=style.CURVE,
            label=r"\mathbf{F}_{ij}", pos="above")
    c.arrow(pj, (pj[0] - k * u[0], pj[1] - k * u[1]), color="accent", width=style.CURVE,
            label=r"\mathbf{F}_{ji}", pos="below")
    c.point(pi, "i", pos="above left")
    c.point(pj, "j", pos="below right")
    t = (o[0] - pi[0]) * u[0] + (o[1] - pi[1]) * u[1]
    foot = (pi[0] + t * u[0], pi[1] + t * u[1])
    c.segment(o, foot, color="ink", width=style.VECTOR)
    c.right_angle(foot, o, pj)
    c.label(((o[0] + foot[0]) / 2, (o[1] + foot[1]) / 2), r"r_\perp", pos="left")
    q = (0.6, -0.95)
    c.arrow(q, (q[0] + 0.9, q[1] - 0.45), color="ink", width=style.CURVE, label=r"\mathbf{F}_{\mathrm{ext}}",
            pos="right")
    c.point(q)
    axis_dot(c, o, label="O", pos="below left")
