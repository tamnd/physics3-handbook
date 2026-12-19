"""M1, Chapter 13, fig:opening-bus-pendulum. A strap in a bus that brakes swings forward and hangs tilted.

The angle comes from the equation of motion of the strap in the frame of the bus (a pendulum of 0.30 m with light
damping), integrated with RK4 in _m1_13.bus_swing. The bus brakes at 3.0 m/s^2 from t = 0.5 s to t = 3.5 s.
"""

import math

from phb.figlib import FULL, figure, style, tint

from _m1_13 import BUS_A, BUS_MAX, BUS_RAMP, BUS_T_OFF, BUS_T_ON, BUS_THETA, Frame, bus, bus_swing, ground

ALT = ("Left: a bus that moves to the right and brakes. A strap hangs from the roof and is tilted forward, toward the "
       "front of the bus, by 17 degrees. Right: the angle of the strap against time. When the braking starts, the "
       "strap swings forward to about 30 degrees and then swings about a tilt of 17 degrees, the dashed line. When "
       "the bus stops, it swings back and slowly comes to hang straight down.")


@figure("m1-13-opening-bus-pendulum", size=(FULL, 2.5), panels=2, ratios=(1, 1.45), share=False, alt=ALT)
def opening(a, b):
    ground(a, -0.4, 4.6, 0.0)
    roof = bus(a, 0.0, 0.0, w=4.2, h=2.0)
    L = 1.05
    th = math.radians(BUS_THETA)
    bob = (roof[0] + L * math.sin(th), roof[1] - L * math.cos(th))
    a.segment((roof[0] - 0.25, roof[1]), (roof[0] + 0.25, roof[1]), color="ink", width=1.6)
    a.helper(roof, (roof[0], roof[1] - L - 0.15))
    a.segment(roof, bob, color="ink", width=style.VECTOR)
    a.circle(bob, 0.11, color="accent", width=style.VECTOR, fill=tint("accent", 0.5))
    a.angle(roof, (roof[0], roof[1] - 1), bob, label="\\theta", r=16)
    a.arrow((3.0, 2.95), (4.2, 2.95), color="ink", label="\\mathbf{v}", pos="above")
    a.arrow((1.6, -0.45), (0.4, -0.45), color="accent", label="\\mathbf{A}", pos="below")
    a.caption = "a bus that brakes"
    ts, th_t = bus_swing()
    f = Frame(b, (0, 6.2), (-12, 34), (0.0, 0.0, 6.4, 3.4))
    f.axes(ylabel="\\theta\\,(^\\circ)", xticks=[0, 1, 2, 3, 4, 5, 6], yticks=[-10, 0, 10, 20, 30])
    t0, t1 = BUS_T_ON, BUS_T_OFF + BUS_RAMP
    b.path([f(t0, -12), f(t1, -12), f(t1, 34), f(t0, 34)], color=None, closed=True, fill=tint("accent", 0.9),
           layer=0)
    b.text(f((t0 + t1) / 2, 31.5), "braking", pos="center", color="mutedtext")
    b.path([f(0, BUS_THETA), f(6.2, BUS_THETA)], color="ink", dash="dashed", width=style.CTRL)
    b.label(f(5.0, BUS_THETA), "\\arctan(A/g)", pos="above", gap=2)
    b.curve([f(t, math.degrees(x)) for t, x in zip(ts[::10], th_t[::10])], color="accent")
    assert abs(BUS_A - 3.0) < 1e-12 and BUS_MAX < 34
    b.caption = "the angle of the strap"
