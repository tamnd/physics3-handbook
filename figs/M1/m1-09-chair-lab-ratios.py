"""M1, Chapter 9, fig:chair-lab-ratios. The ratio k = omega_2 / omega_1 of the nine runs of the sample record of
lab:swivel-chair, the mean of each kind with its standard uncertainty, and the prediction for run C from runs A and B
(R_C = 1.925 +- 0.009)."""

import math

from phb.figlib import FULL, figure, style, tint

from _m1_09 import BOTTLE, Frame, bottles, lab_analysis

TAB, R, P, Q, PRED = lab_analysis()
BO, BI = bottles(BOTTLE["B"])
CO, CI = bottles(BOTTLE["C"])


def predict(r1, r2):
    p = (BO - r2 * BI) / (r2 - r1)
    return (r1 * p + CO) / (p + CI)


H = 1e-6
D1 = (predict(R["A"][0] + H, R["B"][0]) - PRED) / H
D2 = (predict(R["A"][0], R["B"][0] + H) - PRED) / H
SIG = math.hypot(D1 * R["A"][1], D2 * R["B"][1])
assert (round(R["A"][0], 3), round(R["B"][0], 3), round(R["C"][0], 3)) == (1.714, 2.326, 1.924)
assert (round(P, 2), round(PRED, 3), round(SIG, 3)) == (2.30, 1.925, 0.009)

ALT = ("A simulated record, not a measurement. "
       "A graph of the ratio k for nine runs in three groups, A, B and C, on a scale from 1.6 to 2.4. The three dots "
       "of A lie near 1.71, those of B near 2.33, and those of C near 1.92. Beside each group a larger point with a "
       "short error bar gives the mean. A thin shaded band across group C, from 1.916 to 1.934, is the prediction "
       "made from runs A and B; the three dots of C lie in it.")


@figure("m1-09-chair-lab-ratios", size=(FULL, 2.4), alt=ALT)
def ratios(c):
    f = Frame(c, (0, 12), (1.6, 2.45), (0, 0, 8.0, 3.4))
    f.axes(xlabel="", ylabel=r"k = \omega_2/\omega_1", xticks=[], yticks=[1.6, 1.8, 2.0, 2.2, 2.4],
           yticklabels=["1.6", "1.8", "2.0", "2.2", "2.4"], xat=1.6)
    for g, run in enumerate("ABC"):
        x0 = 1.0 + 4.0 * g
        ks = [k for r, _, _, _, k in TAB if r == run]
        for j, k in enumerate(ks):
            c.point(f(x0 + 0.6 * j, k), r=2.0, color="accent")
        m, s = R[run]
        f.errbar(x0 + 2.0, m, sy=max(s, 1e-4))
        c.point(f(x0 + 2.0, m), r=2.6, color="ink")
        c.label(f(x0 + 1.0, 1.6), run, pos="below", math=False)
    x0 = 9.0
    c.region([f(x0 - 0.5, PRED - SIG), f(x0 + 2.6, PRED - SIG), f(x0 + 2.6, PRED + SIG), f(x0 - 0.5, PRED + SIG)],
             color="muted", k=0.6)
    c.text(f(x0 + 1.0, PRED + 0.05), "prediction", pos="above", color="mutedtext")
