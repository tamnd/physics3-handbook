"""M2, Chapter 12, fig:itf-far-intensity. The intensity far from the two speakers of the first worked example
(d = 1.00 m, 680 Hz in phase, lambda = 0.5044 m) against the angle theta from the perpendicular bisector:
I/I1 = 4 cos^2(pi d sin(theta)/lambda). Loud (4 I1) at 0 and +-30.3 degrees, quiet (0) at +-14.6 and +-49.2
degrees. The dashed grey line is 2 I1, the sum of the intensities of the two sources."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_12d import D_EX, LAM_EX, far_intensity

ALT = ("A graph of the intensity over I1 against the angle theta from minus 90 to 90 degrees. The curve is 4 at 0 "
       "degrees, falls to 0 at 14.6 degrees, rises to 4 at 30.3 degrees, falls to 0 at 49.2 degrees and rises "
       "again toward the edge, the same on the negative side. A dashed grey line at 2 marks the sum of the two "
       "intensities. Rings on the axis mark the four quiet angles.")

QUIET = [math.degrees(math.asin((n + 0.5) * LAM_EX / D_EX)) for n in (0, 1)]
LOUD = [math.degrees(math.asin(LAM_EX / D_EX))]
assert [round(q, 1) for q in QUIET] == [14.6, 49.2] and round(LOUD[0], 1) == 30.3


@figure("m2-12-far-intensity", size=(FULL, 2.3), aspect="auto", alt=ALT)
def far(c):
    f = ph.Frame(c, (-90, 90), (0, 4.4), box=(0, 0, 6.6, 2.6))
    f.axes("\\theta", "I/I_1", xticks=[-90, -60, -30, 0, 30, 60, 90], yticks=[0, 1, 2, 3, 4], grid=False,
           xticklabels=["-90^\\circ", "-60^\\circ", "-30^\\circ", "0", "30^\\circ", "60^\\circ", "90^\\circ"])
    c.path([f(-90, 2), f(90, 2)], color="muted", width=style.CTRL, dash="dashed")
    ths = np.linspace(-90, 90, 1201)
    f.curve((ths, far_intensity(np.radians(ths), D_EX, LAM_EX)))
    for q in QUIET:
        for s in (-1, 1):
            f.point(s * q, 0, hollow=True, r=2.4)
        c.label(f(q, 0), f"{q:.1f}^\\circ", pos="below", gap=4)
    for l in LOUD:
        for s in (-1, 1):
            f.point(s * l, 4, color="accent", r=2.2)
    c.label(f(LOUD[0], 4), f"{LOUD[0]:.1f}^\\circ", pos="right", gap=4)
    f.point(0, 4, color="accent", r=2.2)
