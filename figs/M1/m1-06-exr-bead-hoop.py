"""M1, Chapter 6, fig:exr-bead-hoop. (a) A bead on a hoop of radius R that turns about its vertical diameter at the
angular velocity Omega; the bead is at the angle theta from the bottom, with its weight F_g and the normal force F_N
of the hoop (drawn in the plane of the hoop). (b) U_eff / (m g R) = 1 - cos(theta) - (Omega^2 R / (2 g)) sin^2(theta)
against theta for a slow hoop, Omega^2 = g/(2R), and a fast hoop, Omega^2 = 2g/R, whose minima sit at
cos(theta0) = 1/2, theta0 = +-60 degrees."""

import math

from _m1_06 import Frame, force

from phb.figlib import FULL, figure, style, tint


def u(th, w2):
    """U_eff/(m g R) for the angle th in degrees and w2 = Omega^2 R / g."""
    t = math.radians(th)
    return 1 - math.cos(t) - 0.5 * w2 * math.sin(t) ** 2


SLOW, FAST = 0.5, 2.0
assert min(range(-180, 181), key=lambda t: u(t, SLOW)) == 0
assert min(range(0, 181), key=lambda t: u(t, FAST)) == 60 and abs(u(60, FAST) + 0.25) < 1e-12

ALT = ("(a) A vertical circle, the hoop, with a dashed vertical axis through it and a curved arrow Omega at the top "
       "for its turning. A bead sits on the hoop at the angle theta from the bottom, measured from the downward "
       "axis. From the bead the weight F_g points down and the normal force F_N points toward the centre. (b) A "
       "graph of U_eff over m g R against theta from -180 to 180 degrees. The solid curve of the slow hoop has one "
       "minimum, at theta = 0. The dashed curve of the fast hoop has a hump at theta = 0 and two minima at -60 and "
       "60 degrees.")


@figure("m1-06-exr-bead-hoop", size=(FULL * 0.8, 2.6), alt=ALT)
def hoop(c):
    o, R = (1.5, 1.8), 1.3
    c.circle(o, R, color="ink", width=style.CURVE)
    c.segment((o[0], o[1] - R - 0.3), (o[0], o[1] + R + 0.4), color="muted", width=style.CONSTR, dash="dashed")
    c.arc((o[0], o[1] + R + 0.25), 0.3, 200, 340, color="ink", width=style.VECTOR)
    a = math.radians(340)
    tip = (o[0] + 0.3 * math.cos(a), o[1] + R + 0.25 + 0.3 * math.sin(a))
    c.arrow((tip[0] - 0.05, tip[1] - 0.03), tip, color="ink", width=style.VECTOR)
    c.label((o[0] + 0.35, o[1] + R + 0.35), r"\Omega", pos="right")
    th = math.radians(50)
    b = (o[0] + R * math.sin(th), o[1] - R * math.cos(th))
    c.segment(o, b, color="muted", width=style.CONSTR)
    c.angle(o, (o[0], o[1] - 1), b, label=r"\theta", r=16)
    c.circle(b, 0.09, color="ink", width=style.VECTOR, fill=tint("muted", 0.4))
    force(c, b, (0, -0.8), r"\mathbf{F}_g", pos="right")
    force(c, b, (-0.75 * math.sin(th), 0.75 * math.cos(th)), r"\mathbf{F}_N", pos="above")
    c.text((0.0, 3.6), "(a)", pos="right")
    f = Frame(c, (-180, 180), (-0.6, 2.2), (3.8, 0.3, 8.0, 3.3))
    f.axes(xlabel=r"\theta\ (^\circ)", ylabel=r"U_\text{eff}/mgR", xticks=(-180, -60, 60, 180),
           yticks=(0, 1, 2), xat=-0.6, yat=-180, over=0.35)
    c.curve(f.fn(lambda t: u(t, SLOW), -180, 180), color="ink")
    c.curve(f.fn(lambda t: u(t, FAST), -180, 180), color="ink", dash="dashed")
    c.text(f(120, u(120, SLOW)), "slow", pos="above left", size="footnotesize")
    c.text(f(150, u(150, FAST)), "fast", pos="below right", size="footnotesize")
    c.text((2.95, 3.6), "(b)", pos="right")
