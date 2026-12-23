"""F1, Chapter 8, fig:bio-crab. Huxley's fiddler crabs (Huxley 1932, Table I, first phase): the mean mass of the large
claw against the mean mass of the rest of the body, in 15 groups of males, on log-log axes. The line in the accent is
the fit by least squares to the logarithms. The dashed line has the slope 1, the slope of isometric growth, and
passes through the mean point of the logarithms.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame
from _f1_08 import HUX_1, HX1, lg

XR, YR = (40.0, 1000.0), (3.0, 600.0)
MX = sum(lg(x) for _, x, _, _ in HUX_1) / len(HUX_1)
MY = sum(lg(y) for _, _, y, _ in HUX_1) / len(HUX_1)


def fitline(x):
    return 10 ** HX1[2] * x ** HX1[0]


def iso(x):
    return 10 ** (MY + lg(x) - MX)


ALT = ("A graph on log axes of the mass y of the large claw in milligrams, from 3 to 600 up, against the mass x of "
       "the rest of the body in milligrams, from 40 to 1000 across. Fifteen black dots rise from about 5 mg at 58 mg "
       "to about 320 mg at 740 mg and lie close to a straight line in the accent marked fit. A dashed grey line "
       "marked slope 1 crosses the dots near the middle and is less steep.")


@figure("f1-08-crab", size=(WIDE, 2.7), alt=ALT)
def crab(c):
    f = Frame(c, XR, YR, (0, 0, 3.3, 2.2), logx=True, logy=True)
    f.axes(xlabel=r"$x$ (mg)", ylabel=r"$y$ (mg)", xticks=[50, 100, 200, 500, 1000], yticks=[5, 10, 50, 100, 500],
           xticklabels=["50", "100", "200", "500", "1000"], yticklabels=["5", "10", "50", "100", "500"])
    c.path([f(45, iso(45)), f(900, iso(900))], color="muted", width=0.8, dash="dashed")
    c.path([f(50, fitline(50)), f(850, fitline(850))], color="accent", width=1.0)
    for _, x, y, _ in HUX_1:
        f.mark(x, y, color="ink", r=2.0)
    c.text(f(130, fitline(130)), "fit", pos="below right", gap=5, color="accent")
    c.text(f(600, iso(600)), "slope $1$", pos="below right", gap=5, color="mutedtext")
