"""F3, Chapter 2, fig:ser-exr-horizon. The distance to the horizon (@exr:ser-horizon).

An arc of the Earth with centre O and radius R = 2, and an eye at the height h = 0.5 above it (h is exaggerated a
great deal). The line of sight from the eye touches the sea at the horizon point H, where cos(angle EOH) = R/(R + h);
there it is at a right angle to the radius OH (asserted). The right triangle has the sides R and d = 1.5 and the long
side R + h (asserted: d^2 + R^2 = (R + h)^2). The figure shows the set-up, not the formula for d.
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

R, H = 2.0, 0.5
O = np.array([0.0, 0.0])
E = np.array([0.0, R + H])
AL = math.acos(R / (R + H))                          # the angle EOH
P = R * np.array([math.sin(AL), math.cos(AL)])       # the horizon point
D = float(np.hypot(*(E - P)))
assert abs((E - P) @ (P - O)) < 1e-12 and abs(D ** 2 + R ** 2 - (R + H) ** 2) < 1e-12 and abs(D - 1.5) < 1e-12

ALT = ("An arc of the Earth seen from the side, with its centre O at the bottom. An eye sits at the height h above "
       "the top of the arc, on the line from O straight up; the whole line from O to the eye is R plus h. A line of "
       "sight d goes from the eye down to the right and touches the arc at the horizon point. The radius R from O to "
       "that point meets the line of sight at a right angle. The three lines form a right triangle with the long "
       "side R plus h.")


@figure("f3-02-exr-horizon", size=(3.4, 2.8), alt=ALT)
def horizon(c):
    a0, a1 = 52.0, 128.0
    t = np.radians(np.linspace(a0, a1, 121))
    rim = np.stack([R * np.cos(t), R * np.sin(t)], axis=1)
    c.region(np.vstack([[O], rim]), color="ink", k=0.92)
    c.path(rim, color="ink", width=style.VECTOR)
    c.segment(O, P, color="ink", width=style.VECTOR)
    c.segment(O, E, color="ink", width=style.VECTOR)
    c.segment(E, P, color="accent", width=style.CURVE)
    c.right_angle(P, O, E, s=6)
    c.point(O, "O", pos="below", r=1.8)
    c.point(E, r=2.2)
    c.text(E, "eye", pos="above", size="footnotesize", gap=4)
    c.point(P, r=1.8)
    c.text(P, "horizon", pos="right", size="footnotesize", gap=5)
    c.label(0.5 * (O + P), "R", pos="below right", gap=2)
    c.label((0.0, 0.42 * (R + H)), "R + h", pos="right", gap=4)
    c.label(0.5 * (E + P), "d", pos="above right", color="accent", gap=2)
    ph.dimension(c, (0.0, R), E, "h", offset=0.22)
