"""F1, Chapter 10, fig:ssm-exr-drop. Made-up readings of the radius of a spreading drop of silicone oil
(_f1_10.EXR_DROP), on log axes, for exr:ssm-drop-data.
"""

from phb.figlib import HALF, figure

from _f1_01 import Frame
from _f1_10 import EXR_DROP

XR, YR = (5, 5000), (2, 5)

ALT = ("A graph on log axes of the radius R of a drop in millimetres, from 2 to 5 up, against the time t in seconds, "
       "from 5 to 5000 across, marked made-up readings. Six dots at 10, 30, 100, 300, 1000 and 3000 s rise slowly "
       "along a straight line from 2.27 mm to 4.01 mm.")


@figure("f1-10-exr-drop", size=(HALF + 0.4, 2.4), alt=ALT)
def exr_drop(c):
    f = Frame(c, XR, YR, (0, 0, 2.3, 1.9), logx=True, logy=True)
    f.axes(xlabel=r"$t$ (s)", ylabel=r"$R$ (mm)", xticks=[10, 100, 1000], yticks=[2, 3, 4, 5],
           xticklabels=["10", "100", "1000"], yticklabels=["2", "3", "4", "5"])
    for t, r in EXR_DROP:
        f.mark(t, r, r=2.0)
    c.text(f(XR[1], YR[0]), "made-up readings", pos="above left", gap=6, color="mutedtext")
