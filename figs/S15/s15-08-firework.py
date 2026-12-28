"""S15, Chapter 8, fig:cmo-firework (ex:cmo-shell), with no air drag. A shell launched at 20 m/s at 60 degrees would
land at R = 35.3 m. At the top of its path, at R/2, it bursts into two equal parts: one stops and falls straight
down, and the other flies on at twice the speed of the shell. The parabola of the centre of mass in the accent, the
paths of the parts dashed. The two parts are drawn at three times after the burst, with the centre of mass halfway
between them on the parabola; at the last time both parts land, at R/2 and 3R/2, and the centre of mass at R.
"""

import numpy as np

from _s15_08b import SH_H, SH_R, SH_TT, SH_VB, SH_VX, SH_VY, SH_XTOP, G, shell_at

from phb.figlib import figure
from phb.figlib import physics as ph
from phb.figlib import style

TAUS = (0.7, 1.3, SH_TT)       # the times after the burst at which the parts are drawn
assert abs(SH_VB - 2 * SH_VX) < 1e-12

ALT = ("A side view of flat ground with a tall parabola in the accent colour, from the launch point to a point "
       "marked R on the ground. The word burst stands at its top, above the point marked R/2. From the top a dashed "
       "line drops straight down to R/2, and a dashed curve, wider than the parabola, goes down to the point marked "
       "3R/2. Three times after the burst are drawn: at each, a dot on the straight drop and a dot at the same height "
       "on the wide curve are joined by a thin line, and a centre of mass sign sits halfway between them, on the "
       "parabola. At the last time the dots are on the ground at R/2 and 3R/2, and the sign is on the ground at R.")


@figure("s15-08-firework", size=(5.2, 1.85), alt=ALT)
def fig(c):
    ph.ground(c, -1.5, 1.5 * SH_R + 2.0, 0.0, depth=0.7, gap=1.1)
    t = np.linspace(0.0, 2 * SH_TT, 161)
    c.curve(np.stack([SH_VX * t, SH_VY * t - 0.5 * G * t * t], axis=1))
    tau = np.linspace(0.0, SH_TT, 81)
    c.path([(SH_XTOP, SH_H), (SH_XTOP, 0.0)], color="muted", width=style.CTRL, dash="dashed")
    c.path(np.stack([SH_XTOP + SH_VB * tau, SH_H - 0.5 * G * tau * tau], axis=1), color="muted",
           width=style.CTRL, dash="dashed")
    c.point((SH_XTOP, SH_H), r=2.0)
    c.text((SH_XTOP, SH_H + 0.4), "burst", pos="above")
    for k in TAUS:
        (xa, ya), (xb, yb) = shell_at(SH_TT + k)
        c.path([(xa, ya), (xb, yb)], color="ink", width=style.CONSTR)
        c.point((xa, ya), r=2.0)
        c.point((xb, yb), r=2.0)
        ph.cm_mark(c, ((xa + xb) / 2, (ya + yb) / 2), r=0.75)
    for x, words in ((SH_XTOP, "R/2"), (SH_R, "R"), (1.5 * SH_R, "3R/2")):
        c.label((x, -0.8), words, pos="below", gap=2)
