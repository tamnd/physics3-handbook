"""F4, Chapter 6, fig:pde-boundary-kinds. The three kinds of boundary condition at an end x = 0 of a body.

Each panel draws a profile u(x) inside the body, x >= 0 (accent), with the face x = 0 as the vertical axis. (a) A
value: u = 0.3 + 1.2 x - 0.6 x^2, its value 0.3 at the face given (dot). (b) A flux: u = 0.4 + 0.6 x^2, its slope
at the face given, here zero, an insulated face (dashed flat tangent). (c) A mix: u = 0.3 + 0.6 x + 0.1 x^2 with
the air at u_a = 0 outside; k u'(0) = h (u(0) - u_a) with k/h = 0.5 (asserted), so the tangent at the face (dashed)
reaches u_a at the distance k/h outside, marked by a brace.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X = np.linspace(0.0, 1.0, 101)
UA = [0.3 + 1.2 * X - 0.6 * X ** 2, 0.4 + 0.6 * X ** 2, 0.3 + 0.6 * X + 0.1 * X ** 2]
KH = 0.3 / 0.6
assert KH == 0.5 and abs((UA[2][1] - UA[2][0]) / 0.01 - 0.601) < 1e-9

ALT = ("Three small graphs of a profile u against the depth x into a body, with the face of the body at the "
       "vertical axis. (a) The curve starts from a dot on the face at a given height and rises: the value at the "
       "face is given. (b) The curve leaves the face flat, along a dashed level line, and rises: the slope at the "
       "face is given, here zero. (c) The curve leaves the face with some slope; a dashed line continues that slope "
       "out of the body and meets the axis, the level of the air, a short distance outside, marked k over h by a "
       "brace.")


@figure("f4-06-boundary-kinds", size=(FULL, 1.55), panels=3, share=False, alt=ALT)
def kinds(a, b, c):
    for i, (p, cap) in enumerate(zip((a, b, c), ("value", "flux", "mixed"))):
        f = ph.Frame(p, (-0.7, 1.0), (0, 1.0), box=(0, 0, 1.6, 1.25))
        f.axes("x", "u", xticks=[], yticks=[], grid=False, yat=0.0)
        f.curve((X, UA[i]), color="accent", width=style.CURVE)
        p.caption = cap
        if i == 0:
            f.point(0.0, 0.3, r=1.8)
            p.label(f(0.0, 0.3), "u = u_0", pos="left", size="small", gap=3)
        elif i == 1:
            p.path([f(-0.45, 0.4), f(0.45, 0.4)], color="ink", width=style.CTRL, dash="dashed")
            p.label(f(0.05, 0.4), "\\partial u/\\partial x = 0", pos="below right", size="small", gap=2)
        else:
            p.path([f(-KH, 0.0), f(0.25, 0.3 + 0.6 * 0.25)], color="ink", width=style.CTRL, dash="dashed")
            p.brace(f(0.0, 0.0), f(-KH, 0.0), "k/h", size="small")
            p.text(f(-0.42, 0.75), "air", pos="center", size="small")
            p.label(f(-0.7, 0.0), "u_\\mathrm{a}", pos="left", size="small", gap=2)
