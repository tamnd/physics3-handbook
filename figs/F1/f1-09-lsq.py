"""F1, Chapter 9, fig:pwl-lsq. Five mammals of data/F1/mammal-bmr, the resting power against the mass on log-log axes,
with the line fitted by least squares to the logarithms. The lower panel gives the residuals, log10 of the power over
the line, with the dashed lines at plus and minus the standard deviation s of the residuals.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame, log_ticks
from _f1_09 import F_A, F_B, F_RES, F_S, FIVE, lg

XR, YR = (0.01, 3000.0), (0.05, 3000.0)
POS = {"mouse": "below right", "rat": "above left", "rabbit": "above left", "person": "above left", "cow": "below right"}


def line(m):
    return 10 ** (F_A + F_B * lg(m))


ALT = ("Two graphs, one above the other, with the mass m in kilograms on a log axis from 0.01 to 1000 across. The "
       "upper graph has the power P in watts on a log axis from 0.1 to 1000. Five dots, marked mouse, rat, rabbit, "
       "person and cow, rise from about 0.3 W at 0.02 kg to about 300 W at 350 kg. A straight line in the accent "
       "passes close to all five. The lower graph has the residual from minus 0.06 to 0.06, with a line in the accent "
       "at zero and dashed grey lines at about plus and minus 0.04. The five dots lie at about plus 0.02, minus 0.01, "
       "minus 0.02, minus 0.04 and plus 0.04, from left to right.")


@figure("f1-09-lsq", size=(WIDE, 3.5), alt=ALT)
def lsq(c):
    f = Frame(c, XR, YR, (0, 1.45, 3.5, 3.3), logx=True, logy=True)
    xt, _ = log_ticks(-2, 3)
    yt, yl = log_ticks(-1, 3)
    f.axes(ylabel=r"$P$ (W)", xticks=xt, yticks=yt, xticklabels=[""] * 6, yticklabels=yl)
    c.path([f(0.012, line(0.012)), f(800, line(800))], color="accent", width=1.0)
    for name, m, p in FIVE:
        f.mark(m, p, r=2.2)
        c.text(f(m, p), name, pos=POS[name], gap=5)
    r = Frame(c, XR, (-0.06, 0.06), (0, 0, 3.5, 1.0), logx=True)
    xt, xl = log_ticks(-2, 3)
    r.axes(xlabel=r"$m$ (kg)", ylabel="residual", xticks=xt, yticks=[-0.05, 0, 0.05], xticklabels=xl,
           yticklabels=["$-0.05$", "0", "0.05"])
    r.hline(0, color="accent", width=0.8)
    for s in (F_S, -F_S):
        r.hline(s, color="muted", width=0.6, dash="dashed")
    for (name, m, p), d in zip(FIVE, F_RES):
        r.mark(m, d, r=2.0)
