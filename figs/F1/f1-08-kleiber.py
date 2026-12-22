"""F1, Chapter 8, fig:bio-kleiber. Kleiber's 13 groups (Kleiber 1932, Table 1; data/F1/kleiber-1932): the heat of rest
in watts against the mass, on log-log axes. Mammals are black dots and birds hollow dots. The line in the accent is the
fit by least squares to the logarithms. The dashed line is the best line of the fixed slope 2/3. The lower panel shows
the residuals, log10 of the power over the line, of the fit (black and hollow) and of the line of slope 2/3 (grey
crosses).
"""

from phb.figlib import FULL, figure

from _f1_01 import Frame
from _f1_08 import KL_A, KL_B, KL_SSR, KLEIBER, lg

XR, YR = (0.1, 1000.0), (0.3, 700.0)
A23 = KL_SSR[2 / 3][1]
NAMES = {"steer": "steer", "man": "man", "hen": "hen", "ring dove": "ring dove"}


def fitp(m):
    return 10 ** (KL_A + KL_B * lg(m))


def p23(m):
    return 10 ** (A23 + 2 / 3 * lg(m))


ALT = ("Two graphs, one above the other, with the mass m in kilograms on a log axis from 0.1 to 1000 across. The "
       "upper graph has the power P in watts on a log axis from 0.3 to 700. Ten black dots and three hollow dots rise "
       "from about 1 W at 0.15 kg, marked ring dove, through hen and man, to about 400 W at 679 kg, marked steer. "
       "They lie close to a straight line in the accent marked fit. A dashed grey line marked slope 2/3 lies above "
       "the dots at the small masses and below them at the large masses. The lower graph has the residual from "
       "minus 0.3 to 0.3. The dots of the fit stay within about 0.06 of zero. Grey crosses for the line of slope 2/3 "
       "lie near minus 0.1 up to 2 kg, near zero at the dogs, and between plus 0.02 and plus 0.17 above 40 kg.")


@figure("f1-08-kleiber", size=(FULL, 3.6), alt=ALT)
def kleiber(c):
    f = Frame(c, XR, YR, (0, 1.45, 4.3, 3.3), logx=True, logy=True)
    f.axes(ylabel=r"$P$ (W)", xticks=[0.1, 1, 10, 100, 1000], yticks=[1, 10, 100],
           xticklabels=["", "", "", "", ""], yticklabels=["1", "10", "100"])
    c.path([f(0.12, p23(0.12)), f(900, p23(900))], color="muted", width=0.8, dash="dashed")
    c.path([f(0.12, fitp(0.12)), f(900, fitp(900))], color="accent", width=1.0)
    for g, a, cl, m, p in KLEIBER:
        f.mark(m, p, color="ink", hollow=(cl == "bird"), r=2.2)
    for g, a, cl, m, p in KLEIBER:
        if a in NAMES and g != 2:
            c.text(f(m, p), NAMES[a], pos="above left" if a != "ring dove" else "below right", gap=5)
    c.text(f(5, fitp(5)), "fit", pos="below right", gap=6, color="accent")
    c.text(f(30, p23(30)), "slope $2/3$", pos="below right", gap=6, color="mutedtext")
    r = Frame(c, XR, (-0.3, 0.3), (0, 0, 4.3, 1.1), logx=True)
    r.axes(xlabel=r"$m$ (kg)", ylabel="residual", xticks=[0.1, 1, 10, 100, 1000], yticks=[-0.2, 0, 0.2],
           xticklabels=["0.1", "1", "10", "100", "1000"], yticklabels=["$-0.2$", "0", "0.2"])
    r.hline(0, color="accent", width=0.8)
    for g, a, cl, m, p in KLEIBER:
        d = lg(p) - A23 - 2 / 3 * lg(m)
        x, y = r(m, d)
        c.path([(x - 0.035, y - 0.035), (x + 0.035, y + 0.035)], color="muted", width=0.7)
        c.path([(x - 0.035, y + 0.035), (x + 0.035, y - 0.035)], color="muted", width=0.7)
    for g, a, cl, m, p in KLEIBER:
        r.mark(m, lg(p) - KL_A - KL_B * lg(m), color="ink", hollow=(cl == "bird"), r=2.0)
