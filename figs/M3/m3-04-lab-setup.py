"""M3, Chapter 4, fig:noe-lab-setup. The set-up of @sec:noe-hoop-lab, not to scale, in units of the radius of the
hoop. (a) As the phone sees it: a wire hoop on a shank in a drill, inside a clear box, with a bead resting at 55
degrees from the bottom. (b) From above: the phone at the distance D, level with the centre; the hoop turned by 30
degrees from facing the phone; the circle that the bead runs round; the plane through the axis square to the
camera."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TH = math.radians(55.0)
B = np.array([math.sin(TH), -math.cos(TH)])
PHI = math.radians(30.0)
ALT = ("Two sketches. (a) A drill at the top holds a straight shank with a tape flag; the shank ends in a wire "
       "circle inside a clear box. A dashed vertical axis runs through the circle. A bead sits on the right of the "
       "circle, below the centre, at the angle theta from the bottom. (b) Seen from above, a phone at the bottom "
       "looks up at the axis a distance D away. The hoop is a line through the axis, turned 30 degrees; the bead "
       "runs round a dashed circle about the axis; a dotted line through the axis, square to the phone, is the "
       "plane where the bead must be when a frame is read.")


@figure("m3-04-lab-setup", size=(FULL, 2.8), panels=2, share=False, alt=ALT)
def lab_setup(a, b):
    # (a) front view
    a.polygon([(-1.35, -1.3), (1.35, -1.3), (1.35, 1.2), (-1.35, 1.2)], color="muted", fill=None,
              width=style.CTRL)
    a.polygon([(-0.3, 1.45), (0.3, 1.45), (0.3, 2.05), (-0.3, 2.05)], color="ink", fill="light", width=style.CTRL)
    a.polygon([(-0.12, 1.3), (0.12, 1.3), (0.12, 1.45), (-0.12, 1.45)], color="ink", fill="muted",
              width=style.CTRL)
    a.segment((0, 1.3), (0, 1.0), color="ink", width=1.4)
    a.segment((0, 1.0), (0, -1.3), color="muted", width=style.CONSTR, dash="dashed")
    a.polygon([(0, 1.12), (0.18, 1.08), (0, 1.04)], color="series2", fill="series2", width=style.CONSTR)
    a.circle((0, 0), 1.0, color="ink", width=1.4)
    a.segment((0, 0), B, color="muted", width=style.CONSTR)
    ph.particle(a, B, color="series1", r=3.0)
    a.arc((0, 0), 0.35, 270, 270 + math.degrees(TH), color="series2", width=style.CTRL)
    a.label(0.35 * np.array([math.sin(TH / 2), -math.cos(TH / 2)]), r"\theta", pos="below", gap=2, color="series2")
    a.label(0.5 * B, "R", pos="above left", gap=2)
    a.label(B, "bead", pos="right", gap=4, color="series1")
    a.label((0.3, 1.75), "drill", pos="right", gap=3)
    a.label((0.18, 1.08), "flag", pos="right", gap=2, color="series2")
    a.label((-1.35, -1.0), "clear box", pos="right", gap=3, color="mutedtext")
    a.caption = "as the phone sees it"
    # (b) from above
    u = np.array([math.cos(PHI), math.sin(PHI)])
    b.segment((-1.5, 0), (1.5, 0), color="muted", width=style.CONSTR, dash="dotted")
    b.circle((0, 0), math.sin(TH), color="series1", width=style.CTRL, dash="dashed")
    b.segment(-u, u, color="ink", width=1.4)
    ph.particle(b, math.sin(TH) * u, color="series1", r=3.0)
    b.circle((0, 0), 0.05, color="ink", width=style.CTRL, fill="white")
    b.polygon([(-0.2, -3.0), (0.2, -3.0), (0.2, -2.75), (-0.2, -2.75)], color="ink", fill="light",
              width=style.CTRL)
    b.segment((0, -2.75), (0, -0.05), color="muted", width=style.CONSTR, dash="dashed")
    ph.dimension(b, (-1.3, -2.75), (-1.3, 0), "D")
    b.label((0.2, -2.88), "phone", pos="right", gap=3)
    b.label(u, "hoop", pos="right", gap=3)
    b.label((1.5, 0), "square to the camera", pos="below left", gap=3, color="mutedtext")
    b.caption = "from above"
