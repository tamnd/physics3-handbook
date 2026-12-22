"""B1, Chapter 4, fig:bdy-exr-pendulum-angle, exr:bdy-pendulum-angle. The largest value of v0^2/(g L) at the top of
the arc for which a point mass on a stiff leg of length L stays on the circle over the whole step, 3 cos(theta0) - 2,
against the angle theta0 of the leg at the end of the step, from 0 to 50 degrees. It falls to 0 at
arccos(2/3) = 48.2 degrees. The dashed line is Fr = 0.5."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph


def limit(d):
    return 3 * math.cos(math.radians(d)) - 2


assert round(limit(20), 3) == 0.819 and round(math.degrees(math.acos(2 / 3)), 1) == 48.2

ALT = ("A graph of the largest allowed value of v nought squared over g L, from 0 to 1, against the angle theta "
       "nought in degrees, from 0 to 50. A curve starts at 1 at 0 degrees and falls ever faster to 0 near 48 "
       "degrees. A dashed horizontal line at 0.5 is labelled Fr = 0.5.")


@figure("b1-04-exr-pendulum-angle", size=(4.0, 2.4), aspect="auto", alt=ALT)
def pendulum_angle(c):
    ph.plot_frame(c, 0, 50, 0, 1.1, x=r"\theta_0", xunit=r"^\circ", y=r"v_0^2/(gL)",
                  xticks=[0, 10, 20, 30, 40, 50], yticks=[0, 0.25, 0.5, 0.75, 1])
    c.segment((0, 0.5), (50, 0.5), color="muted", width=0.8, dash="dashed")
    c.label((6, 0.5), r"\mathrm{Fr} = 0.5", pos="below", color="ink")
    a0 = math.degrees(math.acos(2 / 3))
    c.curve([(a0 * k / 200, limit(a0 * k / 200)) for k in range(201)], color="accent")
