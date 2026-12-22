"""Q1, Chapter 5, fig:xry-moseley-residuals. The residuals from the least-squares line fitted to the NIST values of
the mean K-alpha line at Moseley's 21 elements, data/Q1/nist-xray: the NIST values themselves (dots) and Moseley's
values of data/Q1/moseley1914 (circles), in sqrt(nu) in units of 1e8 Hz^(1/2)."""

import sys

sys.path.insert(0, "figs/Q1")

from _q1_05 import FIT_NIST, MK  # noqa: E402

from phb.figlib import FULL, figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("A plot of the residual of the square root of the frequency, from minus 0.2 to 0.2 in units of 10 to the 8 "
       "per square root of a second, against the atomic number from 10 to 50, with a horizontal line at zero. "
       "Twenty-one dots labelled NIST lie on a smooth curve shaped like a U: about plus 0.08 at Z equal to 13, below "
       "zero from Z equal to 20 to 41 with the lowest point near minus 0.04 at Z equal to 30, and back to plus 0.06 "
       "at Z equal to 47. Twenty-one open circles labelled Moseley lie near the dots from Z equal to 13 to 30, a "
       "little below them, and scatter from minus 0.14 to plus 0.13 from Z equal to 39 to 47.")

A, B = FIT_NIST[0], FIT_NIST[1]
RN = FIT_NIST[6]
RM = [q - A - B * z for _, z, q in MK]
ZS = [z for _, z, _ in MK]
assert f"{RN[0]:.2f}" == "0.08" and f"{RN[-1]:.2f}" == "0.06" and f"{min(RN):.2f}" == "-0.04"
assert ZS[RN.index(min(RN))] == 30 and all(r < 0 for z, r in zip(ZS, RN, strict=True) if 20 <= z <= 41)
assert f"{min(RM[14:]):.2f}" == "-0.14" and f"{max(RM[14:]):.2f}" == "0.13"


@figure("q1-05-moseley-residuals", size=(FULL, 2.5), alt=ALT)
def moseley_residuals(c):
    g = ph.Frame(c, (10, 50), (-0.2, 0.2), box=(0, 0, 7.0, 3.0))
    g.axes("Z", r"\Delta\sqrt{\nu}", "", r"10^{8}\ s^{-1/2}", xticks=list(range(10, 51, 5)),
           yticks=[-0.2, -0.1, 0, 0.1, 0.2])
    c.segment(g(10, 0), g(50, 0), color="ink", width=style.CTRL)
    for z, rn, rm in zip(ZS, RN, RM, strict=True):
        g.point(z, rn, color="accent", r=2.0)
        g.point(z, rm, color="ink", hollow=True, r=2.2)
    c.text(g(13, RN[0]), "NIST", pos="above", color="accent", gap=5)
    c.text(g(44, RM[ZS.index(44)]), "Moseley", pos="right", gap=5)
