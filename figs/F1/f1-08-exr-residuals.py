"""F1, Chapter 8, fig:bio-exr-residuals. The residuals of the fit of lab:bio-kleiber-fit, log10 of the power over the
line, for Kleiber's 13 groups, against the mass. Mammals are black dots and birds hollow dots in the accent; each dot
has the number of its group in Kleiber's table.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame
from _f1_08 import KL_A, KL_B, KLEIBER, lg

XR, YR = (0.1, 1000.0), (-0.08, 0.08)
POS = {1: "below", 2: "above", 3: "below right", 4: "above", 5: "below", 6: "above left", 7: "below left",
       8: "above right", 9: "below", 10: "above left", 11: "above", 12: "below right", 13: "above"}

ALT = ("A graph of the residual, from minus 0.08 to 0.08 up, against the mass m in kilograms on a log axis from 0.1 to "
       "1000 across, with a line at zero. Ten black dots and three hollow dots in the accent, each with a number "
       "from 1 to 13, lie between about minus 0.06 and plus 0.06. The hollow dots 13 and 10 are above zero near "
       "0.15 kg and 0.3 kg, and the hollow dot 9 is far below zero near 2 kg.")


@figure("f1-08-exr-residuals", size=(WIDE, 2.4), alt=ALT)
def exr_residuals(c):
    f = Frame(c, XR, YR, (0, 0, 3.3, 1.9), logx=True)
    f.axes(xlabel=r"$m$ (kg)", ylabel="residual", xticks=[0.1, 1, 10, 100, 1000], yticks=[-0.06, 0, 0.06],
           xticklabels=["0.1", "1", "10", "100", "1000"], yticklabels=["$-0.06$", "0", "0.06"])
    f.hline(0, color="muted", width=0.8)
    for g, a, cl, m, p in KLEIBER:
        d = lg(p) - KL_A - KL_B * lg(m)
        bird = cl == "bird"
        f.mark(m, d, color="accent" if bird else "ink", hollow=bird, r=2.2)
        c.label(f(m, d), str(g), pos=POS[g], gap=4)
