"""E1, Chapter 1, fig:chg-millikan-fit. Millikan's Table XX in SI units: e1^(2/3) against 1/(pa), and the residuals.

The 58 drops of Table XX (data/E1/millikan1913/extract/table20.csv). x = 1/(pa) in 1/(Pa m), from Millikan's
1/(cm Hg cm) divided by 13.3322; y = e1^(2/3) in (1e-19 C)^(2/3), from Millikan's 1e-8 esu^(2/3). The least-squares
line meets x = 0 at e^(2/3) = 1.3647, so e = 1.5943e-19 C, as Example ex:chg-millikan-fit says. The error bar of each
point is the scatter of the points about the line (0.19 percent), since Millikan gave none for single drops.
"""

from _e1_01 import Frame, millikan_fit

from phb.figlib import FULL, figure, style

X, Y, (M, C, SC, S) = millikan_fit()
RES = [100 * (y - M * x - C) / (M * x + C) for x, y in zip(X, Y)]
assert len(X) == 58 and 1.6 < min(X) and max(X) < 47
assert abs(C - 1.3647) < 1e-4 and abs(C ** 1.5 - 1.5943) < 1e-4
assert abs(100 * SC / C - 0.045) < 0.005                       # 0.07 percent on e = 1.5 x 0.045 percent
assert abs(100 * S / (sum(Y) / len(Y)) - 0.19) < 0.01          # the scatter: 0.2 percent
assert max(Y) < 1.9 and min(Y) > 1.38
assert -0.5 < min(RES) < -0.45 and 0.35 < max(RES) < 0.4       # the alt: about -0.5 to +0.4 percent

ALT = ("Two stacked plots. The upper plot shows e1 to the power 2/3, in units of 10 to the minus 19 coulomb to the "
       "power 2/3, against 1 over p a, from 0 to 50 per pascal metre, for 58 drops. The points lie on a rising "
       "straight line. The line, drawn back to zero, meets the axis near 1.365. The lower plot shows the residuals of "
       "the points from the line. They scatter between about minus 0.5 and plus 0.4 percent with no pattern.")


@figure("e1-01-millikan-fit", size=(FULL, 3.4), alt=ALT)
def fit(c):
    top = Frame(c, (0, 50), (1.24, 2.0), (0, 3.1, 16, 9.1))
    top.axes(ylabel="e_1^{2/3}\\ \\big((10^{-19}\\,\\mathrm{C})^{2/3}\\big)", xticks=[10, 20, 30, 40, 50],
             xticklabels=["", "", "", "", ""], yticks=[1.4, 1.6, 1.8, 2.0],
             yticklabels=["1.4", "1.6", "1.8", "2.0"], box=True)
    c.segment(top(0, C), top(50, C + 50 * M), color="series1", width=style.VECTOR)
    for x, y in zip(X, Y):
        top.errbar(x, y, sy=S)
        c.point(top(x, y), r=1.4)
    c.point(top(0, C), r=2.2, color="series1")
    c.label(top(0, C), "e^{2/3} = 1.3647", pos="below right", size="footnotesize", color="series1", gap=3)
    c.text(top(1.2, 1.97), "(a)", pos="below right", size="footnotesize")
    bot = Frame(c, (0, 50), (-0.75, 1.0), (0, 0, 16, 2.6))
    bot.axes(xlabel="1/(pa)\\ (\\mathrm{Pa^{-1}\\,m^{-1}})", ylabel="", xticks=[0, 10, 20, 30, 40, 50],
             yticks=[-0.5, 0, 0.5], yticklabels=["-0.5", "0", "0.5"], box=True)
    c.segment(bot(0, 0), bot(50, 0), color="series1", width=style.VECTOR)
    for x, r, y in zip(X, RES, Y):
        bot.errbar(x, r, sy=100 * S / y)
        c.point(bot(x, r), r=1.4)
    c.text(bot(1.2, 0.97), "(b) residual (\\%)", pos="below right", size="footnotesize")
