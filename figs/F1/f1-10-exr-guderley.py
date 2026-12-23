"""F1, Chapter 10, fig:ssm-exr-guderley. Made-up radii of a shock that runs inward, against the time left before it
reaches the centre (_f1_10.EXR_GUD), on log axes, for exr:ssm-guderley-data.
"""

from phb.figlib import HALF, figure

from _f1_01 import Frame
from _f1_10 import EXR_GUD

XR, YR = (0.05, 10), (0.5, 30)

ALT = ("A graph on log axes of the radius R of an inward shock in millimetres, from 0.5 to 30 up, against the time "
       "before it reaches the centre, in microseconds, from 0.05 to 10 across, marked made-up readings. Six dots at "
       "0.1, 0.2, 0.5, 1, 2 and 5 microseconds rise along a straight line from about 1 mm to about 15 mm.")


@figure("f1-10-exr-guderley", size=(HALF + 0.4, 2.4), alt=ALT)
def exr_guderley(c):
    f = Frame(c, XR, YR, (0, 0, 2.3, 1.9), logx=True, logy=True)
    f.axes(xlabel=r"$t_\text{c} - t$ ($\mu$s)", ylabel=r"$R$ (mm)", xticks=[0.1, 1, 10], yticks=[1, 3, 10, 30],
           xticklabels=["0.1", "1", "10"], yticklabels=["1", "3", "10", "30"])
    for t, r in EXR_GUD:
        f.mark(t, r, r=2.0)
    c.text(f(XR[1], YR[0]), "made-up readings", pos="above left", gap=6, color="mutedtext")
