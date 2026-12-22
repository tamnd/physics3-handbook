"""B1, Chapter 3, fig:bnc-exr-table, exr:bnc-table-bounce. A ping-pong ball with no spin bounces on a table. It
arrives at v = (6.0, -3.0) m/s, at theta_in = 26.6 degrees to the table. With e = 0.9, mu = 0.25 and a thin shell,
I = (2/3) m R^2 (kappa = 2/3), the slip 6.0 m/s is more than the limit mu (1 + e) v_y (1 + kappa)/kappa = 3.56 m/s,
so the ball slides through the contact and leaves at v' = (6.0 - mu (1 + e) 3.0, 0.9 x 3.0) = (4.575, 2.7) m/s, at
theta_out = 30.5 degrees, with the topspin a' = R omega' = mu (1 + e) v_y / kappa = 2.14 m/s. The arrows are the two
velocities to one scale, 0.5 units for each m/s, drawn to and from the point of the bounce; the balls are drawn
larger than to scale, at the tail of the first arrow and at the head of the second. The curved arrow on the ball
after the bounce is the topspin (clockwise for a ball moving to the right)."""

import math

import numpy as np

from phb.figlib import figure, tint
from phb.figlib import physics as ph

VX, VY, E, MU, KAPPA = 6.0, 3.0, 0.9, 0.25, 2 / 3
J = MU * (1 + E) * VY                       # the change of v_x in the slide
LIMIT = J * (1 + KAPPA) / KAPPA
VXP, VYP = VX - J, E * VY
AP = J / KAPPA
TH_IN = math.degrees(math.atan2(VY, VX))
TH_OUT = math.degrees(math.atan2(VYP, VXP))
assert VX > LIMIT and round(LIMIT, 2) == 3.56 and AP < VXP
assert abs(VXP - 4.575) < 1e-12 and abs(VYP - 2.7) < 1e-12 and round(AP, 2) == 2.14
assert round(TH_IN, 1) == 26.6 and round(TH_OUT, 1) == 30.5

K, RB = 0.5, 0.28                           # units of the drawing for each m/s; radius of the balls drawn
ALT = ("A ball comes down from the upper left along a straight arrow to a point on a hatched table, and another arrow "
       "goes up to the right from that point to a second ball. The angle between the incoming arrow and the table, on "
       "the left, is marked theta in. The angle between the outgoing arrow and the table, on the right, is marked "
       "theta out and is a little larger. The outgoing arrow is shorter than the incoming one. A curved arrow over the "
       "second ball turns clockwise and is labelled topspin.")


@figure("b1-03-exr-table", size=(3.9, 1.9), alt=ALT)
def table(c):
    ball = tint("accent", 0.6)
    p_in = np.array([-K * VX, K * VY])
    p_out = np.array([K * VXP, K * VYP])
    ph.ground(c, -4.0, 3.6, 0.0, depth=0.25, gap=0.3)
    u_in, u_out = p_in / np.linalg.norm(p_in), p_out / np.linalg.norm(p_out)
    c.circle(p_in + RB * u_in, RB, color="ink", width=0.8, fill=ball)
    c.circle(p_out + RB * u_out, RB, color="ink", width=0.8, fill=ball)
    c.arrow(p_in, (0, 0), color="accent", width=1.2)
    c.arrow((0, 0), p_out, color="accent", width=1.2)
    c.angle((0, 0), p_in, (-1, 0), r"\theta_\mathrm{in}", r=30)
    c.angle((0, 0), (1, 0), p_out, r"\theta_\mathrm{out}", r=30)
    q = p_out + RB * u_out
    th = np.radians(np.linspace(150, 30, 31))
    c.path([(q[0] + 1.5 * RB * math.cos(t), q[1] + 1.5 * RB * math.sin(t)) for t in th], color="accent",
           arrow="->")
    c.text((q[0], q[1] + 1.6 * RB), "topspin", pos="above")
