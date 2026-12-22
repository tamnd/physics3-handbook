"""F1, Chapter 8, fig:bio-opening. The resting metabolic rate of the 422 mammals of AnAge (data/F1/mammal-bmr) against
their body mass, on log-log axes, from a shrew of a few grams to an elephant of a few tonnes. Four animals are marked.
The line in the accent is Kleiber's law with the mean constant of his table, P = 3.48 W (m/kg)^(3/4); the dotted line
has the slope 1 and passes through the person.
"""

from phb.figlib import FULL, figure

from _f1_01 import Frame, log_ticks
from _f1_08 import BMR, KL_C34

XR, YR = (1e-3, 1e4), (1e-2, 1e4)
MARKS = [("Sorex minutus", "shrew", "above", 5), ("Mus musculus", "mouse", "above", 15),
         ("Homo sapiens", "person", "above left", 5), ("Elephas maximus", "elephant", "above left", 8)]
ROW = {s: (m, p) for s, _, _, m, p in BMR}
M_P, P_P = ROW["Homo sapiens"]


def slope1(m):
    return P_P * m / M_P


ALT = ("A graph on log axes of the resting power P in watts, from 0.01 to 10 000 up, against the mass m in "
       "kilograms, from 0.001 to 10 000 across. About four hundred small grey dots form a band that rises from the "
       "lower left to the upper right. Four dots in the accent are marked shrew, mouse, person and elephant. A "
       "straight line in the accent, marked slope 3/4, runs through the middle of the band. A dotted grey line, "
       "marked slope 1, passes through the person and is steeper than the band.")


@figure("f1-08-opening", size=(FULL, 3.4), alt=ALT)
def opening(c):
    f = Frame(c, XR, YR, (0, 0, 4.3, 2.9), logx=True, logy=True)
    xt, xl = log_ticks(-3, 4)
    yt, yl = log_ticks(-2, 4)
    f.axes(xlabel=r"$m$ (kg)", ylabel=r"$P$ (W)", xticks=xt, yticks=yt, xticklabels=xl, yticklabels=yl)
    for _, _, _, m, p in BMR:
        f.mark(m, p, color="muted", r=1.0)
    c.path([f(1.2e-3, KL_C34 * 1.2e-3**0.75), f(9e3, KL_C34 * 9e3**0.75)], color="accent", width=1.1)
    m0, m1 = 1.0e-2 * M_P / P_P * 1.1, 1e4 * M_P / P_P * 0.9
    c.path([f(m0, slope1(m0)), f(m1, slope1(m1))], color="muted", width=0.8, dash="dotted")
    for sp, name, pos, gap in MARKS:
        m, p = ROW[sp]
        f.mark(m, p, color="accent", r=2.2)
        c.text(f(m, p), name, pos=pos, gap=gap, halo=True)
    c.text(f(2e3, KL_C34 * 2e3**0.75), "slope $3/4$", pos="below right", gap=6, color="accent")
    c.text(f(0.03, slope1(0.03)), "slope $1$", pos="below right", gap=5, color="mutedtext")
