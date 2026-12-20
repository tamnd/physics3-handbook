"""M2, Chapter 7, fig:trw-opening. A pulse on a light rope reaches a heavy soft spring (a slinky), in six frames.

The rope and the spring are under one tension, and the spring has 16 times the mass per length of the rope, so its
impedance is 4 times as large and its waves are 4 times as slow. The frames are computed from the exact solution of
_m2_07.join with Z2/Z1 = 4 and v2/v1 = 1/4: the reflected pulse has R = -0.6 of the height, upside down, and the
transmitted pulse has T = 0.4 of the height and a quarter of the width. They are not a video.
"""

import numpy as np

from _m2_07 import join, r_coef, t_coef

from phb.figlib import FULL, figure, style

ALT = ("Six frames of a rope on the left joined at a knot to a slinky on the right, one under the other, with time "
       "growing downward. In the first frames an upward pulse on the rope moves right toward the knot. In the last "
       "frames a smaller pulse that is upside down moves back to the left on the rope, and a still smaller and "
       "narrower upward pulse moves slowly to the right on the slinky.")

ZR, VR = 4.0, 0.25                      # Z2/Z1 and v2/v1
H, W, ROW = 0.32, 0.30, 0.50
TIMES = (-3.0, -1.8, -0.6, 0.3, 1.5, 2.7)
XL, XR = -3.6, 1.6

assert abs(r_coef(1, ZR) + 0.6) < 1e-12 and abs(t_coef(1, ZR) - 0.4) < 1e-12


@figure("m2-07-opening", size=(FULL, 3.3), alt=ALT)
def opening(c):
    xs = np.concatenate([np.linspace(XL, -1e-6, 600), np.linspace(1e-6, XR, 400)])
    coils = np.arange(0.03, XR, 0.06)
    for i, t in enumerate(TIMES):
        y0 = -i * ROW
        ys = y0 + H * join(xs, t, 1.0, ZR, 1.0, VR, p=lambda s: np.exp(-(s / W) ** 2))
        left = xs < 0
        c.path(list(zip(xs[left], ys[left])), color="ink", width=1.4)
        c.path(list(zip(xs[~left], ys[~left])), color="ink", width=0.6)
        yc = y0 + H * join(coils, t, 1.0, ZR, 1.0, VR, p=lambda s: np.exp(-(s / W) ** 2))
        for xq, yq in zip(coils, yc):
            c.segment((xq, yq - 0.06), (xq, yq + 0.06), color="ink", width=0.6)
        c.point((0, y0 + H * float(join(np.array([-1e-6]), t, 1.0, ZR, 1.0, VR,
                                          p=lambda s: np.exp(-(s / W) ** 2))[0])), r=2.2, color="accent")
        c.label((XL - 0.08, y0), "t_{%d}" % (i + 1), pos="left")
    c.segment((0, 0.45), (0, -5 * ROW - 0.25), color="muted", width=style.CONSTR, dash="dotted")
    c.text((-1.8, 0.42), "rope", pos="above")
    c.text((0.8, 0.42), "slinky", pos="above")
    c.text((0, 0.42), "knot", pos="above", color="accent")
