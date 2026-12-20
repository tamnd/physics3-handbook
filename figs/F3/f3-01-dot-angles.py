"""F3, Chapter 1, fig:vec-dot-angles. The dot product of a (length 2) and b (length 1.5) at four angles.

a.b = 3 cos(theta) = 3, 1.5, 0 and -1.5 at 0, 60, 90 and 120 degrees (asserted). In each small drawing the shaded
segment on the line of a is the component of b along a, b cos(theta), with a dashed line from the tip of b; at 120
degrees it lies behind the tail of a, and at 0 degrees the arrow b is drawn a little above a. Below, a.b against
theta from 0 to 180 degrees, with a dot at each of the four angles. One canvas holds both parts.
"""

import math

import numpy as np
from _f3_01 import pol

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

LA, LB = 2.0, 1.5
ANGLES = (0, 60, 90, 120)
DOT = {th: round(LA * LB * math.cos(math.radians(th)), 9) + 0.0 for th in ANGLES}
assert [DOT[th] for th in ANGLES] == [3.0, 1.5, 0.0, -1.5]
K = 0.55                                        # units of the drawing per unit of length
DX = 2.3                                        # from one small drawing to the next
SHADE = tint("accent", 0.45)

ALT = ("Four small drawings in a row. In each, an arrow a of length 2 points to the right and an arrow b of length "
       "1.5 starts at the same point, at the angle theta: 0, 60, 90 and 120 degrees. A thick shaded segment on the "
       "line of a goes from the common tail to the foot of a dashed line dropped from the tip of b. Under the "
       "drawings the dot product is 3, 1.5, 0 and minus 1.5. At 90 degrees the segment has no length, and at 120 "
       "degrees it lies behind the tail of a. Below, a graph of a dot b against theta from 0 to 180 degrees: a "
       "cosine curve from 3 down to minus 3, with dots at the four angles.")


@figure("f3-01-dot-angles", size=(FULL, 3.1), alt=ALT)
def dots(c):
    for i, th in enumerate(ANGLES):
        o = np.array([i * DX, 0.0])
        a = K * LA * np.array([1.0, 0.0])
        b = K * LB * pol(1, th)
        foot = o + (K * LB * math.cos(math.radians(th)), 0.0)
        if th == 120:
            c.helper(o, foot + (-0.12, 0))
        if th not in (0, 90):
            c.helper(o + b, foot)
            c.right_angle(foot, o + b, o + (1, 0) if th < 90 else o)
        if th != 90:
            c.path([o, foot], color=SHADE, width=5.0)
        c.arrow(o, o + a, label="\\mathbf{a}", pos="below" if th else "right")
        if th == 0:
            c.arrow(o + (0, 0.1), o + b + (0, 0.1), label="\\mathbf{b}", at=0.6, pos="above")
        else:
            c.arrow(o, o + b, label="\\mathbf{b}", pos="above" if th == 90 else "above left")
        if th == 90:
            c.right_angle(o, o + a, o + b)
        elif th:
            c.angle(o, o + a, o + b, label="\\theta", r=12)
        c.point(o, r=1.3)
        c.label(o + (0.55, -0.42), f"\\theta = {th}^\\circ", pos="center")
        c.label(o + (0.55, -0.78), f"\\mathbf{{a}}\\cdot\\mathbf{{b}} = {DOT[th]:g}", pos="center")

    f = ph.Frame(c, (0, 180), (-3.3, 3.3), box=(0.6, -3.95, 7.0, -1.45))
    f.axes("\\theta", "\\mathbf{a}\\cdot\\mathbf{b}", xticks=(0, 60, 90, 120, 180),
           xticklabels=["0^\\circ", "60^\\circ", "90^\\circ", "120^\\circ", "180^\\circ"],
           yticks=(-3, -1.5, 0, 1.5, 3))
    c.segment(f(0, 0), f(180, 0), color="muted", width=style.CTRL)
    f.curve(lambda t: 3 * math.cos(math.radians(t)), label="3\\cos\\theta", at=0.85, pos="above right")
    for th in ANGLES:
        f.point(th, DOT[th], r=2.0)
