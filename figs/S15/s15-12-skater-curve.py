"""S15, Chapter 12, fig:amo-skater-curve (02, ex:amo-skater). The angular velocity omega that keeps the angular
momentum of the skater of ex:amo-skater at L = I omega = 22.0 kg m^2/s, against the moment of inertia I: the curve
omega = L / I in the accent. Two points on it: arms out (I = 3.5 kg m^2, omega = 6.28 rad/s) and arms in (I = 1.0
kg m^2, omega = 22.0 rad/s), with an arrow beside the curve from the first to the second (SK_* of _s15_12a.py).
"""

import numpy as np
from _s15_12a import SK_I1, SK_I2, SK_L, SK_W1, SK_W2

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert f"{SK_I1:.1f}" == "3.5" and f"{SK_I2:.1f}" == "1.0"
assert f"{SK_W1:.2f}" == "6.28" and f"{SK_W2:.1f}" == "22.0" and f"{SK_L:.1f}" == "22.0"

ALT = ("A graph of the angular velocity omega in radians per second, from 0 to 25, against the moment of inertia I "
       "in kilogram metres squared, from 0 to 4. A curve in colour falls steeply at small I and flattens at large I. "
       "It is labelled I omega = 22.0. Two points on the curve: arms out at I = 3.5 and omega about 6.3, and arms in "
       "at I = 1.0 and omega = 22. A grey arrow beside the curve goes from the arms out point to the arms in point.")


@figure("s15-12-skater-curve", size=(3.3, 1.95), alt=ALT)
def skater_curve(c):
    f = ph.Frame(c, (0, 4.0), (0, 25.0), box=(0, 0, 2.5, 1.5))
    f.axes("I", r"\omega", r"kg\,m^2", "rad/s", xticks=[0, 1, 2, 3, 4], yticks=[0, 5, 10, 15, 20, 25],
           grid=False,
           over=(0.15, 0.12))
    f.curve(lambda i: SK_L / i, 0.88, 4.0)
    c.label(tuple(f(1.6, SK_L / 1.6)), r"I\omega = 22.0", pos="above right", gap=4.0, color="accent")
    f.point(SK_I1, SK_W1, r=2.2)
    f.point(SK_I2, SK_W2, r=2.2)
    c.text(tuple(f(SK_I1, SK_W1)), "arms out", pos="above", gap=9.0)
    c.text(tuple(f(SK_I2, SK_W2)), "arms in", pos="right", gap=4.0)
    i = np.linspace(SK_I1 - 0.15, SK_I2 + 0.35, 40)
    pts = [tuple(f(x, SK_L / x) + np.array([-0.10, -0.10])) for x in i]
    c.path(pts, color="muted", width=style.VECTOR, arrow="->", smooth=True)
