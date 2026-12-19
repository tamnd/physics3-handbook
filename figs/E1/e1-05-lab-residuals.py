"""E1, Chapter 5, fig:cap-lab-residuals. The residuals of the weighted fit of fig:cap-lab-fit: C minus the line, in
pF, against A/d in m, with the error bars dC. With the readings of _lab05 they are -4.5, -6.1, 0.1, 3.3 and -1.1 pF
at A/d = 40.0, 26.7, 20.0, 13.3 and 10.0 m; the one at 13.3 m is 1.4 error bars from zero."""

from _lab05 import C_PF, DC_PF, X

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

ALT = ("A graph of the residuals, the reading minus the fitted line in picofarads, against A over d in metres. "
       "Five points with error bars scatter about a dashed line at zero, between minus 6 and plus 3 picofarads, "
       "with no trend. The error bars are largest on the right. Four of the bars cross zero; the point at 13.3 "
       "metres, at plus 3.3, misses it.")


@figure("e1-05-lab-residuals", size=(WIDE, 1.8), alt=ALT)
def lab_residuals(c):
    fit = ph.linear_fit(X, C_PF, DC_PF)
    res = C_PF - fit(X)
    f = ph.Frame(c, (0, 45), (-25, 25), box=(0, 0, 4.6, 2.0))
    f.axes("A/d", r"C - \text{line}", "m", "pF", xticks=[0, 10, 20, 30, 40], yticks=[-20, -10, 0, 10, 20],
           grid=True)
    c.path([f(0, 0), f(45, 0)], color="muted", width=0.7, dash="dashed")
    f.errorbars(X, res, yerr=DC_PF)
