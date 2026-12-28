"""B1, Chapter 12, fig:saf-belt-v, Section 2 (crumple zones). The speed of the cabin and of the chest of the belted
driver dummy in NHTSA test 10146, from the trapezoid integrals of their measured accelerations (_b1_12.car and
_b1_12.occupant), 0 to 120 ms. The cabin stops at 74 ms (0.741 m), the chest at 88 ms (0.982 m). The dashed line
is a person without a belt: the speed of the crash, 15.86 m/s, until the gap of 0.5 m to the wheel has closed, at
79 ms; the cabin then moves back at 1.3 m/s, and the chest stops in a few centimetres against the wheel."""

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_12 import V0, car, occupant

T, _, V, X = car()
TO, _, VO, XO, _ = occupant("driver")
CS, OS = int(np.argmax(V <= 0)), int(np.argmax(VO <= 0))
HIT = int(np.argmax(V0 * T - X >= 0.5))
assert round(float(T[CS]), 3) == 0.074 and round(float(TO[OS]), 4) == 0.088 and round(float(XO[OS]), 2) == 0.98
assert round(float(T[HIT]), 3) == 0.079 and round(float(V[HIT]), 1) == -1.3

ALT = ("A graph of the speed in metres per second, from minus 5 to 18, against the time in milliseconds, 0 to 120. "
       "The cabin curve starts at about 16, falls with small steps and then faster, reaches zero at 74 ms and "
       "levels off near minus 2.5. The chest curve stays near 16 until about 25 ms and then lies above the cabin "
       "curve; it reaches zero at 88 ms, crosses below the cabin curve near 96 ms and ends near minus 4. Dots mark "
       "the two stops. A dashed line, labelled no belt, stays at 16 until 79 ms and then drops straight down to "
       "the cabin curve.")


@figure("b1-12-belt-v", size=(4.7, 2.6), aspect="auto", alt=ALT)
def belt_v(c):
    ph.plot_frame(c, 0, 120, -5, 18, x="t", y="v", xunit="ms", yunit="m/s", xticks=[0, 20, 40, 60, 80, 100, 120],
                  yticks=[0, 5, 10, 15], grid=False)
    c.segment((0, 0), (120, 0), color="light", width=0.4)
    j = T <= 0.120
    c.curve(np.stack([T[j] * 1000, V[j]], axis=1), color="ink", width=1.0)
    j = TO <= 0.120
    c.curve(np.stack([TO[j] * 1000, VO[j]], axis=1), color="accent", width=1.2)
    th = float(T[HIT]) * 1000
    c.path([(0, V0), (th, V0), (th, float(V[HIT]))], color="ink", width=0.8, dash="dashed")
    c.text((th, V0), "no belt", pos="above right", halo=True)
    c.point((float(T[CS]) * 1000, 0), r=1.8)
    c.point((float(TO[OS]) * 1000, 0), r=1.8, color="accent")
    c.text((44, 7), "cabin", pos="left", halo=True)
    c.text((66, 9), "chest", pos="right", color="accent", halo=True)
