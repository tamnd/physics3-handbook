"""M2, Chapter 1, fig:sho-xva. Position, velocity and acceleration of one oscillator on one time axis.

x = A cos(omega0 t), xdot = -A omega0 sin(omega0 t), xddot = -A omega0^2 cos(omega0 t), each drawn in units of its
own largest value, for t from 0 to 2T. The dashed lines are at t = T/4 (a pass through the middle: x = 0, the speed
largest, the acceleration zero) and t = T/2 (a turning point: x = -A, the velocity zero, the acceleration largest).
"""

import math

from _m2_01 import ACC, DASH, V, X

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ROWS = [("x", "A", X, lambda t: math.cos(2 * math.pi * t)),
        ("\\dot{x}", "A\\omega_0", V, lambda t: -math.sin(2 * math.pi * t)),
        ("\\ddot{x}", "A\\omega_0^2", ACC, lambda t: -math.cos(2 * math.pi * t))]

ALT = ("Three graphs stacked on one time axis from 0 to 2 periods: the position x, a cosine between minus A and A; "
       "the velocity x dot, between minus A omega zero and A omega zero, which reaches its crest a quarter period "
       "before x does; and the acceleration x double dot, between minus A omega zero squared and A omega zero "
       "squared, the mirror image of x. A dashed vertical line at a quarter period crosses x and the acceleration "
       "at zero and the velocity at its lowest value. A second dashed line at half a period crosses x at minus A, the "
       "velocity at zero, and the acceleration at its crest.")


@figure("m2-01-xva", size=(FULL, 3.3), alt=ALT)
def xva(c):
    h = 1.25
    frames = []
    for k, (name, top, col, fn) in enumerate(ROWS):
        y0 = (2 - k) * h
        f = ph.Frame(c, (0, 2), (-1.25, 1.25), box=(0, y0 - 0.5, 6.0, y0 + 0.5))
        f.axes("" if k < 2 else "t", name, xticks=[0, 0.5, 1, 1.5, 2], xticklabels=["", "", "", "", ""] if k < 2 else
               ["0", "T/2", "T", "3T/2", "2T"], yticks=[-1, 0, 1], yticklabels=[f"-{top}", "0", top], xat=0,
               over=(0.2, 0.0))
        f.curve(fn, 0, 2, color=col, dash=DASH[col])
        frames.append(f)
    for t in (0.25, 0.5):
        c.segment(frames[2](t, -1.25), frames[0](t, 1.25), color="muted", width=style.CTRL, dash="dashed")
