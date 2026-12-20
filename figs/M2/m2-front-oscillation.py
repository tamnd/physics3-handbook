"""M2, front matter, fig:m2-oscillation. The notation of an oscillation in this book. (a) x(t) = A cos(omega t -
phi) with A = 1, omega = 2 pi (T = 1) and phi = pi/3: the first maximum is at t = phi/omega = 1/6, the next one a
period later at 7/6. (b) The same motion as the real part of the complex number x~ e^{i omega t} = A e^{i(omega t -
phi)}, an arrow of length A that turns counterclockwise at the rate omega; at the moment drawn its angle is
omega t - phi = 50 degrees, and its shadow on the real axis is x(t) = A cos 50 deg = 0.643 A.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

A_, OM, PHI = 1.0, 2 * math.pi, math.pi / 3
T = 2 * math.pi / OM
T_MAX = PHI / OM
assert abs(T - 1) < 1e-12 and abs(T_MAX - 1 / 6) < 1e-12
ANG = math.radians(50)
X_NOW = A_ * math.cos(ANG)
assert abs(X_NOW - 0.643) < 5e-4

ALT = ("Two panels. On the left, a graph of x against t: a cosine curve between plus A and minus A. Its first "
       "peak comes a time phi over omega after t equals zero, and a double arrow between two peaks marks the period "
       "T equals 2 pi over omega. On the right, the complex plane with a circle of radius A. A red arrow of length A "
       "from the origin makes the angle omega t minus phi with the real axis and turns counterclockwise. A dashed "
       "line drops from its tip to the real axis, where a dot marks x of t.")


@figure("m2-front-oscillation", size=(FULL, 1.9), panels=2, share=False, ratios=(1.7, 1.0), alt=ALT)
def oscillation(a, b):
    f = ph.Frame(a, (0, 2.25), (-1.35, 1.35), box=(0, -1.35, 5.4, 1.35))
    f.axes("t", "x", xticks=[0], yticks=[-1, 0, 1], yticklabels=["-A", "0", "A"], grid=False, xat=0)
    f.curve(lambda t: A_ * math.cos(OM * t - PHI), 0, 2.25)
    for tm in (T_MAX, T_MAX + T):
        a.path([f(tm, 0), f(tm, 1)], color="muted", width=style.CONSTR, dash="dashed")
    ph.dimension(a, f(T_MAX, 1.22), f(T_MAX + T, 1.22), label="T = 2\\pi/\\omega")
    ph.dimension(a, f(0, -1.2), f(T_MAX, -1.2))
    a.label(f(T_MAX / 2, -1.2), "\\varphi/\\omega", pos="right", gap=10)
    # (b) the turning arrow
    b.path([(-1.35, 0), (1.45, 0)], color="ink", width=style.AXIS, arrow="->")
    b.path([(0, -1.25), (0, 1.35)], color="ink", width=style.AXIS, arrow="->")
    b.text((1.45, 0), "Re", pos="below")
    b.text((0, 1.35), "Im", pos="left")
    b.circle((0, 0), A_, color="light", width=style.CONSTR)
    tip = (A_ * math.cos(ANG), A_ * math.sin(ANG))
    b.arrow((0, 0), tip, color="accent", width=style.CURVE)
    b.label(tip, "\\tilde{x}\\,e^{i\\omega t}", pos="above right", gap=2)
    b.angle((0, 0), (1, 0), tip, r=16)
    b.label((0.3 * math.cos(ANG / 2), 0.3 * math.sin(ANG / 2)), "\\omega t - \\varphi", pos="right", gap=8)
    b.path([tip, (tip[0], 0)], color="muted", width=style.CONSTR, dash="dashed")
    b.point((X_NOW, 0), color="ink", r=2.2)
    b.label((X_NOW, 0), "x(t)", pos="below", gap=4)
    b.arc((0, 0), 1.18, 70, 110, color="ink", width=style.CTRL, arrow="->")
    b.view(-1.45, 1.75, -1.3, 1.45)
