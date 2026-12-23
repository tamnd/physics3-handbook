"""F1, Chapter 7, fig:scl-records. The world records of the total in weightlifting (data/F1/iwf-records) against the
upper limit of the body-mass class, on log-log axes, for men (ink) and women (accent), 2018 to 2025. Each horizontal
bar spans the class, from the limit of the class below to its own limit; the lightest class has no bar. The solid
lines are the fits by least squares to the logarithms; the dashed line has the slope 2/3 and passes through the mean
point of the men.
"""

import math

from phb.figlib import FULL, figure

from _f1_01 import Frame
from _f1_07 import FIT_M, FIT_W, REC_M, REC_W

XR, YR = (40.0, 120.0), (180.0, 500.0)


def line(fit, m):
    return 10 ** fit[2] * m ** fit[0]


MX = sum(math.log10(m) for m, _, _ in REC_M) / len(REC_M)
MY = sum(math.log10(t) for _, t, _ in REC_M) / len(REC_M)


def two_thirds(m):
    return 10 ** (MY + 2 / 3 * (math.log10(m) - MX))


ALT = ("A graph on log axes of the record total in kilograms, from 180 to 500 up, against the body mass M in "
       "kilograms, from 40 to 120 across. Nine black dots, marked men, rise from about 294 at 55 kg to about 435 "
       "at 109 kg, and eight dots in the accent, marked women, rise from about 200 at 45 kg to about 284 at 81 kg. "
       "Most dots have a short horizontal bar to their left. Each set lies close to a straight line of its own "
       "colour. A dashed grey line, marked slope 2/3, runs a little steeper than the black line.")


@figure("f1-07-records", size=(FULL, 2.8), alt=ALT)
def records_fig(c):
    f = Frame(c, XR, YR, (0, 0, 4.2, 2.3), logx=True, logy=True)
    f.axes(xlabel=r"$M$ (kg)", ylabel=r"total (kg)", xticks=[45, 60, 80, 100], yticks=[200, 300, 400],
           xticklabels=["45", "60", "80", "100"], yticklabels=["200", "300", "400"])
    c.path([f(50, two_thirds(50)), f(115, two_thirds(115))], color="muted", width=0.8, dash="dashed")
    for fit, pts, col in ((FIT_M, REC_M, "ink"), (FIT_W, REC_W, "accent")):
        m0, m1 = pts[0][0] - 3, pts[-1][0] + 3
        c.path([f(m0, line(fit, m0)), f(m1, line(fit, m1))], color=col, width=1.0)
        for m, t, below in pts:
            if below is not None:
                c.path([f(below, t), f(m, t)], color=col, width=0.7)
            f.mark(m, t, color=col, r=2.2)
    c.text(f(109, 435), "men", pos="right", gap=6)
    c.text(f(81, 284), "women", pos="right", gap=6, color="accent")
    c.text(f(60, two_thirds(60)), "slope $2/3$", pos="above left", gap=6, color="mutedtext")
