"""E1, Chapter 1, fig:chg-drop46. Drop 46 of Millikan's Table XI: one drop, nineteen charges.

From Millikan's timings (data/E1/millikan1913/extract/table11.csv): the mean of the 20 fall times t_g, and for each of
the 19 rise times t_F the sum 1/t_g + 1/t_F with the whole number n that Millikan gave it. (a) The sum against n, with
the line through the origin whose slope is the mean of sum/n. (b) The sum divided by n. The error bars come from the
scatter of one timing of the fall (0.07 s), applied to t_g and to t_F.
"""

from _e1_01 import Frame, drop46

from phb.figlib import FULL, figure, style

TG, SD, D = drop46()
UNIT = sum(s / n for n, s, _ in D) / len(D)
assert len(D) == 19 and abs(TG - 25.909) < 5e-4 and abs(SD - 0.07) < 0.005
assert abs(UNIT - 0.007165) < 5e-7
assert min(n for n, _, _ in D) == 6 and max(n for n, _, _ in D) == 19
within = sum(abs(s / n - UNIT) <= u / n for n, s, u in D)
assert within == 15   # the alt: fifteen of the 19 points lie within one error bar of the line

ALT = ("Two plots from drop 46 of Millikan. On the left, the sum 1/tg plus 1/tF in inverse seconds is plotted against "
       "the whole number n from 5 to 20. The 19 points lie on a straight line through the origin. On the right, the "
       "same sum divided by n is plotted against n, with error bars. Fifteen of the 19 points lie within one error "
       "bar of a horizontal line at 0.00717 per second.")

W, H = 5.0, 4.0


@figure("e1-01-drop46", size=(FULL, 2.45), panels=2, alt=ALT)
def drop(a, b):
    f = Frame(a, (0, 20.5), (0, 0.15), (0, 0, W, H))
    f.axes(xlabel="n", ylabel="1/t_\\mathrm{g} + 1/t_\\mathrm{F}\\ (\\mathrm{s^{-1}})", xticks=[5, 10, 15, 20],
           yticks=[0.05, 0.10, 0.15], yticklabels=["0.05", "0.10", "0.15"])
    a.segment(f(0, 0), f(20.5, 20.5 * UNIT), color="series1", width=style.VECTOR)
    for n, s, u in D:
        f.errbar(n, s, sy=u)
        a.point(f(n, s), r=1.6)
    a.label(f(0, 0), "0", pos="below left", size="footnotesize")
    a.caption = ""
    g = Frame(b, (0, 20.5), (7.08, 7.24), (0, 0, W, H))
    g.axes(xlabel="n", ylabel="(1/t_\\mathrm{g} + 1/t_\\mathrm{F})/n\\ (10^{-3}\\,\\mathrm{s^{-1}})",
           xticks=[5, 10, 15, 20], yticks=[7.10, 7.15, 7.20], yticklabels=["7.10", "7.15", "7.20"])
    b.segment(g(0, 1000 * UNIT), g(20.5, 1000 * UNIT), color="series1", width=style.VECTOR, dash="dashed")
    for n, s, u in D:
        g.errbar(n, 1000 * s / n, sy=1000 * u / n)
        b.point(g(n, 1000 * s / n), r=1.6)
    b.label(g(20.5, 1000 * UNIT), "7.165", pos="right", size="footnotesize", color="series1")
