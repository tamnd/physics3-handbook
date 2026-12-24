"""S15, Chapter 4, fig:cen-same-height (sec:cen-choosing). Two smooth ramps, each 1.0 m high, at 30 and 60 degrees
(SH_* of _s15_04b.py), drawn to the same scale side by side, each rising to the left with a small block at its top.
At the foot of each, an open arrow marks the same speed, 4.43 m/s (sqrt(2 g h) = 4.4294 m/s); below each, the time
of the slide, 2 L / v: 0.90 s along the 2.0 m of the gentle ramp and 0.52 s along the 1.15 m of the steep one.
"""

import math

from _s15_03a import open_arrow
from _s15_04b import SH_ANGLES, SH_H, SH_TIME, SH_V

from phb.figlib import figure, style
from phb.figlib import physics as ph

FEET = (1.9, 3.55)             # the feet of the two ramps
assert f"{SH_V:.2f}" == "4.43" and [f"{t:.2f}" for t in SH_TIME] == ["0.90", "0.52"] and SH_H == 1.0

ALT = ("Two smooth ramps of the same height, 1.0 m, side by side on the same floor, each rising to the left with a "
       "small block at its top. The left ramp is gentle, at 30 degrees, and long; the right ramp is steep, at 60 "
       "degrees, and short. At the foot of each an open arrow points to the right, marked 4.43 m/s on both. Below "
       "the left ramp is written t = 0.90 s, and below the right ramp t = 0.52 s.")


@figure("s15-04-same-height", size=(5.0, 1.9), alt=ALT)
def same_height(c):
    ph.ground(c, -0.45, FEET[1] + 0.85, 0.0)
    for xf, th, t in zip(FEET, SH_ANGLES, SH_TIME, strict=True):
        ct, st = math.cos(math.radians(th)), math.sin(math.radians(th))
        x0 = xf - SH_H / st * ct
        c.path([(x0, SH_H), (xf, 0.0), (x0, 0.0)], color="ink", width=style.CURVE, closed=True, fill="muted!20")
        c.arc((xf, 0.0), 0.3, 180 - th, 180, color="ink", width=style.CTRL)
        a = math.radians(180 - th / 2)
        c.label((xf + 0.36 * math.cos(a), 0.36 * math.sin(a)), f"{th:.0f}^\\circ", pos="left", gap=1)
        tv, nv = (ct, -st), (st, ct)
        p = (x0 + 0.12 * tv[0], SH_H + 0.12 * tv[1])
        w, h = 0.16, 0.11
        pts = [(p[0] + u * tv[0] + v * nv[0], p[1] + u * tv[1] + v * nv[1]) for u, v in
               ((0.0, 0.0), (w, 0.0), (w, h), (0.0, h))]
        c.path(pts, color="ink", width=style.CURVE, closed=True, fill="muted")
        open_arrow(c, (xf + 0.08, 0.14), (xf + 0.62, 0.14), w=0.03, head=0.11)
        c.label((xf + 0.35, 0.2), r"4.43\,\mathrm{m/s}", pos="above", gap=2)
        ph.dimension(c, (x0 - 0.16, 0.0), (x0 - 0.16, SH_H), r"1.0\,\mathrm{m}")
        c.label(((x0 + xf) / 2, -0.2), f"t = {t:.2f}\\,\\mathrm{{s}}", pos="below", gap=2)
