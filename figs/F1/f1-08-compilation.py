"""F1, Chapter 8, fig:bio-compilation. The resting metabolic rate of the 422 mammals of AnAge (data/F1/mammal-bmr)
against the body mass, on log-log axes. The line in the accent is the fit of a straight line by least squares to the
logarithms; the black dashed curve is the fit of a parabola in the logarithms. The lower panel shows the residuals of
the straight line: the grey dots are the species, and the black dots with bars are the mean residual in each decade of
mass with one standard uncertainty of the mean. The black curve is the parabola less the line.
"""

from phb.figlib import FULL, figure

from _f1_01 import Frame, log_ticks
from _f1_08 import BMR, BMR_A, BMR_B, BMR_Q, BMR_RES, BMR_X, bmr_bins, lg

XR, YR = (1e-3, 1e4), (1e-2, 1e4)
BINS = bmr_bins([-3, -2, -1, 0, 1, 2, 4])


def lin(x):
    return BMR_A + BMR_B * x


def quad(x):
    return BMR_Q[0] + BMR_Q[1] * x + BMR_Q[2] * x * x


XS = [-2.7 + 0.05 * k for k in range(130)]

ALT = ("Two graphs, one above the other, with the mass m in kilograms on a log axis from 0.001 to 10 000 across. The "
       "upper graph has the power P in watts on a log axis from 0.01 to 10 000. About four hundred grey dots form a "
       "band from the lower left to the upper right, with a straight line in the accent through it and a black "
       "dashed curve that bends up a little at both ends. The lower graph has the residual from minus 0.6 to 0.6, "
       "with the grey dots spread about zero. Six black dots with short bars lie on a shallow U: about plus 0.12 "
       "near 0.007 kg, about minus 0.05 near 0.3 kg to 3 kg and about plus 0.12 near 250 kg. A black curve follows "
       "the U.")


@figure("f1-08-compilation", size=(FULL, 3.6), alt=ALT)
def compilation(c):
    f = Frame(c, XR, YR, (0, 1.5, 4.3, 3.3), logx=True, logy=True)
    yt, yl = log_ticks(-2, 4)
    xt, _ = log_ticks(-3, 4)
    f.axes(ylabel=r"$P$ (W)", xticks=xt, yticks=yt, xticklabels=[""] * len(xt), yticklabels=yl)
    for _, _, _, m, p in BMR:
        f.mark(m, p, color="muted", r=0.9)
    c.path([f(10**x, 10 ** lin(x)) for x in (XS[0], XS[-1])], color="accent", width=1.0)
    c.path([f(10**x, 10 ** quad(x)) for x in XS], color="ink", width=0.9, dash="dashed")
    c.text(f(1e-2, 10 ** lin(-2)), "line", pos="below right", gap=8, color="accent")
    c.text(f(1e2, 10 ** quad(2)), "parabola", pos="above left", gap=6)
    r = Frame(c, XR, (-0.6, 0.6), (0, 0, 4.3, 1.15), logx=True)
    _, xl = log_ticks(-3, 4)
    r.axes(xlabel=r"$m$ (kg)", ylabel="residual", xticks=xt, yticks=[-0.5, 0, 0.5], xticklabels=xl,
           yticklabels=["$-0.5$", "0", "0.5"])
    r.hline(0, color="accent", width=0.8)
    for x, d in zip(BMR_X, BMR_RES):
        r.mark(10**x, d, color="muted", r=0.8)
    c.path([r(10**x, quad(x) - lin(x)) for x in XS], color="ink", width=0.9)
    for x, mu, u, n in BINS:
        c.path([r(10**x, mu - u), r(10**x, mu + u)], color="ink", width=0.8)
        r.mark(10**x, mu, color="ink", r=2.2)
