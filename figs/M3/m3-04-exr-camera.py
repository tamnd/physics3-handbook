"""M3, Chapter 4, fig:noe-exr-camera. The hoop of @exr:noe-hoop-camera seen from above, not to scale: radius 0.12 m,
the bead at 50 degrees, so 0.092 m from the axis. As the hoop turns the bead goes round a circle of that radius;
the phone is 0.80 m from the axis. A frame with the bead at its nearest gives 43 degrees, at its farthest 55."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

R, TH, D = 0.12, math.radians(50), 0.80
RHO = R * math.sin(TH)
DEPTH = R * math.cos(TH)
near = math.degrees(math.acos(DEPTH * D / (D - RHO) / R))
far = math.degrees(math.acos(DEPTH * D / (D + RHO) / R))
assert abs(RHO - 0.092) < 0.0005 and round(near) == 43 and round(far) == 55
# Not to scale: the drawing shortens the distance to the phone to 0.36 m.
DS = 0.36
CAM = np.array([0.0, -DS])
ALT = ("A view from above. A small circle round the axis of the hoop is the path of the bead as the hoop turns. "
       "Below it, at a distance D, is the phone. Two lines of sight run from the phone to the nearest and the "
       "farthest points of the circle. A line through the axis, square to the line of sight, marks the plane in "
       "which the hoop itself serves as the scale.")


@figure("m3-04-exr-camera", size=(FULL * 0.8, 2.4), alt=ALT)
def camera(a):
    a.segment((-0.20, 0), (0.20, 0), color="muted", width=style.CONSTR, dash="dashed")
    a.text((0.20, 0), "plane of the axis", pos="above left")
    a.circle((0, 0), RHO, color="series1", width=style.CTRL, dash="dashed")
    a.segment((-R, 0), (R, 0), color="ink", width=style.CURVE)
    a.point((0, 0), color="ink", r=1.6)
    a.text((-R, 0), "hoop", pos="below left")
    a.point((0, -RHO), color="series1", r=2.0)
    a.point((0, RHO), color="series1", r=2.0, hollow=True)
    a.text((0, -RHO), "nearest", pos="right")
    a.text((0, RHO), "farthest", pos="above right")
    a.rounded_rect(-0.035, -DS - 0.018, 0.035, -DS, 0.006, color="ink", width=style.VECTOR, fill="white")
    a.text((0.035, -DS - 0.009), "phone", pos="right")
    for p in ((0, -RHO), (RHO, 0), (-RHO, 0)):
        a.segment(CAM, p, color="muted", width=style.CONSTR)
    ph.dimension(a, (0, -DS), (0, 0), "D", offset=-0.28)
