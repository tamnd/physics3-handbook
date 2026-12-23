"""F1, Chapter 10, fig:ssm-exr-tube. Made-up readings of the height of water in a clean glass tube of unknown radius
in the first half second (_f1_10.EXR_TUBE), plotted as h^2 against t, for exr:ssm-tube-data.
"""

from phb.figlib import HALF, figure

from _f1_01 import Frame
from _f1_10 import EXR_TUBE

XR, YR = (0, 0.6), (0, 10)

ALT = ("A graph of the square of the height, h squared in square centimetres, from 0 to 10 up, against the time t "
       "in seconds, from 0 to 0.6 across, marked made-up readings. Five dots at 0.1, 0.2, 0.3, 0.4 and 0.5 s lie "
       "close to a straight line through the origin; they rise from about 1.8 to about 8.9.")


@figure("f1-10-exr-tube", size=(HALF + 0.4, 2.4), alt=ALT)
def exr_tube(c):
    f = Frame(c, XR, YR, (0, 0, 2.3, 1.9))
    f.axes(xlabel=r"$t$ (s)", ylabel=r"$h^{2}$ ($\mathrm{cm^2}$)", xticks=[0, 0.2, 0.4, 0.6], yticks=[0, 2, 4, 6, 8, 10],
           xticklabels=["0", "0.2", "0.4", "0.6"], yticklabels=["0", "2", "4", "6", "8", "10"])
    for t, h in EXR_TUBE:
        f.mark(t, h * h / 100, r=2.0)
    c.text(f(XR[1], YR[0]), "made-up readings", pos="above left", gap=6, color="mutedtext")
