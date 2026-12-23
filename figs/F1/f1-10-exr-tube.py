"""F1, Chapter 10, fig:ssm-exr-tube. Made-up readings of the height of water in a clean glass tube of unknown radius
in the first 10 ms (_f1_10.EXR_TUBE), plotted as h^2 against t, for exr:ssm-tube-data.
"""

from phb.figlib import HALF, figure

from _f1_01 import Frame
from _f1_10 import EXR_TUBE

XR, YR = (0, 12), (0, 100)

ALT = ("A graph of the square of the height, h squared in square millimetres, from 0 to 100 up, against the time t "
       "in milliseconds, from 0 to 12 across, marked made-up readings. Five dots at 2, 4, 6, 8 and 10 ms lie close "
       "to a straight line through the origin; they rise from about 15 to about 72.")


@figure("f1-10-exr-tube", size=(HALF + 0.4, 2.4), alt=ALT)
def exr_tube(c):
    f = Frame(c, XR, YR, (0, 0, 2.3, 1.9))
    f.axes(xlabel=r"$t$ (ms)", ylabel=r"$h^{2}$ ($\mathrm{mm^2}$)", xticks=[0, 4, 8, 12], yticks=[0, 25, 50, 75, 100],
           xticklabels=["0", "4", "8", "12"], yticklabels=["0", "25", "50", "75", "100"])
    for t, h in EXR_TUBE:
        f.mark(t, h * h, r=2.0)
    c.text(f(XR[1], YR[0]), "made-up readings", pos="above left", gap=6, color="mutedtext")
