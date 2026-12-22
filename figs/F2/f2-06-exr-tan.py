"""F2, Chapter 6, fig:prp-exr-tan (exr:prp-tan-steps). The curve y = tan theta from 0 to 88 degrees, with dots on it
at 60, 70, 80 and 88 degrees. A dotted line drops from each dot to the horizontal axis, where a band from theta - 0.5
to theta + 0.5 degree is drawn. No step values or law values are printed; the asserts keep the curve inside the frame
and the bands apart.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ANGLES, U = (60, 70, 80, 88), 0.5
YMAX = 31.0


def tan(t):
    return math.tan(math.radians(t))


assert tan(88) < YMAX
assert all(b - a > 2 * U for a, b in zip(ANGLES, ANGLES[1:]))

ALT = ("A plot of y = tan theta against theta from 0 to 88 degrees, with y from 0 to 30. The curve stays low and "
       "nearly straight up to about 45 degrees and then rises ever more steeply. Dots on the curve at 60, 70, 80 and "
       "88 degrees, each with a dotted line down to the horizontal axis, where a short band from half a degree below "
       "to half a degree above the angle is drawn.")


@figure("f2-06-exr-tan", size=(WIDE, 2.2), alt=ALT)
def exr_tan(c):
    f = ph.Frame(c, (0, 90), (0, YMAX), box=(0, 0, 3.2, 2.0))
    f.axes(r"\theta", "y", r"{}^\circ", "", xticks=(0, 30, 60, 70, 80, 88), yticks=(0, 10, 20, 30), grid=False,
           over=0.08)
    f.curve(tan, 0, 88, color="ink", width=style.CURVE)
    for t in ANGLES:
        c.segment(f(t, 0), f(t, tan(t)), color="muted", width=style.CTRL, dash="dotted")
        c.region([f(t - U, 0), f(t + U, 0), f(t + U, 1.2), f(t - U, 1.2)], color="accent", k=0.3)
        c.point(f(t, tan(t)), color="accent", r=2.0)
