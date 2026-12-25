"""A1, Chapter 13, fig:exo-lab-desk (lab:exo-desk-transit). The desk transit: a ball hangs from a V of thread under a
frosted LED bulb and swings across the plane of the V. A phone lies flat below with its light sensor under the bulb.
From the sensor the bulb spans the angle D/H and the ball the angle d/h. Not to scale.

A drawing, with no data. The bulb and the ball are drawn two to three times too wide beside the heights, so that the
angles show.
"""

import numpy as np
from phb.figlib import WIDE, figure, style, tint

import _a1_13 as s

H, D, HB, DB = 7.0, 3.0, 3.9, 1.0
assert DB / HB < D / H          # the ball covers less angle than the bulb, as in the lab

ALT = ("A side view, not to scale. At the top a lamp holds a round bulb of width D, pointing down. A ball of "
       "width d hangs a little below the bulb from the middle of a long thread. The two ends of the thread are "
       "taped to the lamp, one on each side of the bulb, so the thread makes a V that passes just outside the "
       "bulb. At the bottom a phone lies flat on the desk, with its light sensor right under the bulb, at the "
       "height H below it; the ball is at the height h above the sensor. Thin lines from the sensor to the edges"
       " of the bulb and of the ball show the two angles.")


def disc(cx: float, cy: float, r: float, n: int = 120) -> np.ndarray:
    t = np.linspace(0, 2 * np.pi, n)
    return np.stack([cx + r * np.cos(t), cy + r * np.sin(t)], axis=1)


@figure("a1-13-lab-desk", size=(WIDE, 3.4), alt=ALT)
def lab_desk(c):
    y0 = 0.25
    hy, by = y0 + H, y0 + HB
    arm = hy + D / 2 + 0.8
    top = by + DB / 2                                   # the thread holds the ball at its top
    xt = 4.5                                            # the ends of the thread, taped to the lamp
    # each half of the V passes outside the bulb
    gap = abs(xt * (hy - top) - (arm - top) * 0) / np.hypot(xt, arm - top)
    assert gap > D / 2 + 0.08, gap
    c.view(-5.0, 6.0, -0.6, arm + 0.4)
    c.path([(-4.8, 0), (5.8, 0)], color="ink", width=style.AXIS)
    c.polygon([(-1.5, 0), (1.5, 0), (1.5, y0), (-1.5, y0)], fill=tint("ink", 0.8), color="ink", width=0.5)
    c.text((1.6, y0 + 0.05), "phone", pos="above right", size="footnotesize")
    c.text((-0.6, y0 + 0.35), "light sensor", pos="left", size="footnotesize")
    c.path([(-xt - 0.2, arm), (xt + 0.2, arm)], color="ink", width=style.CURVE)
    c.path([(0, arm), (0, hy + D / 2)], color="ink", width=style.CURVE)
    for sgn in (-1, 1):
        c.path([(sgn * xt, arm), (0, top)], color="ink", width=style.CONSTR)     # the V of thread
        c.polygon([(sgn * xt - 0.15, arm - 0.12), (sgn * xt + 0.15, arm - 0.12), (sgn * xt + 0.15, arm + 0.12),
                   (sgn * xt - 0.15, arm + 0.12)], fill=tint("ink", 0.6), color=None)  # the tape
    c.polygon(disc(0, hy, D / 2), fill=tint("accent", 0.75), color="ink", width=0.5)
    c.text((0, hy), "LED bulb", pos="center", size="footnotesize")
    for sgn in (-1, 1):
        c.path([(0, y0), (sgn * D / 2, hy)], color="accent", width=style.CONSTR, dash="dashed")
        c.path([(0, y0), (sgn * DB / 2, by)], color="ink", width=style.CONSTR)
    c.polygon(disc(0, by, DB / 2), fill="ink", color=None)
    c.point((0, y0), color="accent", r=2.2)
    c.text((-1.15, by - 0.1), "ball", pos="left", size="footnotesize")
    c.path([(5.3, y0), (5.3, hy)], color="ink", width=style.CTRL, arrow="<->")
    c.label((5.3, (y0 + hy) / 2), "H", pos="right")
    c.path([(-4.3, y0), (-4.3, by)], color="ink", width=style.CTRL, arrow="<->")
    c.label((-4.3, (y0 + by) / 2), "h", pos="left")
    c.path([(-D / 2, hy + D / 2 + 0.35), (D / 2, hy + D / 2 + 0.35)], color="ink", width=style.CTRL, arrow="<->")
    c.label((D / 2, hy + D / 2 + 0.35), "D", pos="right")
    c.path([(-DB / 2, by + DB / 2 + 0.25), (DB / 2, by + DB / 2 + 0.25)], color="ink", width=style.CTRL,
           arrow="<->")
    c.label((DB / 2, by + DB / 2 + 0.25), "d", pos="right")
    s.not_to_scale(c, (5.8, -0.3), pos="left")
