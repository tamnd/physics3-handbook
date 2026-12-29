"""F6, Chapter 6, fig:mce-ar1. Three AR(1) chains with the same mean and variance.

The first 500 steps of the AR(1) chain x_t = phi x_(t-1) + sqrt(1 - phi^2) z_t with phi = 0, 0.9 and 0.99, from
sims/F6/bootstrap/out/ar1-traces.csv (seeds 4, 5 and 6), each with the mean 0 and the variance 1, stacked. The dashed
lines are the mean and two standard deviations on each side.
"""
from _f6_06 import table, tau_ar1

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = table("ar1-traces.csv")
assert len(T["step"]) == 500
assert (tau_ar1(0), round(tau_ar1(0.9), 6), round(tau_ar1(0.99), 6)) == (0.5, 9.5, 99.5)

ALT = ("Three traces, each from -3.5 to 3.5, against the step from 0 to 500, stacked, with dashed lines at 0 and "
       "at plus and minus 2. Top, phi = 0: a dense band of independent points. Middle, phi = 0.9: a jagged line "
       "with swings of about ten steps. Bottom, phi = 0.99: a smooth line that stays on one side of zero for "
       "stretches of a hundred steps or more.")
ROWS = (("phi0", "\\phi = 0,\\ \\tau_\\mathrm{int} = 0.5"), ("phi0.9", "\\phi = 0.9,\\ \\tau_\\mathrm{int} = 9.5"),
        ("phi0.99", "\\phi = 0.99,\\ \\tau_\\mathrm{int} = 99.5"))


@figure("f6-06-ar1", size=(FULL, 2.7), aspect="auto", alt=ALT)
def ar1(c):
    for k, (key, words) in enumerate(ROWS):
        y0 = 1.7 - 0.85 * k
        f = ph.Frame(c, (0, 500), (-3.5, 3.5), box=(0, y0, 4.0, y0 + 0.62))
        f.axes("\\text{step}" if k == 2 else "", "x" if k == 0 else "", "", "", xticks=[0, 250, 500],
               xticklabels=None if k == 2 else ["", "", ""], yticks=[-2, 0, 2], grid=False, over=0.05)
        for v in (-2, 0, 2):
            c.segment(f(0, v), f(500, v), color="muted", width=style.GRID, dash="dashed")
        c.path(f.pts(T["step"], T[key]), color="accent" if k == 1 else "ink", width=0.3)
        c.label(f(500, 3.5) + (0.1, 0), words, pos="below right", size="footnotesize")
