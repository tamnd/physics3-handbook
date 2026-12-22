"""F1, Chapter 7, fig:scl-sv. The area over the volume of a cube, 6/s, against its side s, on log-log axes, from the
size of a bacterium to the size of a whale. The line has the slope -1. The marks are at the four sizes of
fig:smy-re-ladder of Chapter 6 (SV_MARKS of _f1_07).
"""

from phb.figlib import FULL, figure

from _f1_01 import Frame, pow10
from _f1_07 import SV_MARKS

XR, YR = (3e-7, 300.0), (3e-3, 3e7)
XT = [-6, -4, -2, 0, 2]
YT = [-2, 0, 2, 4, 6]
POS = {"bacterium": "above right", "fly": "above right", "swimmer": "above right", "whale": "above right"}

ALT = ("A graph on log axes of the area over the volume A/V of a cube, in units of one over a metre, from below "
       "10 to the minus 2 up to above 10 to the 6, against its side s in metres, from below 10 to the minus 6 to "
       "above 100. A straight line in the accent falls from the upper left to the lower right. Four dots on the "
       "line are marked bacterium, fly, swimmer and whale, from left to right.")


@figure("f1-07-sv", size=(FULL, 2.6), alt=ALT)
def sv(c):
    f = Frame(c, XR, YR, (0, 0, 4.2, 2.1), logx=True, logy=True)
    f.axes(xlabel=r"$s$ (m)", ylabel=r"$A/V$ ($\mathrm{m^{-1}}$)", xticks=[10.0**k for k in XT],
           yticks=[10.0**k for k in YT], xticklabels=[f"${pow10(k)}$" for k in XT],
           yticklabels=[f"${pow10(k)}$" for k in YT])
    c.path([f(XR[0], 6 / XR[0]), f(XR[1], 6 / XR[1])], color="accent", width=1.2)
    for name, s in SV_MARKS:
        f.mark(s, 6 / s, color="ink", r=2.2)
        c.text(f(s, 6 / s), name, pos=POS[name], gap=5)
