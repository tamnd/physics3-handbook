"""M2, Chapter 6, fig:weq-opening. A pulse on a long soft spring (a slinky) on the floor, in eight frames.

The spring of _m2_06 (V_SOFT = 8.94 m/s) is drawn to scale over 4 m, with the frames 0.05 s apart, so the pulse moves
0.447 m from one frame to the next. The pulse is a smooth bump of half-width 0.25 m and height 0.15 m that moves to +x
without a change of shape (it is computed from y = f(x - vt), the result of sec:weq-dalembert). The marked coil at
x = 2.4 m moves up and comes back down; it does not move along the spring.
"""

import numpy as np

from _m2_06 import V_SOFT, gauss

from phb.figlib import FULL, figure, style

ALT = ("Eight frames of a long spring on a floor, one under the other, with time growing downward in steps of delta "
       "t. A smooth bump on the spring moves from left to right by the same distance in each step and keeps its "
       "shape. One coil in the middle is marked with a dot. The dot stays at the same place along the spring; it "
       "rises when the bump passes under it and falls back after.")

L, W, H, DT, X0, XM = 4.0, 0.25, 0.15, 0.05, 0.55, 2.4
ROW = 0.36


@figure("m2-06-opening", size=(FULL, 3.2), alt=ALT)
def opening(c):
    xs = np.linspace(0, L, 400)
    coils = np.arange(0.04, L, 0.08)
    for i in range(8):
        y0 = -i * ROW
        xc = X0 + V_SOFT * DT * i
        ys = y0 + H * gauss(xs - xc, W)
        c.path(list(zip(xs, ys)), color="ink", width=1.6)
        yc = y0 + H * gauss(coils - xc, W)
        for xq, yq in zip(coils, yc):
            c.segment((xq, yq - 0.035), (xq, yq + 0.035), color="ink", width=0.5)
        c.point((XM, y0 + H * float(gauss(XM - xc, W))), r=2.4, color="accent")
        c.segment((-0.05, y0), (0, y0), color="muted", width=style.CONSTR)
        c.label((-0.08, y0 + 0.02), "0" if i == 0 else ("\\Delta t" if i == 1 else f"{i}\\Delta t"), pos="left")
        c.segment((XM, y0 - 0.06), (XM, y0 + 0.24), color="muted", width=style.CONSTR, dash="dotted")
    yb = -7 * ROW - 0.25
    c.segment((L - 1.0, yb), (L, yb), color="ink", width=0.8)
    for xq in (L - 1.0, L):
        c.segment((xq, yb - 0.04), (xq, yb + 0.04), color="ink", width=0.8)
    c.label((L - 0.5, yb), "1\\ \\mathrm{m}", pos="below")
    c.label((-0.08, 0.30), "t", pos="left")
    c.text((XM, 0.32), "marked coil", pos="above")
