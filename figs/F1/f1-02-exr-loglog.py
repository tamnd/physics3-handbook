"""F1, Chapter 2, fig:oom-exr-loglog. Three power laws on log axes for x from 1 to 100: A, y = 2 x^2; B, y = 100
x^-1/2; C, y = 0.1 x^3. The reader finds the slopes and the factors; the grid lines are at each power of ten.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame, log_ticks

LINES = [("A", 2.0, 2.0), ("B", 100.0, -0.5), ("C", 0.1, 3.0)]
XR, YR = (1, 100), (0.1, 1e5)

ALT = ("A graph on log axes: y up, from 0.1 to 100 000, against x across, from 1 to 100, with grid lines at each power "
       "of ten. Three straight lines marked A, B and C. Line A rises from 2 at x = 1 to 20 000 at x = 100. Line B "
       "falls from 100 at x = 1 to 10 at x = 100. Line C rises steeply from 0.1 at x = 1 to 100 000 at x = 100.")


@figure("f1-02-exr-loglog", size=(WIDE, 3.0), alt=ALT)
def loglog(c):
    f = Frame(c, XR, YR, (0, 0, 2.2, 2.4), logx=True, logy=True)
    xt, xl = log_ticks(0, 2)
    yt, yl = log_ticks(-1, 5)
    xl = ["1", "10", "100"]
    yl = ["0.1", "1", "10", "100", "1000", "10^{4}", "10^{5}"]
    f.axes(xlabel="x", ylabel="y", xticks=xt, yticks=yt, xticklabels=xl, yticklabels=yl)
    for name, A, p in LINES:
        c.path([f(1, A * 1.0), f(100, A * 100**p)], color="accent", width=1.0)
        c.label(f(100, A * 100**p), r"\mathrm{" + name + "}", pos="right", gap=4, color="accent")
