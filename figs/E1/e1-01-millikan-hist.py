"""E1, Chapter 1, fig:chg-millikan-hist. The values of e from the 58 drops of Table XX.

Each drop's e^(2/3) as Millikan printed it after his correction with b (last column of Table XX), raised to the power
3/2 and changed to coulombs. Bins of 0.002e-19 C. The mean of the drops and the SI value e = 1.602176634e-19 C are
vertical lines. The drops scatter by 0.3 percent; the SI value is 0.47 percent above their mean, and only 5 drops lie
above it.
"""

from _e1_01 import Frame, table20, to_si_pow23

from phb.figlib import WIDE, figure, style, tint

E = [to_si_pow23(r["e_pow23_1e-8"]) ** 1.5 for r in table20()]
N = len(E)
MEAN = sum(E) / N
SD = (sum((e - MEAN) ** 2 for e in E) / (N - 1)) ** 0.5
SI = 1.602176634
assert N == 58 and 1.58 < min(E) and max(E) < 1.61
assert abs(100 * SD / MEAN - 0.3) < 0.05 and abs(100 * (SI / MEAN - 1) - 0.5) < 0.05
assert sum(e > SI for e in E) == 5            # the alt: to the right of all but five drops
X0, BW, NB = 1.576, 0.002, 18
COUNT = [sum(X0 + k * BW <= e < X0 + (k + 1) * BW for e in E) for k in range(NB)]
assert sum(COUNT) == N

ALT = ("A histogram of the charge e of the 58 drops of Table XX after Millikan's correction, in units of 10 to the "
       "minus 19 coulomb, from 1.58 to 1.61. The bars form a narrow peak near 1.595. A vertical line marks the mean "
       "of the drops, and a second vertical line at 1.602 marks the exact SI value, to the right of all but five "
       "drops.")


@figure("e1-01-millikan-hist", size=(WIDE, 2.5), alt=ALT)
def hist(c):
    top = max(COUNT) + 2.5
    f = Frame(c, (X0, X0 + NB * BW), (0, top), (0, 0, 10, 5))
    f.axes(xlabel="e\\ (10^{-19}\\,\\mathrm{C})", ylabel="\\text{drops}", xticks=[1.58, 1.59, 1.60, 1.61],
           xticklabels=["1.58", "1.59", "1.60", "1.61"], yticks=[5, 10], grid=False, over=0.2)
    for k, n in enumerate(COUNT):
        if n:
            x0, x1 = X0 + k * BW, X0 + (k + 1) * BW
            c.polygon([f(x0, 0), f(x1, 0), f(x1, n), f(x0, n)], color="series1", width=style.CTRL,
                      fill=tint("series1", 0.7))
    c.segment(f(MEAN, 0), f(MEAN, top - 0.8), color="ink", width=style.VECTOR, dash="dashed")
    c.text(f(MEAN, top - 0.8), "mean of the drops", pos="above left", size="footnotesize")
    c.segment(f(SI, 0), f(SI, top - 0.8), color="series5", width=style.CURVE)
    c.text(f(SI, top - 0.8), "SI value", pos="above right", size="footnotesize", color="series5")
