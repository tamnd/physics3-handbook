"""F1, Chapter 9, fig:pwl-mle-ccdf. The same simulated sample as fig:pwl-hist-bins (_f1_09.ONE), as the fraction of
the values that are x or more, on log axes: a step down by 1/1000 at each value. The line in the accent is the law
(x/x_min)^-(alpha - 1) with the exponent of the maximum likelihood, eq:pwl-mle; no fit to the dots is made.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame, log_ticks
from _f1_09 import ONE, ONE_MLE

XR, YR = (1.0, 100.0), (1e-3, 1.0)

ALT = ("A graph on log axes of the fraction of the values that are x or more, from 0.001 to 1 up, against x from 1 "
       "to 100 across. A black line of small steps falls from 1 at x = 1 to 0.001 near x = 67. It is nearly "
       "straight down to about 0.01, and below that the steps are coarse. A straight line in the accent, marked "
       "alpha hat = 2.47, falls from 1 at x = 1 with a slope of about minus 1.5 and follows the black line.")


@figure("f1-09-mle-ccdf", size=(WIDE, 2.8), alt=ALT)
def mle_ccdf(c):
    f = Frame(c, XR, YR, (0, 0, 3.4, 2.4), logx=True, logy=True)
    xt, xl = log_ticks(0, 2)
    yt, yl = log_ticks(-3, 0)
    f.axes(xlabel=r"$x$", ylabel=r"fraction $\geq x$", xticks=xt, yticks=yt, xticklabels=xl,
           yticklabels=["0.001", "0.01", "0.1", "1"])
    xs, n = sorted(ONE), len(ONE)
    pts = []
    for i, x in enumerate(xs):
        if i:
            pts.append(f(x, (n - i + 1) / n))
        pts.append(f(x, (n - i) / n))
    c.path(pts, color="ink", width=0.7)
    a = ONE_MLE[0]
    c.path([f(1, 1), f(100, 100 ** (1 - a))], color="accent", width=1.0)
    c.text(f(20, 20 ** (1 - a)), rf"$\hat{{\alpha}} = {a:.2f}$", pos="above right", gap=6, color="accent")
