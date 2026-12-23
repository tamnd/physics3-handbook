"""F1, Chapter 8, fig:bio-exr-crab. Huxley's fiddler crabs in both phases (Huxley 1932, Table I): the mean mass of the
large claw against the mean mass of the rest of the body, on log-log axes. The 15 groups of the first phase are black
dots and the 10 groups of the second phase hollow dots in the accent. The line is the fit to the first phase, drawn
solid over its groups and dashed beyond them.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame
from _f1_08 import HUX_1, HUX_2, HX1

XR, YR = (40.0, 3000.0), (3.0, 3000.0)


def fit1(x):
    return 10 ** HX1[2] * x ** HX1[0]


ALT = ("A graph on log axes of the mass y of the large claw in milligrams, from 3 to 3000 up, against the mass x of "
       "the rest of the body in milligrams, from 40 to 3000 across. Fifteen black dots lie on a straight black line "
       "from about 58 mg to about 740 mg. The line goes on as a dashed line to the upper right. Ten hollow dots in "
       "the accent, from about 870 mg to about 2200 mg, lie below the dashed line, more so at larger x.")


@figure("f1-08-exr-crab", size=(WIDE, 2.7), alt=ALT)
def exr_crab(c):
    f = Frame(c, XR, YR, (0, 0, 3.3, 2.2), logx=True, logy=True)
    f.axes(xlabel=r"$x$ (mg)", ylabel=r"$y$ (mg)", xticks=[50, 100, 300, 1000, 3000], yticks=[10, 100, 1000],
           xticklabels=["50", "100", "300", "1000", "3000"], yticklabels=["10", "100", "1000"])
    c.path([f(50, fit1(50)), f(760, fit1(760))], color="ink", width=0.9)
    c.path([f(760, fit1(760)), f(2800, fit1(2800))], color="ink", width=0.9, dash="dashed")
    for _, x, y, _ in HUX_1:
        f.mark(x, y, color="ink", r=2.0)
    for _, x, y, _ in HUX_2:
        f.mark(x, y, color="accent", hollow=True, r=2.2)
