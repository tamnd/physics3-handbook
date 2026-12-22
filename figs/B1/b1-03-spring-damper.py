"""B1, Chapter 3, fig:bnc-spring-damper, Section 2 (where the energy goes). Left: the model of a bounce, a mass m on a
spring k and a damper b side by side, which touch the floor during the contact. Right: the force of the floor on the
model tennis ball of ex:bnc-tennis-contact, F = k x + b dx/dt, against time, with the closed form of the damped
oscillator (module _b1_03). It jumps to b v at the touch, peaks at 236 N and ends at t_c = pi / w_d = 4.83 ms, where it
is negative (the model pulls on the floor). The dashed curve is the same spring with no damper. The asserts are in
_b1_03 and below."""

import math

import numpy as np

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

from _b1_03 import B, F, F_PEAK, K, T, TC, V, W0, motion

T0 = np.linspace(0, math.pi / W0, 201)
_, _, F0 = motion(T0, damped=False)
assert abs(F[0] - B * V) < 1e-9 and F[-1] < 0 and abs(F0[-1]) < 1e-6
assert abs(F0.max() - V * math.sqrt(K * 0.0577)) < 0.1 and abs(F0.max() - 266) < 0.5

ALT = ("Two parts. On the left, a ball labelled m sits on a plate; under the plate a spring labelled k and a damper "
       "labelled b stand side by side on a hatched floor. On the right, a graph of the force F in newtons, from minus "
       "50 to 300, against the time t in milliseconds, from 0 to 5. A solid hump starts at a dot near 49 newtons, "
       "labelled b v, peaks at a dot labelled 236 N a little before the middle, and ends below zero, near minus 36 "
       "newtons, at 4.83 milliseconds. A dotted vertical line there, labelled t c at its top, marks the end of the "
       "contact. A dashed hump starts at zero, peaks near 266 newtons at the middle and ends at zero.")


def damper(c, x, y0, y1, w=0.22):
    """A damper from y0 (bottom) to y1 (top) at x: a cup on a rod from the floor and a piston on a rod from above."""
    mid = (y0 + y1) / 2
    c.segment((x, y0), (x, mid - 0.18), color="ink", width=0.8)
    c.path([(x - w / 2, mid + 0.14), (x - w / 2, mid - 0.18), (x + w / 2, mid - 0.18), (x + w / 2, mid + 0.14)],
           color="ink", width=0.8)
    c.segment((x - w / 2 + 0.04, mid - 0.02), (x + w / 2 - 0.04, mid - 0.02), color="ink", width=1.2)
    c.segment((x, mid - 0.02), (x, y1), color="ink", width=0.8)


@figure("b1-03-spring-damper", size=(FULL, 2.3), alt=ALT)
def spring_damper(c):
    ph.ground(c, -0.95, 0.95, 0.0)
    plate = 1.0
    ph.spring(c, (-0.35, 0.0), (-0.35, plate), coils=5, width=0.2, label="k", pos="left")
    damper(c, 0.35, 0.0, plate)
    c.label((0.47, plate / 2), "b", pos="right")
    c.segment((-0.55, plate), (0.55, plate), color="ink", width=1.4)
    ph.ball(c, (0, plate + 0.45), r=0.45, label="m")
    f = ph.Frame(c, (0, 5), (-50, 300), box=(1.9, 0.1, 6.6, 2.0))
    f.axes("t", "F", "ms", "N", xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 100, 200, 300])
    c.path([f(0, 0), f(5, 0)], color="muted", width=0.4)
    f.curve((1000 * T0, F0), color="series2", dash="dashed")
    f.curve((1000 * T, F), color="series1")
    f.point(0, B * V, r"b v", pos="left", color="series1")
    i = int(np.argmax(F))
    f.point(1000 * T[i], F_PEAK, r"236\ \mathrm{N}", pos="above left", color="series1")
    c.segment(f(1000 * TC, -45), f(1000 * TC, 300), color="muted", width=0.5, dash="dotted")
    c.label(f(1000 * TC, 300), r"t_\mathrm{c}", pos="above")
