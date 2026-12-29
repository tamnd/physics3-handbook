"""S15, Chapter 10, fig:rot-disc (ex:rot-record), the still of the moving figure rot-disc. A record of radius 12 cm
seen from above, turning clockwise at 33 1/3 rpm (3.49 rad/s). Points 4, 8 and 12 cm from the axis, on three radii,
with their velocities along the tangents: 0.14, 0.28 and 0.42 m/s. The arrows are to scale with each other. The start
numbers of rot-disc are _s15_10b.REC_*.
"""

import math

import numpy as np

from _s15_10b import REC_R, REC_RADII, REC_V, axis_mark, turn_arrow, unit

from phb.figlib import figure, style

assert [f"{v:.2f}" for v in REC_V] == ["0.14", "0.28", "0.42"]

K = 0.24                      # units of the drawing (m) per m/s of speed
ANGLES = (90.0, -30.0, 210.0)  # the radius of each point, degrees
POS = (0.0, 150.0, 150.0)       # where each speed label sits, degrees from the tip

ALT = ("A disc seen from above, with a small shaded circle at its centre and the axis marked by a small circle "
       "with a dot. A curved arrow outside the disc shows a clockwise turn, marked omega. Three dots sit on three "
       "dashed radii: one near the centre, one halfway out and one on the edge. From each dot an arrow points "
       "along the tangent, in the direction of the turn, at right angles to its radius. The arrows grow with the "
       "distance from the centre and are marked 0.14 m/s, 0.28 m/s and 0.42 m/s.")


@figure("s15-10-disc", size=(3.0, 2.3), alt=ALT)
def disc(c):
    o = np.zeros(2)
    c.circle((0.0, 0.0), REC_R, color="ink", width=style.CURVE, fill="light")
    c.circle((0.0, 0.0), 0.03, color="muted", width=style.CTRL, fill="white")
    axis_mark(c, o, 0.006)
    turn_arrow(c, o, 0.15, 25.0, 70.0, ccw=False)
    c.label(tuple(0.15 * unit(47.5)), r"\omega", pos=47.5, gap=3)
    for r, v, a, p in zip(REC_RADII, REC_V, ANGLES, POS):
        q = r * unit(a)
        c.path([tuple(0.008 * unit(a)), tuple(q)], color="muted", width=style.CTRL, dash="dashed")
        tip = q + K * v * unit(a - 90.0)
        c.arrow(tuple(q), tuple(tip), color="accent", width=style.CURVE)
        c.point(tuple(q))
        c.label(tuple(tip), rf"{v:.2f}\,\mathrm{{m/s}}", pos=a - 90.0 if r == REC_R else p, gap=3)
