"""F1, Chapter 8, fig:bio-lab-ssr. For Kleiber's 13 groups: the sum of the squared residuals of the best line of a
fixed slope alpha, against alpha. The curve is a parabola with its minimum at the slope of the fit by least squares.
The marks are at 2/3, 3/4 and the minimum.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame
from _f1_08 import KL_B, KL_SSR_MIN, KL_X, KL_Y, ssr_fixed

XR, YR = (0.62, 0.86), (0.0, 0.35)
AL = [0.625 + 0.0025 * k for k in range(93)]

ALT = ("A graph of the sum S of the squared residuals, from 0 to 0.35 up, against the exponent alpha, from 0.62 to "
       "0.86 across. A parabola in the accent has its lowest point near alpha = 0.74, where S is about 0.01, marked "
       "fit. A black dot on the curve at 3/4 is close to the bottom; a black dot at 2/3 is much higher, at about "
       "0.12.")


@figure("f1-08-lab-ssr", size=(WIDE, 2.5), alt=ALT)
def lab_ssr(c):
    f = Frame(c, XR, YR, (0, 0, 3.3, 2.0))
    f.axes(xlabel=r"$\alpha$", ylabel=r"$S$", xticks=[0.65, 0.70, 0.75, 0.80, 0.85],
           yticks=[0, 0.1, 0.2, 0.3], xticklabels=["0.65", "0.70", "0.75", "0.80", "0.85"],
           yticklabels=["0", "0.1", "0.2", "0.3"])
    c.path([f(a, ssr_fixed(KL_X, KL_Y, a)[0]) for a in AL], color="accent", width=1.0)
    for a, lab in ((2 / 3, "2/3"), (3 / 4, "3/4")):
        s = ssr_fixed(KL_X, KL_Y, a)[0]
        f.mark(a, s, color="ink", r=2.2)
        c.label(f(a, s), lab, pos="right" if a < 0.7 else "above", gap=5)
    f.mark(KL_B, KL_SSR_MIN, color="accent", r=2.2)
    c.text(f(KL_B, KL_SSR_MIN + 0.025), "fit", pos="above left", gap=3, color="accent")
