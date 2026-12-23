"""F4, Chapter 5, fig:lpl-exr-resonance. An undamped oscillator driven at and near its own frequency.

x'' + x = cos(w t) from rest. At w = 1 the transform s/(s^2 + 1)^2 has double poles at +-i, and x = (t/2) sin t
(accent), inside the envelope +-t/2 (ink, dashed). At w = 1.2, x = (cos t - cos 1.2t)/0.44 (ink, solid): beats that
never pass 2/0.44 = 4.545 (asserted). Both are checked against an RK4 integration at t = 40 (to 1e-6).
"""

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

T = np.linspace(0, 40, 2001)
XR = T * np.sin(T) / 2
XB = (np.cos(T) - np.cos(1.2 * T)) / 0.44
assert float(np.abs(XB).max()) <= 2 / 0.44 + 1e-12


def rk4(w, tend, n):
    def f(t, y):
        return np.array([y[1], -y[0] + np.cos(w * t)])
    h = tend / n
    y, t = np.array([0.0, 0.0]), 0.0
    for _ in range(n):
        k1 = f(t, y)
        k2 = f(t + h / 2, y + h / 2 * k1)
        k3 = f(t + h / 2, y + h / 2 * k2)
        k4 = f(t + h, y + h * k3)
        y, t = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4), t + h
    return y[0]


assert abs(rk4(1.0, 40.0, 40000) - XR[-1]) < 1e-6 and abs(rk4(1.2, 40.0, 40000) - XB[-1]) < 1e-6

ALT = ("A graph of the displacement against time from 0 to 40. A coloured oscillation grows steadily inside two "
       "dashed straight lines that open from 0 to plus and minus 20. A dark oscillation swells to about 4.5 and "
       "shrinks again, in beats, and never grows past that.")


@figure("f4-05-exr-resonance", size=(WIDE, 1.9), alt=ALT)
def exr_resonance(c):
    f = ph.Frame(c, (0, 40), (-21, 21), box=(0, 0, 3.4, 1.65))
    f.axes("t", "x", xticks=[0, 10, 20, 30, 40], yticks=[-20, -10, 0, 10, 20], grid=False, xat=-21)
    c.path([f(0, 0), f(40, 0)], color="light", width=style.GRID)
    for s in (1, -1):
        f.curve((T, s * T / 2), color="ink", width=style.CTRL, dash="dashed")
    f.curve((T, XB), color="ink", width=style.VECTOR)
    f.curve((T, XR), color="accent", width=style.CURVE)
    c.label(f(31, 17), "\\omega = 1", pos="left", size="small", color="accent")
    c.label(f(40.6, 0), "\\omega = 1.2", pos="right", size="small")
