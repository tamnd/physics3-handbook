"""M2, Chapter 2, fig:dmp-door-closer. A door closer, and how the valve sets its damping.

(a) A cut through a door closer: the arm turns a pinion that drives a piston along a cylinder full of oil. A spring
pushes the piston back and closes the door. The oil must flow from one side of the piston to the other through a
narrow channel, and a screw valve sets how narrow it is. (b) The angle of the door against omega0 t, from 90 degrees
at rest, for the valve set to three dampings (the exact solutions of Section 2.3): too open (gamma = 0.6 omega0), the
door reaches the frame at speed and slams; set right (gamma = 2 omega0, critical), it closes quickly and softly; too
closed (gamma = 6 omega0), it creeps.
"""

import numpy as np
from _m2_02 import from_rest

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = np.linspace(0, 12, 1201)
X_WEAK = from_rest(T, 1.0, 0.6)
T_SLAM = float(T[np.argmax(X_WEAK < 0)])          # the weak door reaches the frame here
V_SLAM = float(np.interp(T_SLAM, T, np.gradient(X_WEAK, T)))
assert 1.5 < T_SLAM < 2.0 and V_SLAM < -0.5

ALT = ("Two panels. The first is a cut through a door closer: a long cylinder full of oil, a piston in it driven by "
       "a toothed wheel on the arm of the door, a coil spring on the right side of the piston, and a narrow channel "
       "with a screw valve that joins the two sides. The second is a graph of the angle of the door against time, "
       "from 90 degrees. With too little damping the angle reaches 0, the frame, at speed. With critical damping it "
       "reaches 0 smoothly. With too much damping it falls slowly.")


@figure("m2-02-door-closer", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def door_closer(a, b):
    # the cylinder
    a.path([(0, 0), (4.0, 0), (4.0, 1.0), (0, 1.0)], color="ink", width=1.0, closed=True)
    a.region([(0.05, 0.05), (3.95, 0.05), (3.95, 0.95), (0.05, 0.95)], color="series1", k=0.88)
    # the piston, with a rack driven by the pinion
    a.path([(1.6, 0.05), (1.9, 0.05), (1.9, 0.95), (1.6, 0.95)], color="ink", width=1.0, closed=True,
           fill="white")
    a.path([(0.6, 0.5), (1.6, 0.5)], color="ink", width=1.0)
    a.circle((0.95, 0.5), 0.22, color="ink", width=1.0, fill="white")
    a.point((0.95, 0.5), color="ink", r=1.4)
    # the spring between the piston and the right end
    ph.spring(a, (1.9, 0.5), (3.95, 0.5), coils=7, width=0.4)
    # the channel and the valve below the cylinder
    a.path([(0.35, 0.0), (0.35, -0.35), (3.6, -0.35), (3.6, 0.0)], color="ink", width=1.0)
    a.path([(2.0, -0.35), (2.0, -0.62)], color="ink", width=1.4)
    a.path([(1.85, -0.62), (2.15, -0.62)], color="ink", width=1.4)
    a.text((2.15, -0.62), "valve", pos="right", size="small")
    a.text((1.15, 1.0), "pinion", pos="above left", size="small")
    a.text((2.9, 1.0), "spring", pos="above", size="small")
    a.text((0.3, 0.12), "oil", pos="above right", size="small")
    a.text((1.75, 1.0), "piston", pos="above", size="small")
    a.view(-0.2, 4.2, -0.8, 1.45)
    a.caption = "the closer"
    f = ph.Frame(b, (0, 12), (-10, 95), box=(0, 0, 3.0, 2.0))
    f.axes(r"\omega_0 t", r"\theta\ (^\circ)", xticks=[0, 4, 8, 12], yticks=[0, 30, 60, 90], over=0.15)
    keep = T <= T_SLAM
    f.curve((T[keep], 90 * X_WEAK[keep]), color="series1")
    f.point(T_SLAM, 0, color="series1", r=2.0)
    b.text(f(T_SLAM, 0), "slam", pos="above right", size="small", color="series1")
    f.curve((T, 90 * from_rest(T, 1.0, 2.0)), color="series2", dash="dashed")
    f.curve((T, 90 * from_rest(T, 1.0, 6.0)), color="series3", dash="dotted")
    b.text(f(5.5, 90 * from_rest(np.array([5.5]), 1.0, 2.0)[0]), "critical", pos="above right", size="small",
           color="series2")
    b.text(f(8.0, 90 * from_rest(np.array([8.0]), 1.0, 6.0)[0]), "too strong", pos="above right", size="small",
           color="series3")
    b.caption = "the angle of the door"
