"""F5, Chapter 6, fig:ode-euler. Euler's method on the pendulum and on the orbit of Encke.

(a) The pendulum d2theta/dt2 = -sin theta (g/l = 1 per s^2), released at rest from 1 rad, in the plane of theta and
omega: the exact motion is the closed curve omega^2/2 - cos theta = -cos 1, and the accent dots are the 100 Euler steps
of 0.1 s of Pendulum in examples/F5/rk4, which spiral outwards; the energy per unit m l^2 grows from 0.460 to 0.999.
(b) Encke about the Sun by itself from perihelion, for one period: the dashed exact ellipse with a = 2.2182116 au and
e = 0.8470858, and the path of Euler's method with 4828 steps of 0.25 days, as in ExampleEuler_orbit, which ends 5.34 au
from the Sun.
"""

import math

from _f5_06 import PERIOD, euler, euler_orbit, fixed, pendulum

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

PEND = [[1.0, 0.0]]
fixed(euler, pendulum(1.0), 0, PEND[0], 0.1, 100, PEND)


def energy(s):
    return s[1] ** 2 / 2 + 1 - math.cos(s[0])


assert f"{energy(PEND[0]):.3f}" == "0.460" and f"{energy(PEND[-1]):.3f}" == "0.999"
ORB = euler_orbit(4828)
END = math.hypot(ORB[-1][0], ORB[-1][1])
assert f"{END:.2f}" == "5.34" and f"{PERIOD / 4828:.2f}" == "0.25"
A, E = 2.2182116, 0.8470858


def omega(th):
    return math.sqrt(max(0.0, 2 * (math.cos(th) - math.cos(1))))


ALT = ("Two panels. Left: axes theta in rad and omega in rad per second, each from about -1.8 to 1.8, with ticks at "
       "-1, 0 and 1. A black closed curve, an oval about the origin, crosses omega = 0 at theta = -1 and 1 and "
       "reaches omega near plus and minus 0.96. Accent dots start at theta = 1 with omega = 0 and spiral outwards "
       "clockwise round the origin, nearly one and a half turns, ending near theta = -1.4 with omega near -0.5. "
       "Right: axes x and y in au, through the Sun, a dot at the origin. A dashed ellipse reaches from 0.34 au right"
       " of the Sun to about 4.1 au on the left, and about 1.2 au up and down. A solid accent curve starts at the "
       "right end of the ellipse, at first follows it upwards, then swings out above and beyond it to the left, "
       "round past x = -5.6, and ends at a dot below the axis near x = -5.3, labelled r = 5.34 au.")


@figure("f5-06-euler", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def euler_fig(a, b):
    g = ph.Frame(a, (-1.9, 1.9), (-1.7, 1.7), box=(0, 0, 1.9, 1.7))
    g.axes("\\theta", "\\omega", "rad", "rad/s", xticks=[-1, 0, 1], yticks=[-1, 0, 1], grid=False)
    up = g.fn(omega, -1, 1, n=200)
    lo = g.fn(lambda t: -omega(t), -1, 1, n=200)
    a.path(list(up) + list(lo[::-1]), color="ink", width=style.CTRL, closed=True)
    g.curve(([s[0] for s in PEND], [s[1] for s in PEND]), color="accent", width=style.CONSTR)
    for s in PEND:
        g.point(s[0], s[1], r=1.0, color="accent")
    a.caption = "the pendulum"
    h = ph.Frame(b, (-6.2, 0.9), (-1.5, 1.6), box=(0, 0, 2.6, 2.6 * 3.1 / 7.1))
    h.axes("x", "y", "au", "au", xticks=[-5, -3, -1], yticks=[-1, 1], grid=False, xat=0, yat=0)
    c0 = A * (1 - E) - A
    bb = A * math.sqrt(1 - E * E)
    h.curve(([c0 + A * math.cos(2 * math.pi * k / 400) for k in range(401)],
             [bb * math.sin(2 * math.pi * k / 400) for k in range(401)]), color="ink", width=style.CTRL, dash="dashed")
    h.curve(([s[0] for s in ORB], [s[1] for s in ORB]), color="accent", width=style.CTRL)
    h.point(0, 0, r=1.8)
    h.point(ORB[-1][0], ORB[-1][1], r=1.6, color="accent")
    b.label(h(ORB[-1][0], ORB[-1][1]), "r = 5.34\\ \\mathrm{au}", pos="below", color="accent")
    b.caption = "the orbit"
