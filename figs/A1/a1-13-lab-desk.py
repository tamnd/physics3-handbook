"""A1, Chapter 13, fig:exo-lab-desk (lab:exo-desk-transit). The desk transit: a ball on a thread swings under a frosted
LED bulb, and a phone lies flat below with its light sensor under the bulb. From the sensor the bulb spans the angle
D/H and the ball the angle d/h. Not to scale.

A drawing, with no data. The bulb and the ball are drawn two to three times too wide beside the heights, so that the
angles show.
"""

import numpy as np
from phb.figlib import WIDE, figure, style, tint

import _a1_13 as s

H, D, HB, DB = 7.0, 3.0, 3.9, 1.0
assert DB / HB < D / H          # the ball covers less angle than the bulb, as in the lab

ALT = ("A side view, not to scale. At the top a lamp arm holds a round bulb of width D, pointing down. A thread "
       "hangs from the arm to a ball of width d, a little below the bulb. At the bottom a phone lies flat on the "
       "desk, with its light sensor right under the bulb, at the height H below it; the ball is at the height h "
       "above the sensor. Thin lines from the sensor to the edges of the bulb and of the ball show the two angles.")


def disc(cx: float, cy: float, r: float, n: int = 120) -> np.ndarray:
    t = np.linspace(0, 2 * np.pi, n)
    return np.stack([cx + r * np.cos(t), cy + r * np.sin(t)], axis=1)


@figure("a1-13-lab-desk", size=(WIDE, 3.4), alt=ALT)
def lab_desk(c):
    y0 = 0.25
    hy, by = y0 + H, y0 + HB
    arm = hy + D / 2 + 0.8
    c.view(-4.6, 5.2, -0.6, arm + 0.4)
    c.path([(-4.4, 0), (5.0, 0)], color="ink", width=style.AXIS)
    c.polygon([(-1.5, 0), (1.5, 0), (1.5, y0), (-1.5, y0)], fill=tint("ink", 0.8), color="ink", width=0.5)
    c.text((1.6, y0 / 2), "phone", pos="right", size="footnotesize")
    c.text((-0.3, y0 + 0.2), "light sensor", pos="above left", size="footnotesize")
    c.path([(-4.0, arm), (0, arm), (0, hy + D / 2)], color="ink", width=style.CURVE)
    c.path([(-2.0, arm), (-DB / 2, by)], color="ink", width=style.CONSTR)          # the thread, behind the bulb
    c.polygon(disc(0, hy, D / 2), fill=tint("accent", 0.75), color="ink", width=0.5)
    c.text((-D / 2 - 0.15, hy), "LED bulb", pos="left", size="footnotesize")
    for sgn in (-1, 1):
        c.path([(0, y0), (sgn * D / 2, hy)], color="accent", width=style.CONSTR, dash="dashed")
        c.path([(0, y0), (sgn * DB / 2, by)], color="ink", width=style.CONSTR)
    c.polygon(disc(0, by, DB / 2), fill="ink", color=None)
    c.point((0, y0), color="accent", r=2.2)
    c.text((-1.3, by - 0.35), "ball", pos="left", size="footnotesize")
    c.path([(3.2, y0), (3.2, hy)], color="ink", width=style.CTRL, arrow="<->")
    c.label((3.2, (y0 + hy) / 2), "H", pos="right")
    c.path([(-3.0, y0), (-3.0, by)], color="ink", width=style.CTRL, arrow="<->")
    c.label((-3.0, (y0 + by) / 2), "h", pos="left")
    c.path([(-D / 2, hy + D / 2 + 0.35), (D / 2, hy + D / 2 + 0.35)], color="ink", width=style.CTRL, arrow="<->")
    c.label((D / 2, hy + D / 2 + 0.35), "D", pos="right")
    c.path([(-DB / 2, by + DB / 2 + 0.25), (DB / 2, by + DB / 2 + 0.25)], color="ink", width=style.CTRL,
           arrow="<->")
    c.label((DB / 2, by + DB / 2 + 0.25), "d", pos="right")
    s.not_to_scale(c, (1.0, 2.0), pos="right")
