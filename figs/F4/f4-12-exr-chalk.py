"""F4, Chapter 12, fig:tns-exr-chalk. Two ways to break a stick of chalk, seen from the side.

(a) Bent: curved arrows at the ends turn them down, so the top of the stick is pulled along its length, and the
break runs straight across. (b) Twisted: arrows round the axis at the two ends turn them opposite ways, and the
break runs along a spiral at 45 degrees to the length, solid on the near side and dashed on the far side. The stick is
2.0 units long and 0.30 units thick; the spiral is x = R phi, y = R sin phi with R = 0.15, which leaves the middle
at 45 degrees.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style, tint

L, R = 1.0, 0.15

ALT = ("Two sticks of chalk seen from the side. (a) Curved arrows at the two ends turn them downward, bending the "
       "stick; a break runs straight across the middle. (b) Arrows round the stick at the two ends turn them opposite "
       "ways, twisting the stick; the break runs across it at 45 degrees on the near side and comes back on the far "
       "side, a spiral.")


def stick(c):
    c.rounded_rect(-L, -R, L, R, 0.04, color="ink", width=style.CTRL, fill=tint("ink", 0.9))


@figure("f4-12-exr-chalk", size=(WIDE, 1.5), panels=2, alt=ALT)
def chalk(a, b):
    stick(a)
    a.path([(0, -R), (0, R)], color="accent", width=style.CURVE)
    a.arc((-L, 0), 0.32, 110, 250, color="ink", width=style.CTRL, arrow="->")
    a.arc((L, 0), 0.32, -70, 70, color="ink", width=style.CTRL, arrow="<-")
    a.caption = "bent"

    stick(b)
    phi = np.linspace(-math.pi / 2, math.pi / 2, 41)
    b.path(np.stack([R * phi, R * np.sin(phi)], axis=1), color="accent", width=style.CURVE)
    phi = np.linspace(math.pi / 2, 3 * math.pi / 2, 41)
    b.path(np.stack([R * phi, R * np.sin(phi)], axis=1), color="accent", width=style.CTRL, dash="dashed")
    u = np.radians(np.linspace(-110, 110, 41))
    for x0, k in ((-0.85, 1), (0.85, -1)):
        b.path(np.stack([x0 + 0.07 * np.cos(u), 0.3 * np.sin(k * u)], axis=1), color="ink", width=style.CTRL,
               arrow="->")
    b.caption = "twisted"
