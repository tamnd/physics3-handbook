"""M1, Chapter 6, exr:incline-work. (a) A crate of 15 kg pushed 3.0 m up a ramp at 25 degrees by a horizontal force of
120 N; mu_k = 0.20. (b) Its free-body diagram: weight, normal force, friction down the ramp, push."""

import math

from _m1_06 import box, dot, force, slope_ground

from phb.figlib import FULL, figure, style

TH = 25.0

ALT = ("Left: a crate on a ramp that rises to the right at 25 degrees. A horizontal arrow F pushes the crate from the "
       "left. A brace along the ramp marks 3.0 metres. Right: the free-body diagram of the crate as a dot, with the "
       "weight straight down, the normal force at a right angle to the ramp, the friction down along the ramp and the "
       "horizontal push F.")


@figure("m1-06-exr-incline-work", size=(FULL, 2.0), alt=ALT)
def incline(c):
    a = math.radians(TH)
    u = (math.cos(a), math.sin(a))
    L = 4.2
    p0 = (0.0, 0.0)
    p1 = (L * u[0], L * u[1])
    slope_ground(c, p0, p1)
    c.segment(p0, (p1[0], 0.0), color="muted", width=style.CONSTR)
    c.angle(p0, (1, 0), p1, r"25^\circ", r=22)
    s = 1.8
    base = (s * u[0], s * u[1])
    ctr = box(c, base[0], base[1], 0.6, 0.45, angle=TH)
    force(c, (ctr[0] - 1.2, ctr[1]), (0.85, 0), r"\mathbf{F}", pos="left", at=0.0)
    n = (-u[1], u[0])
    q0 = (base[0] - 0.3 * u[0] + 0.75 * n[0] * 1.0, base[1] - 0.3 * u[1] + 0.75 * n[1])
    q1 = (q0[0] + 3.0 / 3.0 * 1.4 * u[0], q0[1] + 1.4 * u[1])
    c.arrow(q0, q1, color="ink", width=style.CTRL, both=True, label=r"3.0\ \mathrm{m}", pos="above left", at=0.5)
    c.text((-0.3, 2.3), "(a)", pos="right")
    o = (6.6, 1.0)
    dot(c, o)
    force(c, o, (0, -1.1), r"\mathbf{F}_g", pos="below")
    force(c, o, (0.95 * n[0], 0.95 * n[1]), r"\mathbf{F}_N", pos="above left")
    force(c, o, (-0.5 * u[0], -0.5 * u[1]), r"\mathbf{F}_f", pos="left")
    force(c, o, (0.85, 0), r"\mathbf{F}", pos="right")
    c.text((5.4, 2.3), "(b)", pos="right")
