"""F1, Chapter 9, fig:pwl-hist-bins. One simulated sample of 1000 values from the density 1.5 x^-2.5 above x = 1
(_f1_09.ONE). On the left the histogram with bins of width 1, on the right with bins that grow by the factor sqrt(2);
each count is divided by the size of the sample and by the width of its bin, and empty bins are left out. The line in
the accent is the fit by least squares to the logarithms of the dots; the dashed line is the density of the samples.
"""

from phb.figlib import FULL, figure

from _f1_01 import Frame, log_ticks
from _f1_09 import ONE_LIN, ONE_LOG, TRUE_A, fit, lg

XR, YR = (1.0, 100.0), (1e-5, 1.0)

ALT = ("Two graphs side by side, each on log axes, with the density from 10 to the minus 5 to 1 up against x from 1 "
       "to 100 across. A dashed black line falls straight from 1.5 at x = 1 to about 10 to the minus 5 at x = 100 in "
       "both. The left graph, marked linear bins, has dots from about 0.65 at x = 1.5 down to 0.001 near x = 10; "
       "to the right of x = 10 most dots lie in a flat row at 0.001. A line in the accent falls much less steeply "
       "than the dashed line and crosses it near x = 5.5; above it at the right is written slope minus 1.66. "
       "The right graph, marked log bins, has dots that follow the dashed line from about 1 at x = 1.2 down to "
       "about 4 times 10 to the minus 5 near x = 76, and a line in the accent, marked slope minus 2.38, lies close "
       "to the dashed line.")


def panel(c, x0, title, res):
    a, pts = res
    f = Frame(c, XR, YR, (x0, 0, x0 + 2.2, 2.2), logx=True, logy=True)
    xt, xl = log_ticks(0, 2)
    yt, yl = log_ticks(-5, 0)
    f.axes(xlabel=r"$x$", ylabel="density", xticks=xt, yticks=yt, xticklabels=xl, yticklabels=yl)
    c.path([f(1, TRUE_A - 1), f(100, (TRUE_A - 1) * 100 ** -TRUE_A)], color="ink", width=0.8, dash="dashed")
    b, _, k, _ = fit([lg(x) for x, _ in pts], [lg(p) for _, p in pts])
    c.path([f(1, 10 ** k), f(100, 10 ** (k + 2 * b))], color="accent", width=1.0)
    for x, p in pts:
        if x <= 100:
            f.mark(x, p, r=1.5)
    c.text(f(1, 1e-5), title, pos="above right", gap=6)
    return f, k, b


@figure("f1-09-hist-bins", size=(FULL, 2.8), alt=ALT)
def hist_bins(c):
    f, k, b = panel(c, 0, "linear bins", ONE_LIN)
    c.text(f(20, 0.01), f"slope ${b:.2f}$", pos="above right", gap=0, color="accent")
    g, k, b = panel(c, 2.95, "log bins", ONE_LOG)
    c.text(g(12, 10 ** (k + b * lg(12))), f"slope ${b:.2f}$", pos="above right", gap=6, color="accent")
