"""F1, Chapter 9, fig:pwl-exr-residuals. Three made-up plots of residuals against log10 x, for three fits of a line on
log-log axes. In (a) the residuals follow a curve, in (b) their spread grows with x, and in (c) one point lies far from
the others. The points come from a fixed list of random numbers and, in (b), a fixed list of signs.
"""

import random

from phb.figlib import FULL, figure

from _f1_01 import Frame

RNG = random.Random(9)
XS = [i / 7 for i in range(15)]
NOISE = [RNG.gauss(0, 1) for _ in XS]
SIGNS = [1, -1, -1, 1, -1, 1, 1, -1, 1, -1, -1, 1, 1, -1, 1]
PANELS = [
    ("(a)", [0.2 * (x - 1) ** 2 - 0.1 + 0.02 * e for x, e in zip(XS, NOISE)]),
    ("(b)", [sg * (0.02 + 0.13 * x) * (0.7 + 0.3 * min(abs(e), 1.5)) for sg, x, e in zip(SIGNS, XS, NOISE)]),
    ("(c)", [0.03 * e + (0.3 if i == 10 else 0) for i, e in enumerate(NOISE)]),
]
for _, ys in PANELS:
    assert max(abs(y) for y in ys) < 0.4

ALT = ("Three small graphs side by side, marked (a), (b) and (c), each of the residual, from minus 0.4 to 0.4 up, "
       "against log10 x, from 0 to 2 across, with a line at zero. In (a) fifteen dots form a smooth bowl: above zero "
       "at both ends and below zero in the middle. In (b) the dots lie on both sides of zero. They stay close "
       "to zero at the left and spread to about plus and minus 0.2 at the right. In (c) fourteen dots lie close to "
       "zero and one dot, at about 1.4, lies near 0.3.")


@figure("f1-09-exr-residuals", size=(FULL, 1.9), alt=ALT)
def exr_residuals(c):
    for i, (name, ys) in enumerate(PANELS):
        x0 = i * 1.75
        f = Frame(c, (0, 2), (-0.5, 0.5), (x0, 0, x0 + 1.35, 1.4))
        f.axes(xlabel=r"$\log_{10} x$" if i == 2 else "", ylabel="residual" if i == 0 else "", xticks=[0, 1, 2],
               yticks=[-0.4, 0, 0.4], xticklabels=["0", "1", "2"],
               yticklabels=["$-0.4$", "0", "0.4"] if i == 0 else ["", "", ""])
        f.hline(0, color="accent", width=0.8)
        for x, y in zip(XS, ys):
            f.mark(x, y, r=1.8)
        c.text(f(2, 0.5), name, pos="above left", gap=3)
