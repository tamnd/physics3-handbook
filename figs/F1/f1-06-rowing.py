"""F1, Chapter 6, fig:smy-rowing. The mean speed of the world best times over 2000 m against the number of rowers n,
on log-log axes: the single scull and the boats of sweep rowing with 2, 4 and 8 rowers (data/F1/rowing-times). The
lines are the fits by least squares to the logarithms, for men and for women. The dashed line has the slope 1/9 of
McMahon's model and passes through the dot of the men's single scull.
"""

from phb.figlib import FULL, figure

from _f1_01 import Frame
from _f1_06 import ROW_FIT_M, ROW_FIT_W, ROW_M, ROW_W

XR, YR = (0.8, 10.0), (4.4, 7.0)


def line(fit, n):
    """The speed on the fitted line, v = 10^a n^b."""
    return 10 ** fit[2] * n ** fit[0]


ALT = ("A graph on log axes of the mean speed v in metres per second, from 4.4 to 7 up, against the number of rowers "
       "n, from 0.8 to 10 across, with ticks at 1, 2, 4 and 8. Four black dots, marked men, rise from about 5.1 at "
       "n = 1 to about 6.3 at n = 8. Four dots in the accent, marked women, rise from about 4.7 to about 5.7. Each "
       "set lies close to a straight line of its own colour. A dashed grey line, marked slope 1/9, starts at the "
       "black dot at n = 1 and runs a little above the black dots.")


@figure("f1-06-rowing", size=(FULL, 2.6), alt=ALT)
def rowing_fig(c):
    f = Frame(c, XR, YR, (0, 0, 4.2, 2.1), logx=True, logy=True)
    f.axes(xlabel=r"$n$", ylabel=r"$v$ (m/s)", xticks=[1, 2, 4, 8], yticks=[4.5, 5, 5.5, 6, 6.5],
           xticklabels=["1", "2", "4", "8"], yticklabels=["4.5", "5", "5.5", "6", "6.5"])
    v1 = ROW_M[0][1]
    c.path([f(0.9, v1 * 0.9 ** (1 / 9)), f(9.0, v1 * 9.0 ** (1 / 9))], color="muted", width=0.8, dash="dashed")
    c.path([f(0.9, line(ROW_FIT_M, 0.9)), f(9.0, line(ROW_FIT_M, 9.0))], color="ink", width=1.0)
    c.path([f(0.9, line(ROW_FIT_W, 0.9)), f(9.0, line(ROW_FIT_W, 9.0))], color="accent", width=1.0)
    for n, v in ROW_M:
        f.mark(n, v, color="ink", r=2.2)
    for n, v in ROW_W:
        f.mark(n, v, color="accent", r=2.2)
    c.text(f(9.0, line(ROW_FIT_M, 9.0)), "men", pos="right", gap=4)
    c.text(f(9.0, line(ROW_FIT_W, 9.0)), "women", pos="right", gap=4, color="accent")
    c.text(f(3.0, v1 * 3.0 ** (1 / 9)), "slope $1/9$", pos="above left", gap=5, color="mutedtext")
