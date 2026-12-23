"""F1, Chapter 10, fig:ssm-exr-small-blast. Made-up radii of the front of a small explosion in air (_f1_10.SMALL),
made from the blast law with 1 kg of TNT and rounded to centimetres, against the time on log-log axes, for
exr:ssm-small-blast. No line is drawn: the exercise asks for the fit.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame
from _f1_10 import SMALL

XR, YR = (0.05, 2.0), (0.3, 2.0)

ALT = ("A graph on log axes of the radius R in metres, from 0.3 to 2 up, against the time t in milliseconds, from "
       "0.05 to 2 across, marked made-up readings. Four dots rise from the lower left to the upper right: 0.53 m at "
       "0.1 ms, 0.70 m at 0.2 ms, 1.00 m at 0.5 ms and 1.33 m at 1.0 ms.")


@figure("f1-10-exr-small-blast", size=(WIDE, 2.5), alt=ALT)
def exr_small_blast(c):
    f = Frame(c, XR, YR, (0, 0, 3.4, 2.0), logx=True, logy=True)
    f.axes(xlabel=r"$t$ (ms)", ylabel=r"$R$ (m)", xticks=[0.1, 0.2, 0.5, 1.0, 2.0], yticks=[0.3, 0.5, 1.0, 2.0],
           xticklabels=["0.1", "0.2", "0.5", "1", "2"], yticklabels=["0.3", "0.5", "1", "2"])
    for t, r in SMALL:
        f.mark(t, r, r=2.2)
    c.text(f(0.05, 2.0), "made-up readings", pos="below right", gap=6, color="mutedtext")
