"""E1, Chapter 1, fig:chg-exr-balloon. Five trials of the balloon lab: the distance d between the centres (exercises)."""

from _e1_01 import Frame

from phb.figlib import figure

D = [0.36, 0.41, 0.38, 0.44, 0.39]   # the readings of exr:chg-balloon-trials, in m
DD = 0.01                           # the reading error of d, in m

ALT = ("A plot of the five measured distances d between the centres of the balloons, one row for each trial, with "
       "error bars of 1 cm. The values are 0.36, 0.41, 0.38, 0.44 and 0.39 metres.")


@figure("e1-01-exr-balloon", size=(3.7, 1.7), alt=ALT)
def trials(c):
    f = Frame(c, (0.30, 0.50), (0.4, 5.6), (0, 0, 5.0, 2.2))
    xs = [0.30, 0.35, 0.40, 0.45, 0.50]
    f.axes(xlabel="d\\ (\\mathrm{m})", ylabel="\\text{trial}", xticks=xs,
           xticklabels=["0.30", "0.35", "0.40", "0.45", "0.50"], yticks=[5, 4, 3, 2, 1],
           yticklabels=["1", "2", "3", "4", "5"], grid=True)
    for i, d in enumerate(D):
        y = 5 - i
        f.errbar(d, y, sx=DD)
        c.point(f(d, y), r=1.8)
